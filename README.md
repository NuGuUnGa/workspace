# tili (틸리)

스마트폰과 태블릿을 나만의 무선 데스크톱 컨트롤러로 바꾸는 커스터마이징 플랫폼.

## 저장소

| 저장소 | 역할 |
|---|---|
| [NuGuUnGa/workspace](https://github.com/NuGuUnGa/workspace) | 공식 기획, 개발 지침, 결정, 진행 및 검증 기록. 초기 코드와 Git 이력은 개발 기록으로 보존한다. |
| [NuGuUnGa/tili](https://github.com/NuGuUnGa/tili) | 공식 개발 저장소. 새 앱·Agent, 공통 패키지, 프로토콜 구현, 테스트, 빌드·배포 설정을 관리한다. |

## 현재 목표 (v0.1)

MacBook 한 대와 iPhone/iPad를 같은 Wi-Fi에서 QR로 연결하고 실제 시스템 정보, 음량 제어, Codex, GitHub, 미디어 및 기본 위젯을 검증한다. 최종 UI/UX와 브랜드 디자인은 프로젝트 소유자가 제작한다.

공통 Swift 패키지는 QR 데이터 검증과 일회용 페어링 비밀의 수명 주기를 처리한다. macOS 메뉴바 Agent와 iOS/iPadOS 앱의 기본 타깃을 구성했다. 실제 Wi-Fi 페어링은 구현 전이다. [STATUS](docs/STATUS.md)

공통 패키지의 빌드·테스트는 tili 체크아웃에서 실행한다. [tili README](https://github.com/NuGuUnGa/tili/blob/main/README.md), [DEVELOPMENT](docs/DEVELOPMENT.md), [TEST_REPORT](docs/TEST_REPORT.md)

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
