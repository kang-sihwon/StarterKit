# 스킬 모음 통합 조사

조사일: 2026-11-15. 목적은 특정 제품의 스킬 설치가 아니라 새 프로젝트에 복사할 범용 스타트킷이다. 아래는 원본 방법을 비교해 독립적으로 재작성한 흐름이다. 원본 번들의 코드·훅·런타임·브랜드별 명령을 함께 설치하지 않았다.

## 조사 순서와 범위

먼저 CCL의 `Docs/AgentToolingResearch.md`, `AgentToolingResearch/SkillReview.md`, `AgentToolingResearch/BundleReview.md`를 읽었다. 기존 CCL 통합의 점진적 문서 로딩, 호출자 중심 설계, 검증 증거, 품질 하한, 반복 오류의 구조적 교정을 출발점으로 삼았다. 게임 엔진·서사·경로·자동 제출 규칙은 옮기지 않았다.

[소개 영상](https://www.youtube.com/watch?v=nTwbveOwuS4&t=317s)의 한국어 자동 자막으로 단계별 비교 의도를 확인했다. 자동 자막의 고유명사·설명은 확정 근거로 삼지 않고 각 원본 저장소의 README, 트리, 선택한 핵심 SKILL/명령/에이전트 문서로 대조했다.

7개 저장소의 조회 시점 커밋과 상세 검토 대상은 [출처 목록](research-sources.json)에 고정했다. 긴 파일은 관련 절을 선별해 읽었다. 전체 스킬·연결 스크립트·런타임의 전수 감사나 설치·실행 비교는 아니다. 아래 '강점'은 읽은 원문에서 도출한 설계 판단이다.

잘린 링크는 원본으로 확인했다: Addy는 `addyosmani/agent-skills`, pstack은 `cursor/plugins/pstack`이다. Feature Dev는 현재 [공식 플러그인 저장소](https://github.com/anthropics/claude-plugins-official/blob/b5b01ac4f889fec0c4c6bb89f27ca7c8574473f6/plugins/feature-dev/README.md)를 조사했다.

## 각 모음의 강점과 반영

| 모음·원본 | 강점 | 스타트킷 반영 |
|---|---|---|
| [Superpowers](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md) | 요구 탐색→계획→작은 구현의 연결, 실패 확인을 포함한 TDD, 원인부터 찾는 디버깅, 완료 전 실제 증거, 피드백의 기술적 검증 | dev-design의 대화형 기획 / dev-workflow / dev-implement / dev-debug; 위험에 맞는 테스트, 증거 기반 완료 |
| [gstack](https://github.com/garrytan/gstack/blob/0326b144af36676d599dcf63a9fad9a870d22ed6/README.md) | 제품 전제부터 묻는 office-hours, 제품·엔지니어링·UX의 다른 관점, 품질 기준 약화 탐지, 실제 표면 QA, 테스트가 보호하는 계약 평가 | 요구의 필요성·대안, 3관점 리뷰, UI 상태·접근성, 실제 Drive, 테스트 삭제 근거 |
| [Matt Pocock skills](https://github.com/mattpocock/skills/blob/5863806dd4e15c63174bee4e7515a4256792ecfa/README.md) | 필요한 스킬만 불러오는 구성, 용어·모델·결정 일관성, 호출자 중심의 깊은 모듈, 삭제 사고실험, 의사결정 지도와 세션 인계 | 짧은 8개 스킬, DiscoveryDesign, Work·Decision 양식, 단일 문서 소유 |
| [Addy Osmani agent-skills](https://github.com/addyosmani/agent-skills/blob/39b723ceebf81474d0557c1fecd01eddab585563/README.md) | 명시적 품질 하한, 작은 끝단 간 구현, 실제 버전·원본 문서 기반 구현, 중요한 주장에 대한 반대 증거 탐색 | Implementation의 품질 하한, dev-review, 조건부 전문 검사, 검증 한계 표시 |
| [pstack](https://github.com/cursor/plugins/blob/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/README.md) | 인터페이스 우선 설계, 숨은 영향 범위, 벤치마크의 정확성과 공정성, 실행 가능한 기능 검증 지도, 반복 실패 교정, 필요한 경우 제한된 형식 검증 | 영향 범위·성능 7문항·Launch/Doctor/Drive/Evidence/Cleanup·Learning·SpecialistChecks |
| [Feature Dev](https://github.com/anthropics/claude-plugins-official/blob/b5b01ac4f889fec0c4c6bb89f27ca7c8574473f6/plugins/feature-dev/commands/feature-dev.md) | 기존 코드 탐색에서 호출·데이터·계층을 추적, 명확화·대안·구현·검토의 단계 연결, 파일 근거가 있는 리뷰 | dev-design의 실제 경로 확인, 설계 대안·작업 분할, 근거 중심 3관점 리뷰 |
| [GitHub Spec Kit](https://github.com/github/spec-kit/blob/2ee2b1e8005905db05f5717300a469b3068b908f/README.md) | 원칙·사양·계획·작업·검증의 연결, 명확화, 모호함·모순·커버리지 분석, 실제 구현과 사양의 수렴 확인 | Feature의 FR/SC/T 연결, 최종 누락/부분/모순/요청 밖 대조, 변경 근거 기록 |

## 중복과 충돌의 해결

| 원본 방식이 충돌하는 지점 | 통합 선택·트레이드오프 |
|---|---|
| 모든 작업의 긴 설계·반복 승인 | 규모별 경로를 사용한다. 작은 수정은 빠르지만 큰 작업은 완료 기준·영향·검증을 명시해야 한다. |
| 일률적 TDD·순서 위반 코드 삭제 | 중요한 행동·회귀에 실패→성공을 적용한다. 사소한 변경은 맞는 검사를 사용하고 기존 사용자 코드는 보존한다. |
| 강제 다중 에이전트·다중 모델 | 관점은 분리하되 기본은 단일 에이전트다. 독립성이 필요하면 그 한계를 밝히고 명시적 요청 시에만 위임한다. |
| 모든 기능의 Spec Kit 문서 세트 | 복잡한 기능에 ID 추적을 사용한다. 작은 작업의 문서 부담을 줄이는 대신 필요한 증거는 유지한다. |
| 고정 스택·브라우저 런타임·엔진 도구 | UI/API/CLI/라이브러리 표면을 프로젝트별로 선택한다. 시작 시 제품 실행 절차는 미정이다. |
| 자동 Git 제출·배포·외부 이슈 | 요청받은 범위만 실행한다. 리뷰·출시 점검은 게시 권한으로 해석하지 않는다. |
| 규칙만 늘리는 회고 | 구조·타입·자동 검사·행동 테스트를 먼저 검토한다. 현재 자동 강제와 문서 규칙을 구분한다. |
| 모든 전문 검사 상시 적용 | 보안·UI·API·마이그레이션·운영·형식 검증은 변경과 위험에 따라 적용한다. 범용성은 높지만 프로젝트별 명령 설정이 필요하다. |

## 방법별 추적 근거

- 아이디어·기획에서 계획으로: [brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md), [writing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md). [Ideation](Ideation.md)에 목적 탐색·대안·초안·다음 단계 전환을 보완했다. 원본의 절차를 그대로 이식하지 않고 기존 권한·확정 요구·초안 위임을 존중하도록 재작성했다.

- 원인 탐색·검증과 피드백: [systematic-debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md), [verification-before-completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md), [receiving-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/receiving-code-review/SKILL.md).
- 제품 전제·품질 기준·실제 QA: [office-hours](https://github.com/garrytan/gstack/blob/0326b144af36676d599dcf63a9fad9a870d22ed6/office-hours/SKILL.md), [review](https://github.com/garrytan/gstack/blob/0326b144af36676d599dcf63a9fad9a870d22ed6/review/SKILL.md), [qa-only](https://github.com/garrytan/gstack/blob/0326b144af36676d599dcf63a9fad9a870d22ed6/qa-only/SKILL.md), [test-audit](https://github.com/garrytan/gstack/blob/0326b144af36676d599dcf63a9fad9a870d22ed6/test-audit/SKILL.md).
- 깊은 모듈·용어·인계: [codebase-design](https://github.com/mattpocock/skills/blob/5863806dd4e15c63174bee4e7515a4256792ecfa/skills/engineering/codebase-design/SKILL.md), [domain-modeling](https://github.com/mattpocock/skills/blob/5863806dd4e15c63174bee4e7515a4256792ecfa/skills/engineering/domain-modeling/SKILL.md), [wayfinder](https://github.com/mattpocock/skills/blob/5863806dd4e15c63174bee4e7515a4256792ecfa/skills/engineering/wayfinder/SKILL.md).
- 품질 하한·점진 구현·원본 근거: [constraint-driven](https://github.com/addyosmani/agent-skills/blob/39b723ceebf81474d0557c1fecd01eddab585563/skills/constraint-driven-development/SKILL.md), [incremental](https://github.com/addyosmani/agent-skills/blob/39b723ceebf81474d0557c1fecd01eddab585563/skills/incremental-implementation/SKILL.md), [source-driven](https://github.com/addyosmani/agent-skills/blob/39b723ceebf81474d0557c1fecd01eddab585563/skills/source-driven-development/SKILL.md), [doubt-driven](https://github.com/addyosmani/agent-skills/blob/39b723ceebf81474d0557c1fecd01eddab585563/skills/doubt-driven-development/SKILL.md).
- 영향·성능·교정·실행 지도: [blast-radius](https://github.com/cursor/plugins/blob/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/blast-radius/SKILL.md), [benchmark-checklist](https://github.com/cursor/plugins/blob/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/benchmark-checklist/SKILL.md), [correct](https://github.com/cursor/plugins/blob/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/correct/SKILL.md), [create-verification-skill](https://github.com/cursor/plugins/blob/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/create-verification-skill/SKILL.md).
- 기존 코드 탐색: [code-explorer](https://github.com/anthropics/claude-plugins-official/blob/b5b01ac4f889fec0c4c6bb89f27ca7c8574473f6/plugins/feature-dev/agents/code-explorer.md).
- 요구 연결·대조: [analyze](https://github.com/github/spec-kit/blob/2ee2b1e8005905db05f5717300a469b3068b908f/templates/commands/analyze.md), [converge](https://github.com/github/spec-kit/blob/2ee2b1e8005905db05f5717300a469b3068b908f/templates/commands/converge.md).

## 적용 상태와 한계

8개 통합 스킬과 필요한 참조 문서·양식으로 반영했다. 원본 플러그인을 설치한 상태가 아니므로 원본 slash command, 브라우저 바이너리, telemetry, hook, agent 실행 설정은 제공하지 않는다. upstream의 모든 기능을 동일하게 복제했다는 의미도 아니다.

현재 강제 수단과 미구현 제품 검사는 [Learning](Learning.md), 실행한 구성 검증은 [Validation](Validation.md)에 기록한다. 새 프로젝트별 실제 사용으로 스킬 선택·절차 효과를 추가 확인해야 한다.

## 전체 재검토 후 보완

같은 고정 스냅샷에서 worktree·브랜치 마무리·스킬 행동 평가·기간 회고·요구 품질 checklist·규칙 개정 절차를 추가 대조했다. [ReviewAudit](ReviewAudit.md)에 발견한 충돌과 보완을 기록했고, [Lifecycle](Lifecycle.md)과 [SkillMaintenance](SkillMaintenance.md)로 조건부 절차를 연결했다. 원본의 강제 승인 메뉴·자동 위임·고정 지표는 프로젝트 권한 및 규모별 흐름과 조정했다.

Superpowers의 초기 기획 보완 이후 나머지 6개 모음을 다시 대조했다. [SixBundleReview](SixBundleReview.md)에 원문 근거·9개 절차 보완·기본 행동 평가 9개와 재시험 1개를 기록했다. gstack의 추가 상세 출처 5개는 출처 목록의 sixBundleReview에 고정했다.
