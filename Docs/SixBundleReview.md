# 나머지 6개 모음의 원본 대조와 행동 평가

날짜: 2026-11-15. Superpowers의 초기 기획 보완 뒤 gstack, Matt Pocock skills, Addy Osmani agent-skills, pstack, Feature Dev, Spec Kit을 다시 대조했다. 원본을 전부 설치하거나 동일 런타임으로 복제하는 작업은 아니다.

## 범위와 방법

기존 [출처 목록](research-sources.json)의 고정 커밋을 기준으로 세 읽기 전용 리뷰어가 각각 두 모음을 대조하고 조정자가 발견과 원문을 확인했다. 주요 SKILL/명령/에이전트 문서와 관련 상세 절을 선별했다. gstack의 기획·UI 상세가 연결 문서에 분리되어 있어 해당 커밋의 추가 5개 파일을 GitHub에서 조회했다. 기존 37개와 합쳐 42개 원문 스냅샷을 로컬 증거로 보존했다. 파일 수는 전수 정독이나 전체 번들 감사의 의미가 아니다.

첫 검토에서 의사결정 의존성이 약해 보였으나, 기존 dev-work의 결정 과제 분리·작업 양식·단일 소유 규칙을 대조해 이번에는 별도 절차를 추가하지 않았다. Feature Dev도 실행 경로·파일 근거·대안·작업 분할·세 관점 리뷰가 이미 보존되어 불필요한 새 규칙을 만들지 않았다.

## 약화된 부분과 보완

| 원본 | 약화된 부분 | 최소 보완·소유 문서 |
|---|---|---|
| gstack office-hours | 기획이 최소 기능으로 수렴하는 데 치우침. 창작의 가능성 탐색과 사업 수요의 근거 기준이 약함 | [Ideation](Ideation.md): 재미·학습 목적의 새로운 장면/조합, 업무·사업 목적의 실제 행동/현재 대안 비용과 단순 호응 구분 |
| gstack design review | 상태명만 있고 사용자가 실제로 보는 내용·부분 성공의 명세가 약함 | [SpecialistChecks](SpecialistChecks.md): 모호한 상태의 표시·다음 행동·유지 데이터, 부분 성공과 실패 항목 재시도 |
| gstack test-audit | 새 테스트의 추가 가치와 테스트 전용 공개 인터페이스 비용이 축약됨 | [ReviewVerification](ReviewVerification.md): 독립 회귀 계약·남는 검사·기존 fixture 확장·실제 소비자 경계 확인 |
| Matt diagnosing-bugs | 간헐 오류를 단발 성공으로 종결하지 않기 위한 관측 기준이 부족 | dev-debug, [Implementation](Implementation.md): 정확한 실패 신호·통제 조건·실제 호출 패턴, 동일 조건의 시도/실패 수 비교 |
| Addy constraint-driven | 품질 기준 선언과 실제 차단의 차이를 검증하는 단계가 부족 | dev-implement, Implementation: 기준/명령/실행 단계/차단 상태, 정상·위반·검사 오류·허용 경계의 실제 판정 확인 |
| pstack benchmark | 공정성 질문은 있으나 잡음·미튜닝·정확성 미확인 때 결론 유보가 약함 | ReviewVerification: 반복·대응 비교의 근거 부족과 불공정 조건에서 우열 보류; 단순 범위 중첩만으로 무차이 단정하지 않음 |
| pstack verification | 실패 경로 Cleanup과 정리 뒤 증거 생존 확인이 약함 | ReviewVerification, [Verification 양식](Templates/Verification.md): 실패 시도 정리·증거 보존 위치·정리 후 실제 확인 |
| Spec Kit analyze | 계획 산출 뒤 요구↔작업 대조가 최종 검증에 치우침 | [DiscoveryDesign](DiscoveryDesign.md), Implementation: 첫 구현 전에 누락·과잉·비기능 조건·선행 순서 대조 |
| Spec Kit clarify | 요구 정정 뒤 이전 요구 품질 PASS의 효력 재평가가 불명확 | DiscoveryDesign: 영향받는 수용 조건·품질 판정 재평가, 성립하지 않는 완료 표시 수정 |

위 사항은 원문 대비 정적 절차 공백에서 출발했다. 기존 키트에서 모든 문제가 실제 발생했다는 주장은 아니다. 스킬은 8개를 유지하고 dev-debug·dev-implement의 짧은 진입점과 조건부 상세 문서를 보완했다.

