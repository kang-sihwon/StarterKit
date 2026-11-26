# Claude Code ↔ Codex 대응표

두 호스트는 설정 표면이 다르다. 한 항목을 추가하면 지원하는 호스트마다 각각 반영하고, 지원하지 않는 호스트는 계획표에 "미지원"으로 적는다. 적용 직전에 각 호스트의 현재 공식 문서로 형식을 다시 확인한다.

| 항목 | Claude Code | Codex | 메모 |
|---|---|---|---|
| 공통 지침 | `CLAUDE.md`가 `@AGENTS.md`를 import | `AGENTS.md` | CLAUDE.md가 있으면 Claude는 AGENTS.md를 직접 읽지 않으므로 import를 유지한다 |
| 프로젝트 스킬 | `.claude/skills/` | `.agents/skills/` | 정본은 `.agents/skills/`. `python Tools/kit.py sync --write`로 사본을 만든다 |
| 사용자 스킬 | `~/.claude/skills/` | `~/.agents/skills/` | 전역 쓰기는 계획표에 명시된 경우만 |
| 프로젝트 MCP | `.mcp.json`의 `mcpServers` | `.codex/config.toml`의 `[mcp_servers.<name>]`(신뢰한 프로젝트만 적용) | 둘 다 로컬 파일이며 기본 Git 제외 대상이다. 공유가 필요하면 예시 파일에 값 없는 정의만 둔다 |
| 비밀값 | `${VAR}` 자리표시자 | `env_vars`, `bearer_token_env_var` | 레지스트리 `isSecret: true` 항목은 값을 쓰지 않는다 |
| 도구 제한 | 권한 설정(`.claude/settings.json`) | `enabled_tools`, `approval_mode = "prompt"` | 실행 권한이 큰 서버는 허용 목록을 제안한다 |
| 플러그인 | `/plugin install <name>@<marketplace>` | `.codex-plugin/plugin.json` 형식, 마켓 파일 | 플러그인 안의 훅·MCP까지 계획표에 펼쳐 적는다 |
| 훅 | `.claude/settings.json`의 `hooks` | `.codex/hooks.json` | 이식성이 가장 낮다. Windows에서 bash가 필요한 훅은 Git Bash·WSL 유무를 먼저 확인하고 계획표에 표시한다 |

## 호스트 감지

명령 하나가 실패했다고 호스트를 "미설치"로 판정하지 않는다. 아래 순서로 확인하고 결과를 `CLI(PATH)`, `CLI(경로만)`, `앱만`, `없음` 중 하나로 기록한다.

| 순서 | Codex | Claude Code | 판정 |
|---|---|---|---|
| 1 | `codex --version` | `claude --version` | 성공하면 `CLI(PATH)` |
| 2 | 사용자·시스템 PATH 레지스트리 값(`[Environment]::GetEnvironmentVariable('Path','User')`)과 기본 설치 위치 `%LOCALAPPDATA%\Programs\OpenAI\Codex\bin\codex.exe`를 전체 경로로 실행 | 사용자 PATH와 `~/.local/bin`의 `claude` | 성공하면 `CLI(경로만)`. 현재 세션 PATH가 설치 전 값이라 생긴 일이므로 새 터미널에서는 해결된다. 이 세션에서는 전체 경로로 실행한다 |
| 3 | `Get-AppxPackage OpenAI.Codex`(Windows), `~/.codex/config.toml` 존재 | 데스크톱 앱, `~/.claude/` 존재 | CLI 없이 이것만 있으면 `앱만` |
| 4 | 위 모두 없음 | 위 모두 없음 | `없음` |

- `앱만`이어도 해당 호스트는 계획표 대상이다. CLI로만 가능한 검증은 미실행으로 남기고 앱에서 사용자가 확인할 항목으로 적는다.
- 설치된 플러그인은 `codex plugin list`로 확인한다. 이미 켜진 번들 플러그인(예: 문서 분야의 `documents`·`pdf`·`spreadsheets`·`presentations`)은 `reuse` 후보다. Claude는 세션의 스킬 목록에 이미 보이는 계정·플러그인 스킬을 `reuse` 후보로 본다. 데스크톱 앱 계정에 보이는 스킬이 CLI에도 있다고 가정하지 않고, 확인한 화면을 계획표에 적는다.
- 위 감지 순서의 전체 경로는 Windows 기본 설치에서 관찰한 예다. 다른 위치에 설치됐을 수 있으므로 없다고 단정하기 전에 레지스트리 PATH를 함께 본다.
- 프로젝트 런타임(가상환경, `node_modules`)이 호스트마다 실행되는지 따로 확인한다. Windows의 Codex `[windows] sandbox = "elevated"`는 명령을 별도 로컬 계정(`CodexSandboxOffline`, 그룹 `CodexSandboxUsers`)으로 실행한다. 이 계정은 작업 폴더에는 쓰기 권한이 있지만 사용자 프로필 아래 설치(예: Python 설치 관리자의 `%LOCALAPPDATA%\Python\pythoncore-*`)에는 권한이 없을 수 있다. 그러면 venv 런처가 기준 인터프리터를 띄우지 못해 `.venv\Scripts\python.exe`가 "Unable to create process"(액세스 거부)로 실패하고, `python`도 찾지 못한다(2026-11-26 확인).
  - 확인: Codex 샌드박스 안에서 `whoami`와 기준 인터프리터 직접 실행, 그리고 바깥에서 `icacls <기준 인터프리터 폴더>`.
  - 해결 후보(보안 설정 변경이므로 계획표 행으로 올려 승인받는다): ① `icacls "<설치 루트>" /grant "CodexSandboxUsers:(OI)(CI)(RX)"`로 읽기·실행만 부여(변경 전 `icacls /save`로 백업, 되돌리기 `/remove:g CodexSandboxUsers`) ② 모든 사용자용 위치에 설치한 Python으로 venv를 다시 만들기 ③ 해결하지 않고 Codex는 Node·번들 플러그인을 쓰게 하기. 고른 방법과 되돌리는 법을 `Docs/Project.md`와 `Docs/Setup.md`에 적는다.
  - 샌드박스를 `unelevated`로 바꾸는 방법은 격리를 약하게 하므로 제안하지 않는다.
- `winget list`처럼 처음 실행 시 약관 동의를 묻는 명령은 비대화형 셸에서 쓰지 않는다. 동의는 사용자가 한다.

## 승인 장치의 한계

Claude Code는 대화형 세션에서 `.mcp.json` 서버 사용 전에 승인을 묻지만 비대화형 실행(`claude -p`, SDK, 클라우드 세션)은 묻지 않는다. 검증을 비대화형으로 돌릴 때 이 프롬프트를 안전장치로 기대하지 않는다.
