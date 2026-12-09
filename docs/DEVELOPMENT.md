# Development

## 시작 전
- 현재 Mac CPU 아키텍처, macOS, Xcode/Swift 버전, iOS SDK 및 Simulator, 실제 iPhone/iPad OS를 확인한다. Intel Mac을 포함한 실제 개발 환경 호환성을 확인하고 최소 지원 버전을 기록한다.
- 실제 저장소 및 `AGENTS.md`를 먼저 읽고 기존 정상 코드를 보존한다.
- 초기 빌드는 Xcode 기반. 실제 scheme 및 빌드/실행 방법을 README에 갱신한다. 기본 한국어/영어 로컬라이제이션 구조를 마련한다.
- macOS 앱을 먼저 실행하여 QR을 열고, iOS 앱에서 스캔하여 연결한다. iOS 로컬 네트워크 및 카메라 권한 안내를 추가한다.
- iOS 실기기 설치는 Xcode 서명 및 프로비저닝 필요. 무료 Personal Team의 프로비저닝은 7일 후 만료된다. GitHub에 소스를 공개해도 제약은 사라지지 않는다.

## 확인한 개발 환경

| 항목 | 2026-12-09 확인 결과 |
|---|---|
| Mac | Apple Silicon `arm64`, macOS 27.2.1 (26B131) |
| Xcode | 27.0 (27A266a), `/Applications/Xcode.app/Contents/Developer` |
| Swift | Apple Swift 6.4. 패키지 매니페스트는 Swift tools 6.0을 선언한다. |
| SDK | macOS 27.0, iOS 27.0 및 iOS Simulator 27.0 |
| 시뮬레이터 | iOS 26.5 및 27.0 런타임, iPhone·iPad 시뮬레이터 확인 |
| 실기기 | 등록된 iPhone·iPad는 연결 불가로 표시되어 현재 OS 및 앱 프로비저닝을 확인하지 못했다. Apple Development 서명 신원 1개를 확인했다. |
| 최소 배포 타깃 | 공통 패키지는 잠정적으로 macOS 14와 iOS/iPadOS 17을 선언한다. 해당 최소 버전에서의 실행 및 앱 타깃 지원 범위는 추후 검증한다. |
| Intel Mac | 현재 Mac에서 `x86_64` 패키지 교차 빌드 통과. Intel Mac의 Xcode 설치 및 네이티브 실행은 검증 전이다. |

확인 명령은 `uname -m`, `sw_vers`, `xcodebuild -version`, `xcrun swift --version`, `xcodebuild -showsdks`, `xcrun simctl list runtimes`, `xcrun devicectl list devices`, `security find-identity -v -p codesigning`이다. 서명 식별자와 기기 식별자는 저장소에 기록하지 않는다.

## 문서 관리
- README는 현재 실제 구현 상태와 실행 방법을 나타낸다.
- VISION은 장기 요구사항, PROTOTYPE은 현재 범위, ROADMAP은 후속 단계. 장기 기능을 초기 구현으로 혼동하지 않는다.
- ARCHITECTURE/SECURITY는 실제 결정에 맞게 갱신하며 PROTOCOL.md를 구체화한다.
- TEST_PLAN은 목표 테스트, TEST_REPORT는 실제 결과로 분리한다.
- CHANGELOG.md에는 완료된 기능만 기록하고 알려진 제약을 포함한다.
- 정식 이름과 라이선스는 아직 지정하지 않는다. 비밀, 빌드 산출물, 개인 서명 설정은 커밋하지 않는다.
- 하나의 GitHub 저장소에 코드와 위 문서를 함께 관리한다. 기존 저장소가 없으면 이름과 공개 여부를 확인하고 생성/푸시한다. 자동 공개 배포 금지.

## 참고 자료
- https://developer.apple.com/help/account/basics/about-your-developer-account/
- https://developer.apple.com/documentation/Technotes/tn3179-understanding-local-network-privacy
