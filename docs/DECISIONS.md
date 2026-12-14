# 결정 기록

결정 ID를 유지한다. 결정을 대체할 때 새 ID에 이전 ID와 변경 근거를 연결하고, 이전 항목의 상태를 대체됨으로 갱신하되 당시 내용과 이유를 보존한다. 실제 환경의 변경을 관찰한 경우 관찰 근거와 영향 범위를 별도로 기록한다.

| 결정 ID | 결정 날짜 | 결정 내용 | 결정 이유 | 적용 범위 | 관련 문서 | 현재 유효 여부 |
|---|---|---|---|---|---|---|
| D001 | 2026-12-09 | 당시 비공개였던 기존 `NuGuUnGa/workspace`를 공식 Monorepo로 사용한다. | 소유자가 지정한 저장소에 문서, 코드, 검증 기록을 함께 보관한다. | 저장소 주소·관리 | [README](../README.md), [AGENTS](../AGENTS.md), [C001](#c001-저장소-공개-상태) | [D007](#d007-프로젝트-이름과-저장소-분리)이 운영 방식을 대체했다. 초기 결정과 당시 공개 범위는 이력으로 보존한다. |
| D002 | 2026-12-09 | v0.1은 Mac 한 대와 iOS/iPadOS 앱, 같은 Wi-Fi와 QR 페어링을 지원 범위로 한다. | 실제 연결과 핵심 동작을 작은 단위로 검증한다. | v0.1 기능 범위 | [PROTOTYPE](PROTOTYPE.md) | 유효 |
| D003 | 2026-12-09 | 기본 SwiftUI 컴포넌트와 기능 로직을 분리한다. 정식 이름과 라이선스는 추후 결정한다. | 소유자가 최종 UI를 교체할 수 있게 한다. | 앱 UI와 프로젝트 식별 | [VISION](VISION.md), [PROTOTYPE](PROTOTYPE.md) | UI 분리와 라이선스 결정 보류는 유효. 이름은 [D007](#d007-프로젝트-이름과-저장소-분리)에서 확정했다. |
| D004 | 2026-12-09 | 첫 구현은 외부 의존성 없는 공통 Swift 패키지로 분리한다. | 앱과 UI를 만들기 전에 데이터 규격과 비밀 수명 주기를 테스트한다. | `packages/SharedSwift` | [ARCHITECTURE](ARCHITECTURE.md), [TEST_REPORT](TEST_REPORT.md) | 유효 |
| D005 | 2026-12-09 | QR v1은 IPv4, 리프 인증서 DER의 SHA-256 지문, 120초 동안 유효한 32바이트 비밀을 사용한다. 단조 시계를 적용하고 현재 발급의 잘못된 비밀 제출을 다섯 번째에서 차단한다. | 동일 Wi-Fi의 단일 Mac 연결부터 검증한다. | QR v1 계약과 일회용 로직 | [PROTOCOL](PROTOCOL.md), [SECURITY](SECURITY.md) | 유효. TLS 지문 대조는 D009에 따라 tili main에 반영됐다. |
| D006 | 2026-12-09 | 공통 패키지 배포 타깃을 macOS 14 및 iOS/iPadOS 17로 잠정 지정한다. | SwiftUI 앱과 공통 모듈 개발의 시작점을 정한다. 해당 OS 실행과 앱 지원 범위는 별도 검증한다. | 공통 패키지 배포 타깃 | [DEVELOPMENT](DEVELOPMENT.md), [KNOWN_ISSUES](KNOWN_ISSUES.md) | 유효·잠정 |
| D007 | 2026-12-09 | 프로젝트 이름은 tili(틸리)다. workspace는 기획·개발 관리, tili는 애플리케이션 개발을 맡는다. | 소유자가 프로젝트 이름과 각 저장소의 역할을 확정했다. | 프로젝트 식별, Git 운영과 문서 관리 | [AGENTS](../AGENTS.md), [CHANGELOG](CHANGELOG.md), [이전 근거](#d007-프로젝트-이름과-저장소-분리) | 유효 |
| D008 | 2026-12-09 | 변경은 Issue와 작업 브랜치, PR, CI, 리뷰 및 사용자 승인 후 Squash Merge로 진행한다. | 두 저장소의 작업과 검증 근거를 연결한다. | GitHub 운영 | [AGENTS](../AGENTS.md), [조직 공통 설정](https://github.com/NuGuUnGa/.github/blob/main/docs/github-setup.md) | 확정 |
| D009 | 2026-12-12 | Issue #3에서 Network.framework의 TLS 1.3과 WebSocket, QR v1 DER 지문을 사용하는 로컬 전송을 채택한다. | 기존 최소 OS 및 QR 계약을 유지한다. | 연결, 주소 범위, 인증서 수명 | [PROTOCOL](PROTOCOL.md#issue-3-전송-구현), [SECURITY](SECURITY.md#issue-3-tls-신원-정책) | tili main 병합 완료. [`f151ecd`](https://github.com/NuGuUnGa/tili/commit/f151ecd284bfaef0308b47a5dda49696dfef0bc3) |
| D010 | 2026-12-13 | 검증된 WSS에서 연결당 QR 인증 요청 하나를 받고 결과를 반환한다. | QR 소비를 별도 세션 발급과 분리한다. | Issue #4 메시지·인증 범위 | [PROTOCOL](PROTOCOL.md#issue-4-페어링-메시지) | [코드 PR #17](https://github.com/NuGuUnGa/tili/pull/17) 병합 및 Issue #4 종료 |
| D011 | 2026-12-14 | Agent는 등록 슬롯 하나를 Keychain에 보관하고 모바일이 저장한 토큰을 발급 연결에서 재제출한 뒤 등록을 확정한다. | 양쪽 저장 실패 시 완료 표시를 막고 토큰 원본은 모바일에만 보존한다. | Issue #5 세션·철회·재연결 | [SECURITY](SECURITY.md#issue-5-keychain-세션) | [코드 PR #18](https://github.com/NuGuUnGa/tili/pull/18) 리뷰 중 |

## D007 프로젝트 이름과 저장소 분리

- 이전 대상 파일은 workspace의 원본 구현 커밋과 이전 시작 시점의 `main`에서 동일한 Git blob으로 확인했다. [원본 구현 `1aa8ef9988583ed160a1587b184c5bff7b691b93`](https://github.com/NuGuUnGa/workspace/commit/1aa8ef9988583ed160a1587b184c5bff7b691b93), [이전 기준 `fff28a21f131b4d76020bb36e065cbaf9c88cda1`](https://github.com/NuGuUnGa/workspace/commit/fff28a21f131b4d76020bb36e065cbaf9c88cda1)
- 원격 참조가 비어 있던 [NuGuUnGa/tili](https://github.com/NuGuUnGa/tili)의 `main`에 `packages/SharedSwift/`, `shared/protocol/` 및 `.gitignore`를 독립 이력으로 옮겼다. workspace의 초기 코드는 당시 커밋과 함께 보존한다. 이전 커밋과 검증 결과는 [CHANGELOG](CHANGELOG.md) 및 [TEST_REPORT](TEST_REPORT.md)에 기록한다.
- 상세 기획과 진행·검증 기록은 workspace가 관리한다. tili에는 개발 파일과 최소 README 및 AGENTS.md를 둔다. 라이선스는 미정이며 최종 UI/UX와 브랜드 디자인은 프로젝트 소유자가 제작한다.

## 문서 충돌 기록

### C001 저장소 공개 상태

- 발견일 2026-12-09. README의 현재 비공개 표기가 실제 공개 상태와 달랐다. STATUS의 비공개 언급은 초기화 당시의 기록이었다. 문서 정비 때 인증된 GitHub API에서 `private=false`, `visibility=public`을 확인했다.
- 현재 공개 상태는 README에 반영하고 초기 관측은 D001 및 [TEST_REPORT](TEST_REPORT.md)에 보존했다. 이 작업에서는 저장소 설정을 변경하지 않았다. 공개 전환 시점과 주체는 확인하지 않았다.

### C002 최초 지시와 이어서 작업하는 규칙

- 발견일 2026-12-09. CODEX_PROMPT의 마지막 문구가 첫 기능부터 구현하라고 지시해, 후속 작업에서도 이미 구현한 공통 패키지 작업을 반복할 수 있었다.
- 최초 요구사항과 순서를 보존하고 현재 작업은 AGENTS, STATUS, 실제 코드에 따라 이어가도록 정리했다. 범위 결정은 D002와 PROTOTYPE을 따른다.

### C003 QR 지문의 기준과 검증 범위

- 발견일 2026-12-09. ARCHITECTURE와 SECURITY의 공개키 또는 인증서 지문 표현이 QR v1의 리프 인증서 DER 지문 계약보다 넓었다. TEST_REPORT의 T01·T03 묶음도 제품 연결 검증과 공통 패키지 검증 범위를 표에서 한눈에 구별하기 어려웠다.
- D005의 QR v1 표현에 맞추고 기존 6개 테스트의 실행·결과는 보존했다. 실제 인증서 검증, 카메라, Wi-Fi와 세션 검증은 별도 항목으로 유지한다.

### C004 단일 저장소 지침과 현재 저장소 역할

- 발견일 2026-12-09. D001, 기존 README·AGENTS·VISION과 최초 지시에는 문서와 코드를 한 저장소에서 관리한다고 적혀 있었다. D003과 기존 README·AGENTS·VISION에는 정식 이름이 미정이라고 적혀 있었다. 최신 사용자 요구사항에서 tili 이름과 두 저장소의 역할을 확정했다.
- D007로 현재 규칙을 정하고 실행 경로와 코드 참조를 tili로 갱신했다. 최초 지시와 초기 결정은 당시 기록으로 보존한다.

### C005 직접 푸시 절차와 PR 기반 운영

- 발견일 2026-12-09. 기존 AGENTS의 작업 완료 절차는 공식 원격 푸시를 명시했고, 이전 작업에서는 기본 브랜치에 직접 반영했다. 최신 사용자 요구사항과 조직 기여 가이드는 작업 브랜치에서 CI·리뷰를 거친 PR 병합을 요구한다.
- D008에 따라 현재 절차를 변경했다. GitHub 필수 승인 수는 0명으로 유지하고 실제 병합은 사용자 승인 후 한다. 두 저장소에 공통 Issue·PR 템플릿 파일을 추가하지 않는다.
