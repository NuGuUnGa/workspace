# 테스트 결과

## 2026-12-09

| 항목 | 결과 | 근거 |
|---|---|---|
| 공식 저장소 접근 | PASS | 인증된 GitHub API에서 대상 저장소의 비공개 상태와 읽기·푸시 권한을 확인했다. Git 원격 참조 및 API 브랜치 목록은 비어 있었다. |
| T01–T17 (초기 문서 커밋 시점) | NOT RUN | 초기 커밋에는 제품 코드와 테스트가 없었다. |

### 첫 구현 검증

| ID / 항목 | 환경 | 결과 | 근거 |
|---|---|---|---|
| T01 및 T03 일부 | Apple Silicon, macOS 27.2.1 | PASS | Swift Testing 6/6. QR fixture 왕복, 잘못된 입력, 동시 요청의 단일 성공, 마감 시각 만료, 실패 제한, 재발급·취소를 검증했다. |
| T01 및 T03 일부 | iPhone 18 Pro, iOS 27.0 Simulator | PASS | 같은 패키지 테스트 6/6. |
| T01 및 T03 일부 | iPad Pro 13-inch (M5), iOS 26.5 Simulator | PASS | 같은 패키지 테스트 6/6. |
| iOS 기기 타깃 빌드 | iOS 27.0 SDK, `arm64` | PASS | 패키지 빌드 및 Mach-O 아키텍처 확인. 코드 서명 비활성 상태로 빌드했다. |
| Intel 대상 교차 빌드 | Apple Silicon, macOS 27.0 SDK, `x86_64` | PASS | 패키지 빌드 및 Mach-O 아키텍처 확인. |
| T17 저장소 검사 | 두 커밋의 추적 파일 | PASS | 변경사항과 고정된 테스트 fixture를 검토하고 개인 키·GitHub 토큰 패턴을 검사했다. 제품 로그 검증은 NOT RUN. |
| T02, T03의 네트워크 사례 및 T04–T16 | 앱 및 통합 환경 | NOT RUN | 실제 QR 표시·스캔, TLS, Keychain, UI, 시스템 제어 및 외부 연동은 구현 전이다. |
| 실제 iPhone·iPad | `xcrun devicectl list devices` | BLOCKED | 등록된 두 기기가 연결 불가로 표시됐다. 설치·코드 서명 및 카메라·로컬 Wi-Fi 검증은 수행하지 못했다. |
| Intel Mac 및 최소 OS 실행 | Intel Mac, macOS 14, iOS/iPadOS 17 | NOT RUN | 해당 플랫폼과 버전에서 실행하지 않았다. |

### 재현 명령

저장소 루트에서 아래와 같이 실행한다. 시뮬레이터 이름이나 버전은 `-showdestinations` 결과에 맞춰 선택한다. 기기 타깃과 Intel 타깃은 공통 패키지를 빌드한다.

```sh
xcrun swift test --package-path packages/SharedSwift
cd packages/SharedSwift
xcodebuild -list
xcodebuild -scheme SharedSwift -showdestinations
xcodebuild -scheme SharedSwift \
  -destination 'platform=iOS Simulator,name=iPhone 18 Pro,OS=27.0' \
  -destination 'platform=iOS Simulator,name=iPad Pro 13-inch (M5),OS=26.5' \
  -parallel-testing-enabled NO CODE_SIGNING_ALLOWED=NO test
xcodebuild -scheme SharedSwift -destination 'generic/platform=iOS' \
  CODE_SIGNING_ALLOWED=NO build
xcodebuild -scheme SharedSwift -destination 'generic/platform=macOS' \
  ARCHS=x86_64 ONLY_ACTIVE_ARCH=NO CODE_SIGNING_ALLOWED=NO build
```
