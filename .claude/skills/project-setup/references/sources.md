# 탐색 출처와 신뢰 판정

## 질의 순서

출처마다 질의를 묶어 실행당 한 번씩 보내고 결과를 세션 임시 경로에 캐시한다. 호출 제한(익명 하루·시간당 횟수, 429)을 넘기지 않는다.

| 순서 | 출처 | 질의 | 쓰임 |
|---|---|---|---|
| 1 | 분야 벤더 공식 문서 | 해당 제품 문서 | 설치 방법·버전·제약의 기준 |
| 2 | Anthropic 공식 마켓 | `anthropics/claude-plugins-official`의 `.claude-plugin/marketplace.json`, `anthropics/skills` | Claude "공식" 판정 |
| 3 | OpenAI 공식 마켓 | `openai/plugins`의 `.agents/plugins/marketplace.json` | Codex "공식" 판정. `openai/skills`는 폐기됨 |
| 4 | 공식 MCP Registry | `https://registry.modelcontextprotocol.io/v0.1/servers?search=<q>&version=latest` | MCP 검색. `packages[]`·`remotes[]`·`environmentVariables[].isSecret`를 설정으로 변환 |
| 5 | skills.sh | `https://skills.sh/api/search?q=<q>` | 스킬 검색(최선 노력, 설명 없음) |
| 6 | ClaudePluginHub | `https://www.claudepluginhub.com/api/plugins?q=<q>` | 플러그인 신뢰 보강(`confidence`, `reviewFlags`, 검증 org) |

사람이 보는 참고(자동 질의 대상 아님): awesome 목록, GitHub topics, AgenticSkills, Claude Marketplaces, aitmpl, Docker MCP Catalog, Glama(API 키가 있을 때만).

## MCP Registry 주의

- `version=latest`를 빼면 같은 서버의 여러 버전이 따로 나온다.
- 이름 부분 문자열 검색이라 무관한 항목이 섞인다. 게시자 네임스페이스가 제품 도메인과 맞는지 본다.
- `status: active`여도 엔드포인트가 죽었을 수 있다. 특히 `server.smithery.ai` 원격 주소는 2026-10-31에 닫혔다.

## 신뢰 순서

1. 게시자 신원: 공식 마켓 수록, 제품 도메인과 일치하는 레지스트리 네임스페이스, 벤더 org 소유 저장소
2. 서명·SBOM이 있는 공식 빌드 이미지
3. 최근 커밋과 게시자 일치
4. 설치 수·별 수(조작 사례가 있으므로 보조 신호)
5. 디렉터리 등급·스캐너 판정은 승인 근거가 아니라 경보로만 쓴다

계획에 넣기 전 확인: 고정 커밋 또는 `pkg@x.y.z` 버전, 들여올 파일 전체 열람, LICENSE, 도구 설명 안의 지시문, exec·shell·python·파일 쓰기 도구 노출 여부, 비어 있는 `repository`.

## 배제

| 대상 | 이유 |
|---|---|
| Smithery 검색 | 검색 요청이 500, 프록시 종료 |
| ruler 등 별도 정본 동기화 도구 | 정본이 둘이 된다. 동기화는 `Tools/kit.py` |
| 확인 없는 설치(`-g -y`), 커밋 미고정 `main` 설치, 원격 스크립트를 셸로 바로 실행하는 설치 | 승인 없는 쓰기 |
| 원격 스킬 검수 MCP | 후보 내용을 제3자에게 전송, 프롬프트 인젝션 경로 |
| 프로젝트 MCP 전체 자동 승인 설정 | 승인 장치 무력화 |
| 메타 셋업 도구 통째 도입 | 무조건 설치하는 훅, 자동 `git init`·커밋 |
| 임의 인자를 받는 ffmpeg MCP | CLI + 스킬로 대체 |

근거와 출처는 [셋업 도구 조사](../../../../Docs/SetupResearch.md)에 있다.
