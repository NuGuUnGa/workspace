# Development

## 시작 전

- 현재 Mac CPU 아키텍처, macOS, Xcode/Swift 버전, iOS SDK 및 Simulator, 실제 iPhone/iPad OS를 확인한다. Intel Mac을 포함한 실제 개발 환경 호환성을 확인하고 최소 지원 버전을 기록한다.
- [NuGuUnGa/workspace](https://github.com/NuGuUnGa/workspace)와 [NuGuUnGa/tili](https://github.com/NuGuUnGa/tili)는 별도 디렉터리에 체크아웃한다. 두 저장소의 동기화와 문서 우선순위는 workspace의 [AGENTS](../AGENTS.md)를 따른다.
- 초기 빌드는 Xcode 기반. 실제 scheme 및 빌드/실행 방법을 README에 갱신한다. 기본 한국어/영어 로컬라이제이션 구조를 마련한다.
- QR 표시·스캔 구현 후 Mac 앱에서 QR을 열고 iOS 앱에서 스캔하는 설치·실행 절차를 README에 추가한다. 로컬 네트워크와 카메라 권한 절차도 함께 기록한다.
- iOS 실기기 설치는 Xcode 서명 및 프로비저닝 필요. 무료 Personal Team의 프로비저닝은 7일 후 만료된다. GitHub에 소스를 공개해도 제약은 사라지지 않는다.

## Git 및 CI

- 저장소별 로컬 Git에 `pull.ff=only`와 `fetch.prune=true`를 설정한다. 브랜치·커밋·PR 절차는 [AGENTS](../AGENTS.md)와 조직 설정 가이드를 따른다.
- workspace CI는 Markdown 스타일, 상대 경로와 Markdown 제목 앵커 및 외부 HTTP 대상의 응답을 확인한다. 일시적인 네트워크 오류, 서버 오류, 접근 제한 및 rate limit은 경고로 기록한다.
- tili CI는 macOS 러너에서 `packages/SharedSwift`를 빌드하고 테스트하며 두 앱 타깃을 빌드한다. 앱 실행은 아래 검증 절차를 따른다.

## 공통 패키지 실행

Xcode를 선택한 Mac에서 tili 체크아웃의 루트를 기준으로 실행한다.

```sh
xcode-select -p
xcrun swift build --package-path packages/SharedSwift
xcrun swift test --package-path packages/SharedSwift
cd packages/SharedSwift
xcodebuild -list
xcodebuild -scheme SharedSwift -showdestinations
```

iPhone·iPad 시뮬레이터, iOS 기기 타깃 및 Intel 교차 빌드 재현 명령은 [TEST_REPORT](TEST_REPORT.md#재현-명령)를 참고한다.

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

## Issue #2 앱 타깃 빌드 및 실행

아래 명령은 [tili PR #15](https://github.com/NuGuUnGa/tili/pull/15)에서 검증했고 두 앱 타깃은 tili `main`에 병합됐다. 체크아웃의 루트에서 Xcode로 `Tili.xcodeproj`를 열고, `TiliAgent`는 **My Mac**, `Tili`는 iPhone 또는 iPad 시뮬레이터를 선택해 실행한다. Mac Agent는 메뉴바의 데스크톱 아이콘에서 접근한다.

```sh
xcodebuild -project Tili.xcodeproj -list
xcodebuild -project Tili.xcodeproj -scheme TiliAgent \
  -destination 'generic/platform=macOS' -derivedDataPath DerivedData/macos \
  CODE_SIGNING_ALLOWED=NO build
xcodebuild -project Tili.xcodeproj -scheme Tili \
  -destination 'generic/platform=iOS Simulator' -derivedDataPath DerivedData/ios \
  CODE_SIGNING_ALLOWED=NO build
open DerivedData/macos/Build/Products/Debug/TiliAgent.app
```

CLI로 모바일 앱을 실행할 때는 아래 `<simulator-id>`를 `xcrun simctl list devices booted`에 표시된 대상으로 바꾼다. 시뮬레이터가 두 대 이상이면 실행할 기기를 각각 지정한다.

```sh
xcrun simctl install '<simulator-id>' DerivedData/ios/Build/Products/Debug-iphonesimulator/Tili.app
xcrun simctl launch '<simulator-id>' com.nuguunga.tili
```

타깃 배포 설정은 공통 패키지의 macOS 14와 iOS/iPadOS 17을 따른다. 해당 최소 OS에서의 실행은 검증 전이다.

## Issue #3 로컬 WSS 확인

TLS 신원 생성 API를 제공하는 Xcode 26.3 이상을 사용한다. tili CI는 동일한 macOS 15 러너에서 Xcode 26.3을 선택한다. tili `main`의 Debug 빌드에서 Agent 메뉴로 로컬 WSS 서버를 시작하고 **전송 검증 인수 복사**를 선택한다. 복사된 인수는 주소·포트·리프 지문이다. iPhone 또는 iPad 시뮬레이터에 Tili를 설치한 뒤 실행한다.

```sh
xcrun simctl launch '<simulator-id>' com.nuguunga.tili \
  --wss-check '<host>' '<port>' '<leaf-sha256>'
xcrun swift test --package-path packages/SharedSwift
```

올바른 지문은 **페어링 준비 완료**, 다른 지문은 **Mac의 신원을 확인할 수 없음**으로 표시한다. 서버를 재시작한 경우 새 인수를 복사한다. 실제 기기는 동일 Wi-Fi 접속 및 앱의 로컬 네트워크 권한이 필요하다. [검증 결과](TEST_REPORT.md#2026-12-12-issue-3-wss-검증)

## Issue #4 QR 페어링 검증

[코드 PR #17](https://github.com/NuGuUnGa/tili/pull/17)의 앱에서 Agent 메뉴의 **로컬 WSS 서버 시작**, **QR 페어링 시작**을 차례로 선택한다. 같은 Wi-Fi의 iPhone/iPad에서 **페어링 QR 스캔**을 선택하고 카메라·로컬 네트워크 접근을 허용한 뒤 화면의 QR을 스캔한다. **페어링 인증 완료**는 일회용 QR 소비가 성공했음을 표시한다.

통합 테스트는 tili 루트에서 `xcrun swift test --package-path packages/SharedSwift`로 실행한다. 실제 권한 거부를 검증하려면 실기기에서 카메라와 로컬 네트워크 권한을 각각 거부한 후 오류 문구와 설정 경로를 확인한다. [검증 결과](TEST_REPORT.md#2026-12-13-issue-4-qr-페어링-검증)

## Issue #5 세션 검증

세션 저장을 확인할 때는 Data Protection Keychain을 사용하는 앱에 유효한 로컬 개발 서명과 프로비저닝을 적용한다. 서명 정보는 로컬 Xcode에서 지정한다. 기본 SwiftPM 테스트 러너와 서명 없는 앱 빌드에서의 실행 결과는 [Issue #5 검증 결과](TEST_REPORT.md#2026-12-14-issue-5-keychain-세션-검증)를 참고한다. [Apple Keychain 기술 노트](https://developer.apple.com/documentation/technotes/tn3137-on-mac-keychains)

1. 기존 QR 절차를 수행해 모바일이 연결 상태까지 표시하는지 확인한다.
2. Agent와 리스너를 유지한 채 모바일을 종료 후 실행하고, Wi-Fi를 끊었다 복구해 같은 지문으로 재인증 및 snapshot 반영을 확인한다.
3. 모바일에서 연결 해제 후 같은 등록으로 연결을 시도한다. 다시 페어링해 Agent 메뉴의 철회를 시험한다. 오프라인 해제 시 로컬 삭제와 서버 확인 여부를 따로 확인한다.
4. Agent를 다시 시작해 지문 변경에 따른 거부를 확인한다. 새 QR로 등록을 복구한다.

## 개발 결과 기록

실제 앱 scheme 및 실행 명령은 tili README에, 환경별 검증 결과는 workspace의 [TEST_REPORT](TEST_REPORT.md)에 기록한다. 다음 작업과 제약은 [STATUS](STATUS.md)와 [KNOWN_ISSUES](KNOWN_ISSUES.md)를 참고한다. 개발 완료 및 문서 갱신 절차는 [AGENTS](../AGENTS.md)를 따른다. 빌드 산출물과 개인 서명 설정은 커밋에서 제외한다.

## 참고 자료

- [Apple Developer 계정 및 Personal Team](https://developer.apple.com/help/account/basics/about-your-developer-account/)
- [Apple 로컬 네트워크 개인정보 보호](https://developer.apple.com/documentation/Technotes/tn3179-understanding-local-network-privacy)
