import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).resolve().parents[1] / "kit.py"
spec = importlib.util.spec_from_file_location("kit", MODULE)
kit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kit)


class KitTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.source = self.base / "source"
        self.source.mkdir()
        self.target = self.base / "target"
        self.payload = {"a.txt": "first", "nested/z.txt": "last"}
        for name, value in self.payload.items():
            path = self.source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(value, encoding="utf-8")
        self.manifest(["a.txt", "nested/z.txt"])

    def manifest(self, names):
        (self.source / "kit-manifest.json").write_text(
            json.dumps({"version": 1, "files": names}), encoding="utf-8")

    def test_dry_run_does_not_create_destination(self):
        plan = kit.install(self.source, self.target, apply=False, validate=False)
        self.assertEqual(len(plan["create"]), 2)
        self.assertFalse(self.target.exists())

    def test_apply_is_idempotent_and_excludes_unlisted_private_file(self):
        (self.source / "private.env").write_text("DO_NOT_COPY", encoding="utf-8")
        kit.install(self.source, self.target, apply=True, validate=False)
        self.assertFalse((self.target / "private.env").exists())
        result = kit.install(self.source, self.target, apply=True, validate=False)
        self.assertEqual(result["create"], [])
        self.assertEqual(len(result["keep"]), 2)

    def test_late_conflict_prevents_all_writes(self):
        existing = self.target / "nested/z.txt"
        existing.parent.mkdir(parents=True)
        existing.write_text("user change", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "conflict"):
            kit.install(self.source, self.target, apply=True, validate=False)
        self.assertFalse((self.target / "a.txt").exists())
        self.assertEqual(existing.read_text(encoding="utf-8"), "user change")

    def test_manifest_rejects_escape_absolute_and_duplicate(self):
        for names in [["../escape"], ["/escape"], ["C:/escape"], ["a.txt", "a.txt"],
                      ["a.txt", "A.txt"]]:
            with self.subTest(names=names):
                self.manifest(names)
                with self.assertRaises(ValueError):
                    kit.load_manifest(self.source)
        self.assertFalse(self.target.exists())

    def test_source_overlap_and_parent_file_rejected(self):
        with self.assertRaises(ValueError):
            kit.install(self.source, self.source / "copy", validate=False)
        self.target.mkdir()
        (self.target / "nested").write_text("user", encoding="utf-8")
        with self.assertRaises(ValueError):
            kit.install(self.source, self.target, apply=True, validate=False)
        self.assertFalse((self.target / "a.txt").exists())

    def test_symbolic_link_destination_rejected(self):
        real = self.base / "real"
        real.mkdir()
        try:
            self.target.symlink_to(real, target_is_directory=True)
        except OSError:
            self.skipTest("OS does not grant symlink creation")
        with self.assertRaises(ValueError):
            kit.install(self.source, self.target, apply=True, validate=False)
        self.assertEqual(list(real.iterdir()), [])

    def test_mirror_drift_and_unknown_files_are_preserved(self):
        canonical = self.source / ".agents/skills/demo/SKILL.md"
        canonical.parent.mkdir(parents=True)
        canonical.write_text("---\nname: demo\ndescription: Demo workflow\n---\n", encoding="utf-8")
        mirror = self.source / ".claude/skills/demo/SKILL.md"
        kit.sync(self.source, write=False)
        self.assertFalse(mirror.exists())
        kit.sync(self.source, write=True)
        mirror.write_text("drift", encoding="utf-8")
        unknown = mirror.parent / "notes.md"
        unknown.write_text("user notes", encoding="utf-8")
        problems = kit.check_skills(self.source)
        self.assertTrue(any("differs" in p for p in problems))
        self.assertTrue(any("Unexpected" in p for p in problems))
        kit.sync(self.source, write=True)
        self.assertEqual(canonical.read_bytes(), mirror.read_bytes())
        self.assertEqual(unknown.read_text(encoding="utf-8"), "user notes")

    def test_local_links_detect_missing_and_escape(self):
        doc = self.source / "README.md"
        doc.write_text("[broken](missing.md) [escape](../outside.md) [web](https://example.com)",
                       encoding="utf-8")
        problems = kit.check_links(self.source, doc)
        self.assertEqual(len(problems), 2)

    def test_full_package_remains_valid_after_relocation(self):
        source = MODULE.parents[1]
        result = kit.install(source, self.target, apply=True)
        self.assertGreater(len(result["create"]), 30)
        self.assertEqual(kit.check(self.target), [])
        for name in kit.load_manifest(source):
            self.assertEqual((source / name).read_bytes(), (self.target / name).read_bytes())

    def test_project_skill_does_not_require_export_registration(self):
        kit.install(MODULE.parents[1], self.target, apply=True)
        path = self.target / ".agents/skills/project-demo/SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text("---\nname: project-demo\ndescription: Project-only skill\n---\n", encoding="utf-8")
        kit.sync(self.target, write=True)
        self.assertEqual(kit.check(self.target), [])
        self.assertNotIn(path.relative_to(self.target).as_posix(), kit.load_manifest(self.target))

    def test_skill_folder_without_entrypoint_is_invalid(self):
        path = self.source / ".agents/skills/demo/notes.md"
        path.parent.mkdir(parents=True)
        path.write_text("Notes only", encoding="utf-8")
        kit.sync(self.source, write=True)
        self.assertTrue(any("SKILL.md" in p for p in kit.check_skills(self.source)))

    def test_blank_skill_description_is_invalid(self):
        path = self.source / ".agents/skills/demo/SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text("---\nname: demo\ndescription:    \n---\n", encoding="utf-8")
        kit.sync(self.source, write=True)
        self.assertTrue(any("description" in p for p in kit.check_skills(self.source)))

    def test_non_object_manifest_has_clear_validation_error(self):
        for data in ([], None, "invalid"):
            with self.subTest(data=data):
                (self.source / "kit-manifest.json").write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(ValueError):
                    kit.load_manifest(self.source)

    def test_install_rejects_link_to_unexported_file_before_writing(self):
        kit.install(MODULE.parents[1], self.target, apply=True)
        (self.target / "project-only.md").write_text("Private project notes", encoding="utf-8")
        with (self.target / "README.md").open("a", encoding="utf-8") as stream:
            stream.write("\n[project notes](project-only.md)\n")
        self.assertEqual(kit.check(self.target), [])
        export = self.base / "export"
        with self.assertRaisesRegex(ValueError, "export"):
            kit.install(self.target, export, apply=True)
        self.assertFalse(export.exists())

    def test_project_docs_outside_manifest_are_checked(self):
        kit.install(MODULE.parents[1], self.target, apply=True)
        (self.target / "Docs/NewFeature.md").write_text("[bad](missing-spec.md)", encoding="utf-8")
        self.assertTrue(any("missing-spec" in p for p in kit.check(self.target)))

    def test_package_link_cannot_hide_unexported_symlink_alias(self):
        kit.install(MODULE.parents[1], self.target, apply=True)
        try:
            (self.target / "alias.md").symlink_to(self.target / "Docs/Project.md")
        except OSError:
            self.skipTest("OS does not grant symlink creation")
        with (self.target / "README.md").open("a", encoding="utf-8") as stream:
            stream.write("\n[alias](alias.md)\n")
        export = self.base / "export"
        with self.assertRaises(ValueError):
            kit.install(self.target, export, apply=True)
        self.assertFalse(export.exists())


if __name__ == "__main__":
    unittest.main()
