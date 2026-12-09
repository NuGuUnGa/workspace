# Desktop Companion (working title)

남는 휴대폰과 태블릿을 컴퓨터의 무선 제어 패널, 실시간 개발 모니터, 감성 디스플레이로 활용하는 프로젝트. 정식 이름과 라이선스는 미정이다.

## 현재 목표: v0.1
MacBook 한 대와 iPhone/iPad를 같은 Wi-Fi에서 QR로 연결하고 실제 시스템 정보, 음량 제어, Codex, GitHub, 미디어 및 기본 위젯을 검증한다. 최종 UI는 프로젝트 소유자가 직접 디자인한다. 공식 Monorepo는 [NuGuUnGa/workspace](https://github.com/NuGuUnGa/workspace)이며, 2026-12-09 GitHub API에서 공개(`public`) 상태를 확인했다. 저장소 공개 상태와 제품 배포 계획은 각각 [DECISIONS](docs/DECISIONS.md)와 [ROADMAP](docs/ROADMAP.md)에 기록한다.

현재 공통 Swift 패키지가 QR 데이터 검증과 일회용 페어링 비밀의 수명 주기를 처리한다. macOS Agent, iOS/iPadOS 앱 및 실제 Wi-Fi 페어링은 구현 전이다. 상세 진행 상황은 [STATUS](docs/STATUS.md)를 참고한다.

## 현재 코드 빌드 및 테스트

Xcode를 선택한 Mac에서 저장소 루트 기준으로 실행한다.

```sh
xcode-select -p
xcrun swift test --package-path packages/SharedSwift
cd packages/SharedSwift
xcodebuild -list
xcodebuild -scheme SharedSwift -showdestinations
xcodebuild -scheme SharedSwift \
  -destination 'platform=iOS Simulator,name=iPhone 18 Pro,OS=27.0' \
  -parallel-testing-enabled NO CODE_SIGNING_ALLOWED=NO test
```

설치된 시뮬레이터가 다르면 `-showdestinations`에 표시된 이름과 OS를 사용한다. 앱 설치·실행과 카메라 페어링 절차는 앱 타깃이 추가되면 문서화한다. 개발 환경과 재현 명령은 [DEVELOPMENT](docs/DEVELOPMENT.md), 검증 범위는 [TEST_REPORT](docs/TEST_REPORT.md)를 참고한다.

## 프로젝트 문서

| 문서 | 내용 |
|---|---|
| [VISION](docs/VISION.md) | 장기 비전과 전체 기능 |
| [PROTOTYPE](docs/PROTOTYPE.md) | v0.1 기능 및 완료 기준 |
| [ARCHITECTURE](docs/ARCHITECTURE.md) | 기술 구조 및 연결 방식 |
| [SECURITY](docs/SECURITY.md) | 인증·권한·데이터 보호 |
| [PROTOCOL](docs/PROTOCOL.md) | 통신 규격과 구현 상태 |
| [STATUS](docs/STATUS.md) | 현재 진행 상황 |
| [DECISIONS](docs/DECISIONS.md) | 확정 사항과 결정 근거 |
| [CHANGELOG](docs/CHANGELOG.md) | 변경 이력 |
| [KNOWN_ISSUES](docs/KNOWN_ISSUES.md) | 알려진 문제와 검증 제약 |
| [TEST_REPORT](docs/TEST_REPORT.md) | 실제 테스트 결과 |
| [TEST_PLAN](docs/TEST_PLAN.md) | 필수 테스트와 실기기 검증 |
| [ROADMAP](docs/ROADMAP.md) | 단계별 계획 |
| [DEVELOPMENT](docs/DEVELOPMENT.md) | 개발 환경 및 문서 관리 |
| [AGENTS](AGENTS.md) | Codex 작업 규칙 |
| [CODEX_PROMPT](CODEX_PROMPT.md) | 최초 구현 요구사항과 당시 계획 |

배포는 GitHub 중심으로 진행한다. App Store 배포는 계획하지 않는다. iOS 직접 설치에는 Apple 코드 서명 및 프로비저닝 제약이 있다. 라이선스는 결정 전까지 지정하지 않는다.
