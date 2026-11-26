# 셋업 도구 조사

조사일: 2026-11-26. project-setup 스킬 설계를 위해 기존 셋업 메타 도구, 스킬·플러그인·MCP 디렉터리, 분야별 도구를 조사한 요약이다. 해당 시점의 표본이며 실행할 때는 [탐색 출처](../.agents/skills/project-setup/references/sources.md)로 다시 확인한다.

## 결론

판단 → 조사 → 계획 → 한 번 승인 → 적용 → 실제 검증을 Claude Code와 Codex 모두에서, 코드 외 분야까지 닫는 기존 도구는 찾지 못했다. 그래서 공식 출처 탐색, 단일 계획표 승인, 분야별 실행 검증을 StarterKit 안에서 조립했다. 비코드 분야를 실제 명령으로 검증하는 도구도 찾지 못했다.

## 채택·참고·배제

| 판정 | 대상 | 이유 |
|---|---|---|
| 채택(탐색) | 공식 MCP Registry `/v0.1/servers?search=&version=latest` | 비인증, 설치 메타데이터를 설정으로 변환 가능 |
| 채택(탐색) | claude-plugins-official·openai/plugins·anthropics/skills의 마켓 파일 | 두 호스트의 "공식" 판정 기준 |
| 채택(탐색) | skills.sh `/api/search`, ClaudePluginHub `/api/plugins?q=` | 가장 넓은 스킬 검색, 가장 풍부한 플러그인 신뢰 정보. 최선 노력 |
| 채택(생성) | Anthropic `skill-creator`(Codex 동명 시스템 스킬) | 재사용할 것이 없을 때만 생성 |
| 채택(분야) | Epic Unreal MCP와 플러그인, `document-skills`, Remotion 공식 스킬, Codex `imagegen`, Replicate MCP, Unity AI Assistant MCP | 분야별 공식 1순위. 라이선스·계정 조건을 계획표에 명시 |
| 참고 | `claude-automation-recommender` | 신호 → 추천 표, 카테고리당 1~2개 |
| 참고 | `ssaarthakk/dev-setup`, `ugurozpinar/agent-ready`, mattpocock setup | 한 메시지 확정, 승인 전 무쓰기, 고정 커밋, 파일 전체 열람, 추천 답 먼저 |
| 참고 | revfactory/harness `evolve`·트리거 평가, OpenAI `plugin-eval` | 생성한 스킬의 평가 |
| 참고 | `migrate-to-codex` 대응표, `skills-lock.json` 해시, super-bootstrap receipt | 호스트 대응표, 셋업 기록 |
| 배제 | ruler, skill-genie, agent-doctor | 정본 이중화, `@main` 원격 스크립트를 셸로 바로 실행 |
| 배제 | super-bootstrap·harness 통째 도입 | 무조건 설치하는 훅, 자동 `git init`·커밋, Claude 전용 기능 |
| 배제 | `-g -y` 설치, 커밋 미고정 `skill-installer`, MCP 전체 자동 승인 설정 | 승인 없는 설치·쓰기 |
| 배제 | Smithery 검색, mcp.so·MCP Market 자동 질의 | 검색 500, `/api/` 금지 또는 신호 약함 |
| 배제 | 원격 스킬 검수 MCP | 후보 내용을 제3자에게 전송 |

## 신뢰에 관한 관찰

- 어느 디렉터리도 안전을 보증하지 않는다. 같은 스킬을 두고 스캐너 판정이 엇갈린 사례가 있었다.
- skills.sh에서 서로 다른 소유자가 같은 이름의 스킬로 각각 약 100만 설치를 기록한 패턴이 있었다. 설치 수는 보조 신호로만 쓴다.
- 깨끗한 버전을 여러 번 낸 뒤 악성 코드를 넣은 MCP 패키지 사례가 있다. 버전을 고정하고 업데이트도 계획 항목으로 다룬다.

## 실행할 때 다시 확인할 사실

| 쟁점 | 상태 |
|---|---|
| Epic Unreal Claude 플러그인 진위 | Anthropic 공식 마켓에 Epic Games로 수록, 다른 디렉터리는 org 미검증 표시. 공식으로 취급하되 마켓 파일의 `author`·`source`를 대조 |
| UE 5.8 MCP 기본 활성 | 출처가 엇갈림. 꺼져 있다고 가정하고 실측 |
| openai/plugins 규모 | 세는 단위가 다름. 마켓 파일 기준 |
| Codex 사용자 스킬 경로 | 공식 문서의 `~/.agents/skills`를 따름. `skill-installer`는 `~/.codex/skills`에 설치 |
| Codex의 `.agents/skills` 인식 | 공식 문서로 확인됨 |
| Remotion 스킬 위치 | 현재 문서는 `.agents/skills` + `.claude/skills` |
| 문서 스킬 라이선스, 스캐너 패키지 배포처 | 복사·설치 전 LICENSE와 패키지 페이지 확인 |
| Codex `imagegen` 번들 버전 | `codex --version`으로 확인. CLI가 PATH에 없으면 project-setup 호스트 감지 순서 |

## 주요 출처

- [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=figma&version=latest)
- [claude-plugins-official marketplace.json](https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json), [anthropics/skills](https://github.com/anthropics/skills)
- [openai/plugins marketplace.json](https://github.com/openai/plugins/blob/main/.agents/plugins/marketplace.json), [openai/skills(폐기 공지)](https://github.com/openai/skills)
- [Codex Build skills](https://learn.chatgpt.com/docs/build-skills), [Codex MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)
- [Claude Code memory](https://code.claude.com/docs/en/memory), [Claude Code MCP](https://code.claude.com/docs/en/mcp)
- [skills.sh](https://skills.sh/), [skills.sh audits](https://skills.sh/audits), [ClaudePluginHub](https://www.claudepluginhub.com/), [AgenticSkills methodology](https://agenticskills.io/methodology), [Smithery future](https://smithery.ai/future)
- [Epic: Unreal MCP](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-mcp-in-unreal-editor), [Epic Claude Code 플러그인](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin), [UnrealEngine.gitignore](https://raw.githubusercontent.com/github/gitignore/main/UnrealEngine.gitignore)
- [Unity AI MCP](https://unity.com/blog/unity-ai-mcp-how-to-get-started), [Remotion AI skills](https://www.remotion.dev/docs/ai/skills), [Remotion license FAQ](https://www.remotion.dev/docs/license/faq), [Replicate MCP](https://mcp.replicate.com/)
- [skill-creator](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/skill-creator/skills/skill-creator/SKILL.md), [plugin-eval](https://github.com/openai/plugins/tree/main/plugins/plugin-eval), [migrate-to-codex](https://github.com/openai/skills/blob/main/skills/.curated/migrate-to-codex/SKILL.md)
- [ssaarthakk/dev-setup](https://github.com/ssaarthakk/dev-setup), [revfactory/harness](https://github.com/revfactory/harness), [super-bootstrap](https://github.com/RockyHong/super-bootstrap), [ruler](https://github.com/intellectronica/ruler)
- [postmark-mcp 사례](https://www.theregister.com/2025/09/29/postmark_mcp_server_code_hijacked/)
