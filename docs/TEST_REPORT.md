# 테스트 결과

결과 상태와 기록 기준은 [TEST_PLAN](TEST_PLAN.md#결과-상태)을 따른다.

## 2026-12-09 초기 저장소 확인

| 항목 | 유형 | 실제 환경 | 실행 명령 또는 절차 | 검증 범위 | 결과 |
|---|---|---|---|---|---|
| 공식 저장소 접근 | 저장소 확인 | 인증된 GitHub API, Git HTTPS | API로 저장소·브랜치 조회, `git ls-remote --symref` | 당시 비공개 상태와 읽기·푸시 권한 확인. Git 원격 참조 및 API 브랜치 목록은 비어 있었다. | PASS |
| T01–T17 | 제품 검증 | 초기 문서 커밋 | 실행 없음 | 초기 커밋에는 제품 코드와 테스트가 없었다. | NOT RUN |

## 2026-12-09 첫 구현 검증

세 환경에서 동일한 Swift Testing 6개를 실행했다. 세 실행의 PASS 범위는 QR fixture 왕복과 잘못된 입력 거부(T01의 QR 범위), 동시 요청의 단일 성공, 마감 시각 만료, 실패 제한, 재발급·취소(T03의 로컬 단위 범위)다.

| ID / 항목 | 유형 | 실제 환경 | 실행 명령 또는 절차 | 검증 범위와 증거 | 결과 |
|---|---|---|---|---|---|
| T01·T03 일부 | 패키지 단위 | Apple Silicon, macOS 27.2.1 | 아래 `xcrun swift test` | 공통 QR 테스트 6/6. | PASS |
| T01·T03 일부 | iPhone 시뮬레이터 단위 | iPhone 18 Pro, iOS 27.0 | 아래 다중 destination `xcodebuild … test` | 동일한 공통 QR 테스트 6/6. | PASS |
| T01·T03 일부 | iPad 시뮬레이터 단위 | iPad Pro 13-inch (M5), iOS 26.5 | 아래 다중 destination `xcodebuild … test` | 동일한 공통 QR 테스트 6/6. | PASS |
| iOS 기기 타깃 | 패키지 빌드 | iOS 27.0 SDK, `arm64` | 아래 `generic/platform=iOS` 빌드, `file`로 산출물 확인 | 패키지가 빌드됐고 Mach-O 아키텍처를 확인했다. 코드 서명은 비활성 상태였다. | PASS |
| Intel 대상 | 패키지 교차 빌드 | Apple Silicon, macOS 27.0 SDK, `x86_64` 대상 | 아래 `generic/platform=macOS` 빌드, `file`로 산출물 확인 | 패키지가 빌드됐고 Mach-O 아키텍처를 확인했다. | PASS |
| T17 저장소 검사 | 정적 확인 | 초기 두 커밋의 추적 파일 | 변경사항과 fixture 검토, `git grep --cached -nE`로 개인 키·GitHub 토큰 패턴 검사 | 추적 파일과 고정 테스트 fixture 검토를 완료했다. | PASS |
| T17 제품 로그 | 통합 | 앱 및 제품 로그 환경 미구성 | 실행 없음 | 제품 응답과 로그의 자격 증명 노출 여부. | NOT RUN |
| T02, T03 네트워크 사례, T04–T16 | 앱·통합 검증 | 앱 및 통합 환경 미구성 | 실행 없음 | 실제 QR 표시·스캔, Wi-Fi 전송, TLS, Keychain, UI, 시스템 제어 및 외부 연동은 구현 전이다. | NOT RUN |
| 실제 iPhone·iPad | 실기기 실행 | 등록된 iPhone·iPad | `xcrun devicectl list devices` | 두 기기 모두 연결 불가. 설치·코드 서명 및 카메라·로컬 Wi-Fi를 검증하지 못했다. | BLOCKED |
| Intel Mac 및 최소 OS | 런타임 검증 | 대상 환경은 Intel Mac, macOS 14, iOS/iPadOS 17 | 실행 없음 | 해당 하드웨어와 OS에서의 실행. | NOT RUN |

### 재현 명령

첫 구현 검증은 workspace에서 실행했다. 현재 같은 명령은 tili 체크아웃의 루트에서 실행한다. 시뮬레이터 이름이나 버전은 `-showdestinations` 결과에 맞춰 선택한다. 기기 타깃과 Intel 타깃은 공통 패키지를 빌드한다.

```sh
xcrun swift test --package-path packages/SharedSwift
cd packages/SharedSwift
xcodebuild -list
xcodebuild -scheme SharedSwift -showdestinations
xcodebuild -scheme SharedSwift \
  -destination 'platform=iOS Simulator,name=iPhone 18 Pro,OS=27.0' \
  -destination 'platform=iOS Simulator,name=iPad Pro 13-inch (M5),OS=26.5' \
  -parallel-testing-enabled NO CODE_SIGNING_ALLOWED=NO -quiet test
xcodebuild -scheme SharedSwift -destination 'generic/platform=iOS' \
  CODE_SIGNING_ALLOWED=NO build
xcodebuild -scheme SharedSwift -destination 'generic/platform=macOS' \
  ARCHS=x86_64 ONLY_ACTIVE_ARCH=NO CODE_SIGNING_ALLOWED=NO build
```

## 2026-12-09 문서 정비 검증

| 항목 | 유형 | 실제 환경 | 실행 명령 또는 절차 | 검증 범위 | 결과 |
|---|---|---|---|---|---|
| 문서 및 링크 | 정적 확인 | 공식 저장소의 로컬 `main` | `git ls-files '*.md'`로 문서 목록 확인, `git diff --check`, 경로·제목 앵커 검사 및 외부 URL HTTP 응답 확인 | Markdown 16개, 내부 링크·앵커 88건, 외부 URL 10개, 문서 전용 변경 범위와 기존 테스트 결과의 환경별 구분을 확인했다. | PASS |
| 제품 빌드·재시험 | 변경 적용 범위 | 문서 전용 작업 | 실행 없음 | 기존 제품 코드를 변경하지 않아 이번 문서 변경의 검증에 적용되지 않는다. 위 제품 검증 기록은 이전 실행 결과다. | NOT APPLICABLE |

## 2026-12-09 tili 이전 검증

tili의 초기 개발 커밋 [`bd6aa9b38ea7469e66094a20ca12665ccd462d84`](https://github.com/NuGuUnGa/tili/commit/bd6aa9b38ea7469e66094a20ca12665ccd462d84)을 검증했다. Apple Silicon, macOS 27.2.1, Xcode 27.0 및 Swift 6.4에서 실행했다.

| 항목 | 실제 환경 및 절차 | 결과 |
|---|---|---|
| 소스·테스트 이전 | 양쪽 Git 트리에서 패키지·스키마·ignore 파일 7개의 경로, 모드 및 blob ID 대조. 스테이징한 파일의 키·토큰 패턴과 테스트 fixture 검토. | PASS. 7개 파일 일치. 커밋 대상에서 실제 자격 증명은 발견되지 않았다. |
| 빌드 및 T01·T03 일부 | Apple Silicon Mac, tili README의 `xcrun swift build`와 `xcrun swift test` | PASS. 패키지 빌드 및 테스트 6/6. |
| iPhone 시뮬레이터 T01·T03 일부 | iPhone 17 Pro, iOS 26.5, 단일 destination `xcodebuild test` | PASS. 동일한 패키지 테스트 6/6. |
| iPhone 18 Pro 재검증 | iOS 27.0, 다중 destination 실행 후 단일 destination 재시도 | BLOCKED. 두 시도에서 테스트 러너가 실행을 시작하지 않아 중단했다. |
| iPad 시뮬레이터 T01·T03 일부 | iPad Pro 13-inch (M5), iOS 26.5, `xcodebuild test` | PASS. 동일한 패키지 테스트 6/6. |
| iOS 기기 타깃 | iOS 27.0 SDK, `generic/platform=iOS`, 서명 비활성 | PASS. `file`에서 `arm64` Mach-O 오브젝트 확인. |
| Intel 대상 교차 빌드 | macOS 27.0 SDK, `generic/platform=macOS`, `ARCHS=x86_64` | PASS. `file`에서 `x86_64` Mach-O 오브젝트 확인. |
| 문서 및 링크 | 두 체크아웃의 상대 경로·제목 앵커, 저장소 간 대상 파일·커밋 확인 및 `git diff --check` | PASS. workspace 변경은 Markdown으로 한정했다. |
| 앱·통합·실기기 | 앱 타깃 및 네트워크 연동은 후속 범위 | NOT RUN. 카메라·Wi-Fi·TLS·Keychain, 실기기·최소 OS·Intel Mac 네이티브 실행은 이번 검증에 포함되지 않았다. |

첫 다중 대상 실행에서 iPad의 6개 통과는 XCTest 로그에서 기기별로 확인했다. iPhone 17 Pro에서 재현하려면 tili의 `packages/SharedSwift`에서 아래 명령을 실행한다.

```sh
xcodebuild -scheme SharedSwift \
  -destination 'platform=iOS Simulator,name=iPhone 17 Pro,OS=26.5' \
  -parallel-testing-enabled NO CODE_SIGNING_ALLOWED=NO -quiet test
```

## 2026-12-12 Issue 2 앱 타깃 검증

검증 환경은 Apple Silicon `arm64`, macOS 27.2.1, Xcode 27.0, Swift 6.4 및 macOS·iOS Simulator 27.0 SDK다. 로컬 검증은 PR 브랜치에서 수행했고 해당 소스 트리가 tili `main`에 병합됐다. 재현 명령은 [DEVELOPMENT](DEVELOPMENT.md#issue-2-앱-타깃-빌드-및-실행)에 있다. [tili PR #15](https://github.com/NuGuUnGa/tili/pull/15)

| 항목 | 실제 검증 | 결과 |
|---|---|---|
| Scheme 및 빌드 | Xcode가 로컬 SharedSwift와 두 scheme을 인식했다. `TiliAgent`는 macOS, `Tili`는 iOS Simulator 대상으로 서명 없이 빌드했다. | PASS |
| Mac Agent 실행 | `open`으로 앱을 실행했다. 앱 번들의 `LSUIElement=true`, AppKit의 실행 완료 상태와 `accessory` 활성화 정책을 확인했다. | PASS |
| iPhone 실행 | iPhone 17 Pro, iOS 26.5에서 `simctl install/launch`로 실행하고 영어 시작 화면에서 QR 규격 v1을 확인했다. | PASS |
| iPad 실행 | iPad Pro 13-inch (M5), iOS 26.5에서 동일한 앱을 실행하고 한국어 시작 화면에서 QR 규격 v1을 확인했다. | PASS |
| SharedSwift 회귀 | `xcrun swift test --package-path packages/SharedSwift`를 실행했다. | PASS, 6/6 |
| tili main CI | 병합 커밋 `5c5ab89`의 SharedSwift 빌드·테스트와 두 앱 타깃 빌드. [GitHub Actions](https://github.com/NuGuUnGa/tili/actions/runs/48940910217) | PASS |
| 검증 제외 | Mac 메뉴 항목 조작, Intel Mac과 최소 OS에서의 앱 실행, iOS 실기기 서명·설치, 네트워크·QR 스캔·세션 통합. | NOT RUN |

## 2026-12-12 Issue 3 WSS 검증

Apple Silicon `arm64`, macOS 27.2.1, Xcode 27.0, Swift 6.4에서 [코드 PR #16](https://github.com/NuGuUnGa/tili/pull/16)의 작업 브랜치를 검증했다. PR 최종 커밋과 병합 커밋 [`f151ecd`](https://github.com/NuGuUnGa/tili/commit/f151ecd284bfaef0308b47a5dda49696dfef0bc3)의 파일 트리가 일치한다. 재현 절차는 [DEVELOPMENT](DEVELOPMENT.md#issue-3-로컬-wss-확인)에 있다.

| 검증 유형 | 실행 범위 | 결과 |
|---|---|---|
| 단위·회귀 | `xcrun swift test --package-path packages/SharedSwift`에서 기존 QR v1과 일회용 인증 6개 및 새 전송 대상 검증 1개를 실행했다. | PASS, 7/7 |
| 로컬 통합·T04 전송 범위 | 동일 Mac의 실제 TCP/TLS 리스너로 신규 테스트 6개를 실행했다. 정상 연결, 양쪽 연결 종료, 지문 불일치·교체, 만료·IP SAN 불일치, 평문 대상 및 리스너 중단을 검증했다. | PASS, 6/6 |
| T04 실패 시 입력 보호 | 인증서 거부 사례에서 서버의 WebSocket 업그레이드 호출은 0건이었다. 평문 대상에서 첫 수신 레코드가 TLS이고 QR 비밀의 원문 바이트와 Base64가 없음을 확인했다. | PASS. 토큰과 액션의 세션 단계는 후속 검증이다. |
| macOS Agent | `TiliAgent`를 서명 없이 빌드하고 실행했다. AppKit 실행 완료와 accessory 활성화 정책을 확인했다. | PASS. 메뉴 항목 조작은 확인하지 않았다. |
| iOS/iPadOS 시뮬레이터 | iOS 26.5 iPhone 17 Pro와 iPad Pro 13-inch (M5)에 Debug 앱을 설치했다. Mac의 Wi-Fi IPv4에 바인딩한 같은 서버 구현과 실제 TCP/TLS를 교환했다. 올바른 지문에서 페어링 준비 상태, 다른 지문에서 신원 검증 오류 화면을 확인했다. | PASS. 두 시뮬레이터는 동일 Mac에서 실행했다. |
| iOS Release 빌드 | `Tili` 시뮬레이터 Release 산출물의 실행 파일에서 Debug 검증 인수가 제외됨을 확인했다. | PASS |
| 실제 무선망·실기기 | 등록된 물리 iPhone과 iPad는 연결 불가였다. 두 기기 간 동일 Wi-Fi 전송, 사용자 로컬 네트워크 권한, 최소 OS는 확인하지 못했다. | BLOCKED |
| tili main CI | 병합 커밋 [`f151ecd`](https://github.com/NuGuUnGa/tili/commit/f151ecd284bfaef0308b47a5dda49696dfef0bc3)의 SharedSwift 빌드·테스트와 macOS 및 iOS/iPadOS 앱 빌드. [병합 후 GitHub Actions](https://github.com/NuGuUnGa/tili/actions/runs/48947024594) | PASS |
| 범위 제외 | 실제 QR 표시·카메라 스캔, 장기 세션 인증·철회·재연결은 Issue #4 이후에 검증한다. | NOT RUN |

## 2026-12-13 Issue 4 QR 페어링 검증

[코드 PR #17](https://github.com/NuGuUnGa/tili/pull/17)의 작업 브랜치를 Apple Silicon Mac의 Xcode 27.0에서 검증했다. tili `main`에 병합됐고 Issue #4는 종료됐다. [`35eb134`](https://github.com/NuGuUnGa/tili/commit/35eb1345a64e303086045b98293b649044436404) · [병합 후 GitHub Actions](https://github.com/NuGuUnGa/tili/actions/runs/49099904216)

| 항목 | 범위 | 결과 |
|---|---|---|
| SharedSwift | 기존 13개 및 신규 6개. QR 이미지 생성·Vision 디코딩 후 실제 로컬 TCP/TLS에서 인증 및 재사용 차단, 취소·재발급·서버 종료, 만료, 실패·요청 제한, 동시 요청 및 메시지 검증. | PASS 19/19 |
| T04 회귀 | 불일치·교체·만료·잘못된 IP 인증서에서 실제 페어링 요청 경로를 시작해도 WSS 업그레이드가 발생하지 않았다. 평문 대상의 첫 레코드는 TLS이며 비밀이 포함되지 않았다. | PASS |
| 앱 실행 | macOS Agent를 빌드하고 accessory 실행을 확인했다. iOS 26.5의 iPhone 17 Pro 및 iPad Pro 13-inch (M5)에 앱을 설치·실행했다. | PASS |
| T02 실기기·T07 | 등록된 물리 iPhone 및 iPad 연결 불가. 물리 카메라 스캔, 두 기기 간 Wi-Fi 전송 및 카메라·로컬 네트워크 권한 거부는 실행하지 못했다. | BLOCKED |
| 후속 범위 | 장기 세션·Keychain·철회·자동 재연결, 영구 서버 신원 및 최소 OS 실행은 검증하지 않았다. | NOT RUN |

## 2026-12-14 Issue 5 Keychain 세션 검증

[코드 PR #18](https://github.com/NuGuUnGa/tili/pull/18) 작업 브랜치를 Apple Silicon 및 Xcode 27.0에서 검증했다. 이전 Issue #4 문서 PR은 workspace `main`에 병합됐고 [병합 후 문서 CI](https://github.com/NuGuUnGa/workspace/actions/runs/49099946130)가 통과했다.

| 항목 | 유형과 실행 결과 | 상태 |
|---|---|---|
| 기존 회귀 | `xcrun swift test --package-path packages/SharedSwift`로 기존 19개와 신규 11개를 실행했다. | PASS, 30/30 |
| T04 세션 | 단위 및 실제 로컬 TCP/TLS/WSS. 정상·오류·누락·철회 토큰, 기기 ID, 중복 인증, 인증 전 snapshot·액션 거부, 저장 오류·손상 및 저장 지문 검증. 세션 오류 주입에는 테스트 저장소를 사용했다. | PASS |
| T05 철회 | 로컬 TCP/TLS/WSS에서 모바일 및 Agent 철회, 활성 연결 종료, 이전 토큰 거부, 오프라인 로컬 삭제와 미확인 상태를 확인했다. 동시 QR 요청은 기존 회귀로 검증했다. | PASS |
| T06 로컬 재연결 | 저장 데이터를 공유하는 새 클라이언트·서버 인스턴스, 동일 endpoint 복구와 최신 snapshot, 포트 변경·새 지문 거부를 확인했다. | PASS |
| T17 Git 및 전송 실패 | 변경 파일과 고정 fixture를 검토하고 Git의 개인 키·GitHub 토큰 패턴을 확인했다. 평문 대상에서는 TLS 레코드와 QR 비밀 미전송을 확인했다. | PASS |
| T17 실제 제품 로그 | 서명된 앱의 실제 페어링·재연결·철회 중 시스템 진단을 수집해 토큰·키·비밀 비노출을 확인한다. | NOT RUN |
| macOS Agent | unsigned Debug 빌드 및 메뉴바 프로세스 실행 확인. 서명 없는 호출과 프로비저닝 없이 Apple Development로 서명한 독립 Probe에서 Data Protection Keychain 저장이 `-34018`을 반환했다. | 실행 PASS, 서명된 앱 Keychain BLOCKED |
| iOS/iPadOS 앱 | Debug 시뮬레이터 빌드와 iPhone 17 Pro·iPad Pro 13-inch (M5), iOS 26.5 실행 확인. | PASS |
| iPad 시뮬레이터 Keychain | 독립 SwiftPM XCTest 러너는 12개 통과, Keychain 저장 1개는 `-34018`로 실패했다. | FAIL (해당 러너, 12/13) |
| iPhone·iPad Keychain Probe | 실제 앱 타깃에 동일한 `SessionKeychain` 소스를 넣은 별도 임시 앱을 시뮬레이터용으로 서명했다. 각 시뮬레이터에서 쓰기·갱신, 프로세스 종료·재실행 후 조회, 삭제를 확인했다. | PASS, 제품의 종단간 연결은 별도 |
| 실기기 및 실제 Wi-Fi | 확인 시 등록 iPhone과 iPad가 모두 연결 불가였다. 서명된 양쪽 앱, 같은 Wi-Fi의 실제 스캔, 단절·복구, 앱/Agent 재실행 및 제품 로그 검증이 필요하다. | BLOCKED |
| 호환성 | macOS 14, iOS/iPadOS 17 및 Intel Mac 네이티브 동작. | NOT RUN |
