# 진행 상황

## 현재 마일스톤

v0.1 기능 검증용 프로토타입. 성공 기준은 [PROTOTYPE](PROTOTYPE.md)를 따른다. 구현 순서와 선행 작업은 [v0.1 Prototype 마일스톤](https://github.com/NuGuUnGa/tili/milestone/1)의 Issue에서 관리한다.

## 마지막 갱신 날짜

2026-12-14

## 현재 구현 상태

공통 Swift 패키지에 QR v1과 로컬 일회용 인증 로직을 구현했다. 두 앱의 기본 타깃은 공통 패키지에서 QR 규격 버전을 읽는다. 공통 패키지는 공식 개발 저장소인 [NuGuUnGa/tili](https://github.com/NuGuUnGa/tili)에서 관리한다. [ARCHITECTURE](ARCHITECTURE.md), [PROTOCOL](PROTOCOL.md)

## 완료된 기능

- QR JSON 인코딩·디코딩·필드 검증과 JSON Schema 및 테스트 fixture.
- 일회용 비밀의 발급·재발급·취소, 만료, 실패 제한, 원자적 단일 사용.
- `TiliAgent`와 `Tili` 타깃 및 공용 scheme이 tili `main`에 병합됐다. [tili Issue #2](https://github.com/NuGuUnGa/tili/issues/2), [tili PR #15](https://github.com/NuGuUnGa/tili/pull/15)

- 로컬 TLS 1.3/WSS 서버·클라이언트와 QR v1 리프 지문 검증을 tili `main`에 병합했다. [PR #16](https://github.com/NuGuUnGa/tili/pull/16), [`f151ecd`](https://github.com/NuGuUnGa/tili/commit/f151ecd284bfaef0308b47a5dda49696dfef0bc3), [병합 후 GitHub Actions](https://github.com/NuGuUnGa/tili/actions/runs/48947024594)

- Issue #4의 QR 표시·스캔·일회용 인증을 tili `main`에 병합했고 Issue를 종료했다. [코드 PR #17](https://github.com/NuGuUnGa/tili/pull/17) · [`35eb134`](https://github.com/NuGuUnGa/tili/commit/35eb1345a64e303086045b98293b649044436404) · [병합 후 GitHub Actions](https://github.com/NuGuUnGa/tili/actions/runs/49099904216)

## 진행 중인 기능

Issue #5 작업 브랜치에서 Keychain 등록, 토큰 인증, 양쪽 철회, 오프라인 해제 및 저장 endpoint 재연결을 연결했다. 코드 PR은 리뷰 중이다. [코드 PR #18](https://github.com/NuGuUnGa/tili/pull/18) · [Issue #5 검증 결과](TEST_REPORT.md#2026-12-14-issue-5-keychain-세션-검증)

## 미구현 기능

- 시스템 모니터링·제어, 기본 페이지·위젯·로컬 레이아웃, 감성 위젯과 화면 유지 옵션.
- Codex·GitHub·Apple Music 기본 연동과 설정·진단.

## 검증 완료 항목

- 두 앱 타깃의 빌드, macOS Agent 실행, iPhone·iPad 시뮬레이터의 시작 화면을 확인했다. [앱 타깃 검증](TEST_REPORT.md#2026-12-12-issue-2-앱-타깃-검증)

- tili로 이전한 공통 패키지 테스트 6개가 Apple Silicon Mac, iPhone 17 Pro 및 iPad Pro 13-inch (M5) 시뮬레이터(iOS 26.5)에서 각각 통과했다.
- iOS `arm64` 기기 타깃 패키지 빌드와 macOS `x86_64` 패키지 교차 빌드를 확인했다. [TEST_REPORT](TEST_REPORT.md)

## 미검증 및 차단 항목

- 이전 검증에서 iPhone 18 Pro(iOS 27.0)의 XCTest 러너가 시작 단계에서 정체됐다. [KNOWN_ISSUES](KNOWN_ISSUES.md)

- Issue #5 작업 브랜치에서 기존 19개를 포함한 macOS 테스트 30개와 로컬 TCP/TLS/WSS, 양쪽 앱 빌드 및 실행을 확인했다. 서명된 제품에서의 Keychain 지속성, 실제 기기의 QR·Wi-Fi·권한·세션 복구와 제품 연동은 추가 검증이 필요하다. [Issue #5 검증 결과](TEST_REPORT.md#2026-12-14-issue-5-keychain-세션-검증)
- 마지막 기기 확인 때 등록된 iPhone·iPad가 연결 불가였다. Intel Mac 네이티브 실행 및 최소 타깃 macOS 14·iOS/iPadOS 17 실행도 미검증이다. [KNOWN_ISSUES](KNOWN_ISSUES.md)

## 다음 우선순위 작업

1. Issue #5를 리뷰하고 서명된 앱 및 동일 Wi-Fi 실기기에서 앱 재실행, 철회, 복구와 진단 로그를 검증한다.
2. 인증된 연결에서 실제 CPU/RAM 조회 및 음량 제어를 검증한다.

## 관련 테스트 및 문서

[TEST_PLAN](TEST_PLAN.md) · [TEST_REPORT](TEST_REPORT.md) · [DECISIONS](DECISIONS.md) · [SECURITY](SECURITY.md) · [DEVELOPMENT](DEVELOPMENT.md)
