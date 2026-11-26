# 상태·분야 신호와 후보

후보는 출발점이다. 계획에 넣기 전에 [탐색 출처](sources.md)로 현재 상태·버전·라이선스를 다시 확인한다. 아래 내용은 2026-11-26 조사 기준이다.

## 상태 분류

| 상태 | 신호 | 다룰 것 |
|---|---|---|
| 빈 폴더 | 파일 없음 또는 스타트킷 파일만 있음 | `.gitignore`·`.gitattributes`를 첫 커밋 전에 준비, Project 초안 |
| 기존 저장소 | `.git`, 빌드 파일, 기존 지침·스킬·MCP 설정 | 기존 설정 보존·병합, 기존 검사 명령 재사용 |
| 모노레포 | 여러 매니페스트, 작업 공간 설정 | 하위 프로젝트별 신호를 따로 수집, 공용 설정과 하위 설정 구분 |
| 재실행 | `Docs/Setup.md` 존재 | 기록 대비 변경·누락만 계획 |

## 분야 신호와 1순위 후보

| 분야 | 신호 | 1순위 후보 | 조건·위험 |
|---|---|---|---|
| 코드 | `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `*.csproj` | 기존 테스트·린트 명령, 버전별 공식 문서 도구, 공식 마켓의 언어 서버 플러그인 | 이미 있는 도구 우선 |
| 문서 | `*.docx`, `*.pptx`, `*.xlsx`, `*.pdf`, 원고 폴더 | anthropics `document-skills`(docx·pdf·pptx·xlsx), Codex 번들 문서 플러그인 | 폴더별 LICENSE 확인. 사용할 화면(앱 / CLI)의 Claude 스킬 목록이나 `codex plugin list`에 이미 있으면 `reuse`, 없는 화면이 있을 때만 폴더 복사([reuse 기준](plan-template.md#reuse의-출처와-검증)). 스크립트로 문서를 만들 계획일 때만 라이브러리를 고정 파일로 추가. Claude 문서 스킬은 새 문서 생성에 Node `docx`·`pptxgenjs`를, 변환·재계산·미리보기에 LibreOffice를 쓴다(2026-11-26 스킬 본문 기준, 실행 시 재확인). `.gitignore`에 Office 잠금 파일 `~$*`을 넣는다(Word·Excel·PowerPoint가 파일을 열면 생긴다) |
| 문서(HWP) | `*.hwp`, `*.hwpx`, 한국 공공 문서 | NomaDamas/k-skill의 개별 스킬(고정 커밋) | 텔레메트리·외부 프록시 여부 확인 |
| 게임(Unreal) | `*.uproject`, `Source/`, `Content/` | Epic Unreal MCP(`ModelContextProtocol`, `AllToolsets` 플러그인), Epic Claude Code 플러그인, `UnrealEngine.gitignore`, `*.uasset`·`*.umap` LFS | 실험 기능, 인증 계층 없음(루프백 전용), Windows에서 플러그인 SessionStart 훅은 Git Bash 또는 WSL 필요 |
| 게임(Unity) | `ProjectSettings/ProjectVersion.txt`, `Packages/manifest.json` | Unity AI Assistant 패키지 MCP | Unity 6 이상, Unity Cloud 연결, 구독 필요 |
| 게임(Godot) | `project.godot` | 공식 MCP 없음. `godot` CLI와 스킬 우선 | 커뮤니티 MCP는 고정 커밋·전체 검토 후에만 |
| 게임(웹) | Phaser·Three.js 의존성 | OpenAI `game-studio`(Codex) | 해당 엔진 전용 |
| 3D | `*.blend` | Blender 공식 lab MCP 우선 | 임의 Python 실행, 인증 없는 소켓, 텔레메트리 기본값 확인 |
| 이미지 | 생성·편집 요구, `assets/` | Codex `imagegen`, Replicate 공식 MCP, 디자인 도구 공식 플러그인 | API 토큰은 환경변수만. Claude에는 기본 이미지 생성이 없음 |
| 영상 | `*.mp4`, `remotion` 의존성, 편집 요구 | Remotion 공식 스킬, ffmpeg CLI + 스킬 | Remotion은 3인 초과 조직이면 Company License. ffmpeg는 임의 인자 MCP 대신 CLI |

## 실행 시 재확인

- Epic Unreal 플러그인: 공식 마켓 `marketplace.json`의 `author`와 `source`를 직접 대조한다. 다른 디렉터리는 org 미검증으로 표시한 적이 있다.
- UE 5.8 MCP 기본 활성 여부: 출처가 엇갈린다. 꺼져 있다고 가정하고 `.uproject`의 `Plugins[]`와 에디터 설정을 실측한다.
- Codex `imagegen` 번들 버전: `codex --version`으로 확인한다. CLI가 PATH에 없으면 [호스트 감지](host-config.md#호스트-감지) 순서를 따른다.
- 문서 스킬 라이선스, 스캐너 패키지 배포처: 복사·설치 전에 LICENSE와 패키지 페이지를 직접 확인한다.
