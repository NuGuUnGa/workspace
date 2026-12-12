# AGENTS.md

## 문서 우선순위

| 순서 | 기준 | 적용 |
|---|---|---|
| 1 | 사용자가 가장 최근에 확정한 요구사항 | 현재 작업 범위와 명시적으로 변경한 요구사항 |
| 2 | [AGENTS](AGENTS.md) | 지속적인 개발 및 작업 규칙 |
| 3 | [PROTOTYPE](docs/PROTOTYPE.md) | 현재 개발 범위와 완료 기준 |
| 4 | [DECISIONS](docs/DECISIONS.md) | 확정한 기술적 결정과 근거 |
| 5 | [SECURITY](docs/SECURITY.md) | 필수 보안 요구사항 |
| 6 | [ARCHITECTURE](docs/ARCHITECTURE.md), [PROTOCOL](docs/PROTOCOL.md) | 구현 구조와 통신 계약 |
| 7 | [STATUS](docs/STATUS.md) | 현재 구현·검증 상태와 다음 작업 |
| 8 | [VISION](docs/VISION.md), [ROADMAP](docs/ROADMAP.md) | 장기 목표와 마일스톤 |
| 9 | [CODEX_PROMPT](CODEX_PROMPT.md) | 최초 구현 당시의 지시와 요구사항 기록 |

요구사항은 이 순서로 해석하고, 구현·검증에 관한 사실은 실제 코드와 실행 증거로 확인한다. 문서가 충돌하면 문서·항목, 관찰한 근거, 영향, 해결 여부를 [DECISIONS](docs/DECISIONS.md)에 기록한다. 중요한 요구사항이나 확정 결정을 바꿔야 해결되는 충돌은 사용자가 결정할 때까지 보류한다. 일반 기능 요구사항을 근거로 필수 보안 정책을 완화하지 않는다.

## 저장소 역할

- [NuGuUnGa/workspace](https://github.com/NuGuUnGa/workspace)는 tili(틸리)의 공식 기획·개발 관리 저장소다. 개발 규칙, 상세 명세, 결정, 진행 상황, 변경 이력, 검증 계획과 결과를 여기서 관리한다. 기존 소스와 Git 이력은 초기 개발 기록으로 보존한다.
- [NuGuUnGa/tili](https://github.com/NuGuUnGa/tili)는 공식 개발 저장소다. 신규 앱·Agent 및 공통 패키지, 모델, 프로토콜과 스키마, 테스트·fixture, 리소스, 빌드·의존성 설정 및 CI·배포 코드는 여기에 작성한다. README와 이 문서를 가리키는 최소 AGENTS.md를 개발 저장소에 둔다.

## 작업 시작

[조직 기여 가이드][contributing]와 [GitHub 공통 설정 가이드][github-setup]를 따른다.

1. 작업이나 Codex 대화를 시작할 때 두 저장소의 공식 원격 주소, 현재 브랜치, 추적 브랜치와 작업 트리를 확인한다.
2. 두 공식 원격에서 변경을 가져와 현재 브랜치와 비교한다. 기존 사용자 변경을 보존하며 안전하게 동기화한다. 분기나 충돌이 있으면 변경과 이력을 확인하고 안전한 작업부터 진행한다. 접근이 실패하면 원인과 영향을 기록하고, 최신 기획 확인이 필요한 주요 요구사항 또는 아키텍처 변경은 보류한다.
3. workspace의 최신 AGENTS.md, [README](README.md), [STATUS](docs/STATUS.md), [DECISIONS](docs/DECISIONS.md), [KNOWN_ISSUES](docs/KNOWN_ISSUES.md)를 읽는다. 작업에 맞춰 PROTOTYPE, VISION, ROADMAP, DEVELOPMENT, ARCHITECTURE, PROTOCOL, SECURITY, TEST_PLAN 및 TEST_REPORT를 읽는다.
4. tili의 실제 코드와 실행 증거를 문서와 대조해 작업 범위를 정한다. 완료된 기능은 재사용하고 요청과 관련된 미완료·회귀 부분부터 진행한다.
5. 기존 Issue와 PR을 확인한다. 변경을 추적하는 Issue를 찾거나 만든 뒤 최신 `origin/main`에서 Issue 번호가 포함된 작업 브랜치를 만든다.

## 개발 원칙

- Swift/SwiftUI 네이티브 앱과 공통 계약을 사용하고 UI와 기능 로직을 분리한다. v0.1의 세부 범위는 PROTOTYPE을 따른다. 실제 연결과 시스템 제어를 작은 단위로 검증한다.
- 최종 UI/UX 및 브랜드 디자인은 프로젝트 소유자가 제작한다. 라이선스는 사용자 결정으로 남긴다.
- 인증된 TLS, 명시적 권한, 액션 허용 목록, 안전한 토큰 저장 및 민감정보 없는 로그를 적용한다. 임의 원격 명령과 원격 Codex 신규 프롬프트를 허용하지 않는다.
- 공식 API와 설치된 SDK·프로토콜을 확인한다. 가짜 데이터는 명시적 데모와 테스트에서만 쓰고, 실제로 확인한 상태만 실시간 또는 성공으로 표시한다.
- 신규 의존성, 큰 기술 변경, 추가 비용, 외부 계정 인증, 시스템 권한 승인, 원격 저장소 생성, 저장소 공개 범위 변경 또는 공개 배포가 필요하면 사용자 확인을 받는다.

## 변경 및 작업 완료

모든 변경은 **Issue → Branch → 구현 → Test → Commit → Push → PR → CI → Review → Merge** 순서로 진행한다.

1. 변경 범위와 민감정보 포함 여부를 확인하고 관련 빌드·테스트를 실행한다. 문서의 링크, 사실, 범위와 재현 절차를 검증한다. 구현 여부와 실제 검증 범위를 구분하고 차단 사유를 기록한다.
2. Conventional Commits 형식으로 해당 저장소의 변경을 커밋한다. 작업 브랜치만 푸시하고 원격 SHA를 대조한다. `main`을 대상으로 관련 Issue를 연결한 PR을 연다.
3. 코드 PR과 관련 workspace 문서 PR을 서로 연결한다. CI·리뷰 결과와 검증 범위를 PR에 기록한다. 사용자 승인 후 Squash Merge로 반영한다.
4. 관련 STATUS, DECISIONS, KNOWN_ISSUES, TEST_REPORT 및 설치·실행 문서는 workspace에서 갱신한다. CHANGELOG에 tili PR 또는 커밋과 원격 반영 상태를 기록한다. 코드가 `main`에 병합되기 전에는 구현 완료로 기록하지 않는다.
5. 문서 전용 작업은 workspace PR로 관리한다. 단순 질문이나 변경이 없는 작업은 빈 커밋을 만들지 않는다. PR, CI, 병합 여부와 남은 작업을 보고한다.

`main` 직접 푸시와 자동 병합을 금지한다. GitHub 필수 승인 수는 0명으로 유지하며 실제 병합에는 사용자 승인이 필요하다.

강제 푸시, 기록 재작성, 브랜치·저장소 삭제, 기존 사용자 작업 삭제, 저장소 공개 범위 변경, 공개 Release 배포 및 라이선스 확정은 사용자 승인 후 수행한다. 인증 정보, 개인 키, API 토큰 및 개인 서명 설정은 두 저장소의 커밋에서 제외한다.

[contributing]: https://github.com/NuGuUnGa/.github/blob/main/CONTRIBUTING.md
[github-setup]: https://github.com/NuGuUnGa/.github/blob/main/docs/github-setup.md
