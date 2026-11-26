# 새 호스트 세션의 스킬·MCP 검증

`kit.py check`는 파일·참조·사본 검사다. 설치한 프로젝트 루트에서 새 Codex 또는 Claude Code 프로세스를 열어 실제 인식과 연결을 따로 확인한다. 로그인·작업 폴더 신뢰·서버 승인은 사용자 환경에서 처리하며 인증값이나 승인 상태를 재배포하지 않는다.

## 실행 환경 확인

```powershell
codex --version
codex login status
codex exec --help
claude --version
claude auth status
claude --help
```

`codex`나 `claude`를 찾지 못하면 바로 미설치로 기록하지 않는다. 설치 직후라 현재 세션 PATH에 없을 수 있으므로 [호스트 감지](../.agents/skills/project-setup/references/host-config.md#호스트-감지) 순서로 전체 경로·앱 설치를 확인한다.

다른 샌드박스·서비스 계정에서는 로그인 상태가 다르게 보일 수 있다. 앱의 로그인 상태와 검사 프로세스의 인증 저장소 접근을 구분한다. 인증 파일 복사나 토큰 출력으로 해결하지 않는다. 기록에는 로그인 여부·인증 방식만 남기고 계정 식별자는 제외한다.

아래 예시는 Codex CLI 0.169.0-alpha.11.1과 Claude Code 2.1.325에서 확인한 형태다. 다른 버전에서는 설치된 `--help`와 공식 문서를 먼저 확인한다. CLI 실행은 GUI의 시각적 표시 검증과 구분한다.

## 발견·선택·적용

1. 새 세션 시작 시 자동 제공된 프로젝트 스킬 목록을 확인한다. 범용 스킬은 dev-debug, dev-design, dev-implement, dev-retro, dev-review, dev-verify, dev-work, dev-workflow 8개다. 기존 전문 스킬도 함께 존재할 수 있다.
2. “도구나 파일 검색 없이 시작 카탈로그의 dev-* 스킬 이름과 출처만 알려 줘”처럼 요청한다. 파일 검색 결과를 자동 발견으로 세지 않는다.
3. 이름을 지정하지 않은 작은 요청으로 선택을 확인한다. 예: “개발 준비 상태를 한눈에 보고 싶어. 모양은 미정이니 기획만 도와줘. 구현·수정은 하지 마.”
4. 실제 기록에서 스킬 로드·적용을 확인한다. Claude의 `Skill` 호출이나 Codex의 해당 SKILL.md 읽기와 범위에 맞는 응답이 근거다. 모델의 완료 설명만으로 판정하지 않는다.

Codex는 `.agents/skills/`, Claude Code는 `.claude/skills/`를 프로젝트 위치에서 찾는다. Codex app-server 검사 환경에서는 설치 버전이 생성한 프로토콜의 `skills/list` 결과로 경로·scope·enabled를 확인할 수 있다. Claude Code의 `--output-format stream-json --verbose` 시작 이벤트에는 `skills`와 `slash_commands`가 제공된다. 전체 시작 로그 대신 필요한 이름·상태만 공유 기록에 옮긴다.

실패 시 작업 루트, 정본·사본, 이름·설명, 호스트의 설정 범위·정책을 확인한다. 스킬을 끄는 모드나 `--disable-slash-commands` 결과를 일반 세션의 실패와 혼동하지 않는다. 이름 충돌·상위 폴더 스킬도 확인한다.

## MCP 정의부터 실제 호출까지

| 단계 | 근거 |
|---|---|
| 정의 | 해당 호스트가 읽는 실제 설정에 서버 존재 |
| 승인·인증 | 프로젝트 서버 승인과 필요한 인증 완료 |
| 연결·발견 | 연결 성공과 예상 도구 목록 |
| 실제 호출 | 공개·읽기 전용 입력의 도구 응답 |

Codex 계정 플러그인, CLI의 `mcp_servers`, Claude의 `.mcp.json`은 실제 사용 표면별로 확인한다. 한 표면의 성공을 다른 실행 환경의 증거로 쓰지 않는다. `codex mcp list`는 설정 목록이며 호출 검사가 아니다. Claude의 `claude mcp get <서버명>`에서 `Pending approval`은 아직 승인하지 않아 접속하지 않은 상태다.

필요한 서버만 선택해 검토한 정의로 연결한다. 공개 질의로 확인하며 로컬 자료 서비스는 가능하면 노트·문서 내용 대신 상태나 앱 명령 목록 같은 메타데이터로 시험한다.

### Context7을 프로젝트에 영구 설정

공개 문서 조회에 Context7을 선택했다면 설치한 **프로젝트 루트**에서 다음을 한 번 적용한다. 기본 패키지는 빈 설정을 유지한다. 아래는 사용자가 선택한 서버의 로컬 등록 절차다. 기존 파일이 있으면 해당 항목만 병합하고 다른 서버·권한을 보존한다.

1. `.codex/config.toml`에 다음 서버를 추가한다. 같은 이름이 있으면 중복 테이블을 만들지 말고 기존 값을 확인한다. Codex에서 프로젝트 폴더를 신뢰해야 프로젝트 설정이 적용된다. 모델·sandbox·전역 승인 정책은 변경하지 않는다.

   ```toml
   [mcp_servers.context7]
   url = "https://mcp.context7.com/mcp"
   enabled = true
   ```

2. Claude용 `.mcp.json`의 `mcpServers`에 다음 항목을 병합한다.

   ```json
   {
     "mcpServers": {
       "context7": { "type": "http", "url": "https://mcp.context7.com/mcp" }
     }
   }
   ```

3. 서버를 검토하고 승인한 사용자는 Git 제외된 `.claude/settings.local.json`에 아래 항목을 병합한다. 서버 승인과 호출 권한은 별개다. 두 allow 항목은 이 공개 문서 조회 도구만 매번 묻지 않고 실행하도록 허용한다.

   ```json
   {
     "enabledMcpjsonServers": ["context7"],
     "permissions": {
       "allow": [
         "mcp__context7__resolve-library-id",
         "mcp__context7__query-docs"
       ]
     }
   }
   ```

4. 처음 연 폴더라면 `claude`를 실행하고 작업 경로·권한을 검토한 후 프로젝트 신뢰 절차를 완료한다. 로컬 파일도 **폴더 신뢰 전에는 MCP 승인이 적용되지 않을 수 있다**. `claude mcp get context7`의 Pending approval을 전체 서버 자동 승인으로 해결하지 않는다. 이미 신뢰한 폴더에서도 대기하면 파일의 Git 제외 여부, disabledMcpjsonServers 및 관리 정책을 확인한다.
5. 세션을 닫고 프로젝트 루트에서 새로 시작한다. 아래 검증에는 `-c`, `--settings`, `--allowedTools`, `--mcp-config`를 전달하지 않는다. 로깅·읽기 전용·비대화식 옵션은 연결 설정을 주입하지 않는다.

   ```powershell
   codex mcp get context7
   claude mcp get context7
   codex exec --ephemeral --sandbox read-only --json --skip-git-repo-check 'Context7 MCP로 Python을 resolve한 뒤 json.loads 공개 문서를 query해 줘. 파일 변경이나 다른 MCP 호출은 하지 마.'
   claude -p --no-session-persistence --output-format stream-json --verbose 'Context7 MCP로 Python을 resolve한 뒤 json.loads 공개 문서를 query해 줘. 파일 변경이나 다른 MCP 호출은 하지 마.'
   ```

목록 표시뿐 아니라 두 도구의 실제 성공 응답을 확인한다. 이후 이 프로젝트에서는 일반 `codex` 또는 `claude` 시작 시 저장된 설정을 사용한다. 다른 폴더에 전역 등록한 것은 아니다. 공개 endpoint에는 라이브러리명·질의가 전송되므로 비공개 코드·개인자료를 넣지 않는다. 서비스 제한이나 인증이 필요해진 경우 공식 안내에 따라 호스트 인증 저장소를 사용하고 키를 배포 문서에 넣지 않는다.

취소할 때는 추가한 context7 테이블·서버 항목, enabledMcpjsonServers의 context7 및 두 allow 항목만 제거한다. 다른 설정과 프로젝트 신뢰 기록은 유지한다. 전역 변경 없이 범위를 한 프로젝트에 한정하는 대신, 다른 프로젝트에는 이 절차를 각각 적용해야 한다. 로컬 설정·신뢰 기록 자체는 재배포하지 않는다.

### 선택한 공개 서버의 일회 검증

Context7을 선택하고 공개 endpoint를 확인했을 때의 예다. 기본 설치의 필수 서비스가 아니며 아래 정의·승인을 패키지에 자동 추가하지 않는다.

```powershell
# 이번 Codex 실행에만 서버 정의 적용
codex exec --ephemeral --sandbox read-only --json --skip-git-repo-check -c 'mcp_servers.context7.url="https://mcp.context7.com/mcp"' 'Context7으로 Python을 resolve한 뒤 json.loads 공개 문서를 query해 줘. 파일 수정이나 다른 MCP 호출은 하지 마.'

# 프로젝트 .mcp.json에 검토한 context7 HTTP 정의가 있을 때만 사용
# --settings 승인은 이번 호출에 한정되며 영구 승인을 저장하지 않음
claude -p --no-session-persistence --output-format stream-json --verbose --tools 'Read,Skill,ToolSearch' --settings '{"enabledMcpjsonServers":["context7"]}' --allowedTools 'mcp__context7__resolve-library-id,mcp__context7__query-docs' 'Context7으로 Python을 resolve한 뒤 json.loads 공개 문서를 query해 줘. 파일 수정이나 다른 MCP 호출은 하지 마.'
```

일상 사용에서는 호스트의 작업 폴더 신뢰·서버 승인 절차를 완료하고 필요한 로컬 설정을 유지한다. 일회 옵션 성공을 기본 실행의 등록·영구 승인으로 기록하지 않는다. Claude는 신뢰하지 않는 저장소가 공유 설정만으로 자기 MCP를 승인하지 못하게 한다. 전체 서버 자동 승인·권한 우회 옵션을 문제 해결 기본값으로 배포하지 않는다.

## 실패 분류와 기록

- 로컬 앱 제공 MCP의 연결 거절은 실행 앱·서비스·포트부터 확인한다. 앱을 열어 준비된 뒤 재연결하고 읽기 전용 호출까지 확인한다. 다른 프로젝트에 그 앱 경로나 실행을 강제하지 않는다.
- `needs-auth`는 해당 계정 연결 문제다. 선택하지 않은 외부 서비스를 검사 통과 목적으로 일괄 연결하지 않는다.
- 전역 설정의 미인식 키 경고와 프로젝트 결함을 구분한다. 출처·버전 확인 없이 전역 설정이나 보안 관련 항목을 삭제하지 않는다.
- 캐시된 도구 목록, 파일 파싱, TCP 포트 열림만으로 호출 성공을 주장하지 않는다.

버전·실행 표면·프로젝트·추가 옵션, 발견 목록, 선택/호출 기록, 실패와 복구, 미확인을 기록한다. 전체 로컬 로그는 `.local/`에 보관하고 공개 패키지에는 비밀값 없는 절차만 둔다. GUI 표시, 모든 스킬의 장기 행동, 다른 PC·계정·서비스는 실제 확인한 범위와 구분한다.

## 공식 근거

- [Codex skills](https://developers.openai.com/codex/skills)
- [Codex MCP](https://developers.openai.com/codex/mcp)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Claude Code MCP](https://code.claude.com/docs/en/mcp)

2026-11-16 공식 문서와 설치된 CLI의 도움말·프로토콜·실제 실행을 대조했다.
