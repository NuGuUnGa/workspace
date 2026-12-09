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

저장소 루트에서 아래와 같이 실행한다. 시뮬레이터 이름이나 버전은 `-showdestinations` 결과에 맞춰 선택한다. 기기 타깃과 Intel 타깃은 공통 패키지를 빌드한다.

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