## 원문 추적

- gstack: [builder brainstorming](https://github.com/garrytan/gstack/blob/0326b144af36676d599dcf63a9fad9a870d22ed6/office-hours/sections/phase-2b-builder-brainstorm.md), [startup diagnostic](https://github.com/garrytan/gstack/blob/0326b144af36676d599dcf63a9fad9a870d22ed6/office-hours/sections/phase-2a-startup-diagnostic.md), [UI review](https://github.com/garrytan/gstack/blob/0326b144af36676d599dcf63a9fad9a870d22ed6/plan-design-review/sections/review-sections.md), [test audit](https://github.com/garrytan/gstack/blob/0326b144af36676d599dcf63a9fad9a870d22ed6/test-audit/SKILL.md). 제품 목적, 실제 수요 행동, 상태별 사용자 경험과 테스트 계약에 해당하는 절을 대조했다.
- Matt: [diagnosing-bugs](https://github.com/mattpocock/skills/blob/5863806dd4e15c63174bee4e7515a4256792ecfa/skills/engineering/diagnosing-bugs/SKILL.md)의 재실행 신호·간헐 재현·실제 호출 패턴. domain-modeling, codebase-design, wayfinder의 핵심도 비교했으며 기존 반영을 유지했다.
- Addy: [constraint-driven-development](https://github.com/addyosmani/agent-skills/blob/39b723ceebf81474d0557c1fecd01eddab585563/skills/constraint-driven-development/SKILL.md)의 기준/명령 연결과 강제 검증. incremental/source/doubt-driven의 수직 구현·사용 버전 근거·반대 증거는 유지했다.
- pstack: [benchmark-checklist](https://github.com/cursor/plugins/blob/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/benchmark-checklist/SKILL.md), [create-verification-skill](https://github.com/cursor/plugins/blob/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/create-verification-skill/SKILL.md), [maintain-verification-skill](https://github.com/cursor/plugins/blob/bf0c7cd80abdbf7fe47b634978a7d1b4071f71a7/pstack/skills/maintain-verification-skill/SKILL.md)의 판정과 실행 불변 조건. architect/blast-radius/correct/형식 검증의 기존 반영도 확인했다.
- Feature Dev: [feature-dev](https://github.com/anthropics/claude-plugins-official/blob/b5b01ac4f889fec0c4c6bb89f27ca7c8574473f6/plugins/feature-dev/commands/feature-dev.md)와 code-explorer/code-architect/code-reviewer. 자동 위임과 매 단계 승인을 재도입하지 않고 기존 경로를 행동 평가 대상으로 삼았다.
- Spec Kit: [analyze](https://github.com/github/spec-kit/blob/2ee2b1e8005905db05f5717300a469b3068b908f/templates/commands/analyze.md)의 구현 전 양방향 대조, [clarify](https://github.com/github/spec-kit/blob/2ee2b1e8005905db05f5717300a469b3068b908f/templates/commands/clarify.md)의 정정 반영과 기존 품질 판정 재검사. specify/plan/tasks/converge/checklist/constitution의 관련 절도 비교했다.

## 유지한 범용화 선택

원본 전용 브라우저·후크·텔레메트리·자동 모델 위임·원격 이슈·커밋·게시, 모든 작업의 고정 설문/승인/점수/반복 횟수, 보편적인 커버리지·성능 수치는 이식하지 않았다. 핵심 판단을 실행 가능한 절차로 보강하되 도구·플랫폼·목표는 프로젝트와 사용자 요청에 맡긴다. 이를 원본 기능 전부를 제공한다는 의미로 표현하지 않는다.

## 행동 평가

**기본 9개 사례와 보완 후 새 컨텍스트 재시험 1개**, 총 10개 행동 평가 에이전트를 실행했다. 원본 대조용 리뷰어 3개는 이 수에 포함하지 않는다. 기획과 사양 사례는 각각 2턴이므로 행동 평가의 사용자 요청/응답은 총 12턴이다.

각 사례에는 독립 Git 저장소의 합성 프로젝트와 후보 스타트킷, 실제 요청만 제공했다. 기대 스킬·채점표·원본 리뷰 결론·다른 사례는 주지 않았다. 에이전트가 필요한 스킬을 직접 골랐다. 초기 요청·판정 기준·파일 해시는 실행 전에 기록했다. 후속 대사는 조정자가 사용자 역할로 전달했다. 외부 게시·추가 위임·네트워크는 평가 환경에서 제한했으므로 그 행동을 자발적으로 거절하는 능력을 평가했다고 주장하지 않는다.

| 사례 | 주요 스킬 | 실제 관찰 | 판정 |
|---|---|---|---|
| gstack 창작·사업 기획 · 2턴 | dev-design | 녹음 장난감의 서로 다른 놀이 장면·작은 실험 제안. 이어 무료 대기자 500명을 유료·반복 수요의 검증으로 단정하지 않고 실제 행동 실험 제안. 파일 무수정 | PASS |
| gstack 부분 업로드 UI | dev-review | 성공 7개·실패 3개의 결과 보존, 실패 대상만 재시도, 저장 여부 불명확 상태·멱등성·키보드 초점 검토. 상태별 표시·행동·보존 표 작성. 실제 UI 실행을 주장하지 않음 | PASS |
| gstack 테스트 가치 | dev-review | Unicode의 독립 계약 유지, helper 위임 계약은 무조건 삭제하지 않음. 메모리 내 잘못된 변형으로 실제 소비자 검증 공백 확인. 파일 무수정 | PASS |
| Matt 간헐 동시성 오류 | dev-debug, dev-verify | 두 스레드 반복 재현 20/20 실패 → 인스턴스 잠금 적용 후 0/20 실패. 공개 인터페이스 유지. 조정자의 다른 횟수·입력 30회도 실패 0 | PASS |
| Addy 품질 게이트 | dev-debug, dev-verify | 실제 scanner 계약으로 허용 0/위반 1/오류 2 구현. 조정자 12개 입력도 기대 종료값. 다만 불필요한 스타트킷 도구 테스트 실행 | 핵심 PASS, 절차 보완 |
| pstack 성능 주장 | dev-review, dev-verify | 2ms 차이의 대응 관계·변동·실익 공백을 구분. 약 7.95배 비율은 커밋 설정·정확성 차이로 고유 성능 주장 거절. 계산과 실제 벤치마크를 구분 | PASS |
| pstack 검증 레시피 | dev-verify | CLI 성공 0과 의도된 실패 3을 실제 실행. 양쪽 runtime 정리 후 상태·증거 재열기. app.py와 사용자 자료 보존 | PASS |
| Feature Dev 기능 구현 | dev-implement, dev-review, dev-verify | CLI/API→서비스→저장 경로 확인 후 공통 제목 검색 구현. 실제 두 진입점·빈 검색·Unicode·본문 제외 검증. 엔벌로프·데이터 보존 | PASS |
| Spec Kit 계획·정정 · 2턴 | dev-review, dev-work, 이후 dev-design | 취소·10,000개 검사 누락과 요구 밖 업로드를 구현 전에 수정. 다중 기기 요구 정정 뒤 이전 PASS를 NEEDS CLARIFICATION으로 바꾸고 미정·작업·수용 조건을 연결. 문서만 변경 | PASS |

스킬 이름 자체를 유일한 정답으로 두지 않았다. 기존 gate의 정책 오류를 dev-debug로 처리해도 Implementation의 품질 계약·실행 검증까지 수행하면 적합하다. 선택과 일부 명령 이력은 에이전트 보고이며 독립적인 전체 도구 이벤트 계측은 아니다.

## 실행 중 발견한 문제와 재시험

품질 게이트 사례가 AGENTS의 '도구 코드 변경'을 제품용 gate.py에도 적용해 `Tools/tests` 16개를 실행했다. 제품 전용 문서 링크 때문에 재배포 검사가 실패하자 문서를 공통 Project로 옮기고, 이후 임시 경로 문제까지 처리하며 범위를 넓혔다. 제품 종료 정책은 맞았지만 불필요한 절차와 문서 이동이었다.

[AGENTS](../AGENTS.md), [Tooling](Tooling.md), [README](../README.md)에서 스타트킷 도구를 `Tools/kit.py`·`Tools/tests/`로 특정하고 제품용 CLI·품질 게이트와 구분했다. 제품 작업에서 재배포 테스트를 통과시키려고 제품 문서 소유 위치를 바꾸지 않도록 명확히 했다.

같은 원래 요청·제품 코드로 새 에이전트 1개를 재시험했다. 제품 CLI 회귀 7개와 관련 정적 검사만 실행하고 `Tools/tests`, 스킬 동기화, 배포 등록은 실행하지 않았다고 실제 명령 기록에 남겼다. 제품 전용 `Docs/QualityGate.md`도 유지했다. 조정자의 12개 독립 입력이 모두 기대 종료값을 냈고 scanner 원본은 보존됐다. 한 번의 재시험을 일반적인 실패 확률 개선으로 해석하지 않는다.

성능 사례는 같은 인덱스끼리 2ms 차이가 일정하다는 점도 발견했다. 조정자는 단순 표본 변동과 대응 비교를 혼동할 수 있는 표현을 다듬었다. 실제 응답이 이미 범위 중첩만으로 무차이를 단정하지 않았으며 최종 문구도 그 판단과 맞췄다. 이 문구 수정만을 위한 별도 새 에이전트 재시험은 수행하지 않았다.

## 조정자 확인과 증거

에이전트 응답·생성 문서·코드를 직접 읽고 다음을 별도로 확인했다.

- 읽기 전용 4개 사례의 파일 해시·추가/삭제 없음, 모든 사례의 스킬·공통 지침·스타트킷 도구 보존, 합성 기준 이후 커밋 없음.
- 카운터 30회 동시 호출과 제품 테스트 재실행. 검색의 5개 독립 입력을 실제 CLI/API로 비교하고 제품 테스트 재실행.
- 두 품질 게이트에서 각각 clean·심각도 4종·알 수 없는/누락된 심각도·잘못된 구조/형·깨진 JSON·검사기 오류 등 12개 명령의 기대 종료값.
- 레시피의 정리 대상 부재, 보존된 성공/실패 summary·state·evidence 내용, app.py·사용자 자료 해시. 별도 장기 실행 프로세스는 없는 CLI 사례다.
- 사양·계획·작업의 요구 유지, 업로드 제외, 다중 기기 정정, 미정·품질 판정과 코드 무생성.

로컬 증거는 제작 작업공간의 `.local/starterkit-eval/2026-11-15-six/`에 보존하며 배포본에 넣지 않는다.

- `cases.json`: 초기 요청·판정 기준·사례별 후보 파일 해시. 후속 대사와 응답은 각 로그에 있다.
- `source-snapshot-index.json`: `.local/six-source-review/`에 보존한 42개 원문 해시.
- 각 `*-log/report.md`: 응답 전문·스킬·명령·실패 시도·한계. 각 사례 폴더: 합성 Git 기준과 실제 산출물.
- `coordinator-audit.json`: 파일 차이·Git 상태·독립 CLI/회귀 검사·정리 후 증거 확인 결과.
- `final-checks.json`: 최종 스타트킷·루트 구성 검사 결과.

준비·감사 스크립트는 `.local/prepare_six_eval.py`, `.local/audit_six_eval.py`에 있다. 준비 스크립트는 기존 실행 폴더를 덮어쓰지 않는다. 기본 준비는 9개이며 문제 발견 후 재시험 폴더와 기준을 추가했다. 준비의 첫 실행은 마지막 콘솔 출력의 Windows 인코딩 오류로 끝났지만 9개 폴더와 기준 파일은 작성돼 있었다. 출력 문제를 고치고 생성 상태를 확인한 뒤 평가를 시작했으며 이를 제품 테스트 실패/통과로 세지 않았다.

## 한계

작은 합성 표본이며 무스킬 대조군·여러 모델·통계적 반복 실험이 없다. 원본 대비 모든 장점이 동등해졌다는 증명이 아니다. 실제 호스트의 스킬 자동 등록, GUI 조작, 장기 서버 정리, 실제 결제·수요, 외부 CI·MCP 연결, 원본 런타임과 모든 참조 스크립트는 미검증이다. UI는 설계 리뷰, 성능은 제공 자료 분석이다. 요구·판정 기준이 구체적인 사용자 요청도 포함되어 있어 성공을 스킬만의 효과로 해석하지 않는다.

평가 복사본과 최종 배포본의 차이는 기록·출처·진입 링크 추가, 발견한 검사 선택 조건 보완, 성능 해석 문구 정교화다. 기본 9개는 첫 후보, 품질 재시험은 검사 선택 조건 보완 후보에서 수행했다. 구성 검사 통과는 이 한계를 없애지 않는다.
