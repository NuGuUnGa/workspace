# 진행 상황

## 현재 마일스톤

v0.1 기능 검증용 프로토타입. 성공 기준은 [PROTOTYPE](PROTOTYPE.md)를 따른다. 구현 순서와 선행 작업은 [v0.1 Prototype 마일스톤](https://github.com/NuGuUnGa/tili/milestone/1)의 Issue에서 관리한다.

## 마지막 갱신 날짜

2026-12-13

## 현재 구현 상태

공통 Swift 패키지에 QR v1과 로컬 일회용 인증 로직을 구현했다. 두 앱의 기본 타깃은 공통 패키지에서 QR 규격 버전을 읽는다. 공통 패키지는 공식 개발 저장소인 [NuGuUnGa/tili](https://github.com/NuGuUnGa/tili)에서 관리한다. [ARCHITECTURE](ARCHITECTURE.md), [PROTOCOL](PROTOCOL.md)

## 완료된 기능

- QR JSON 인코딩·디코딩·필드 검증과 JSON Schema 및 테스트 fixture.
- 일회용 비밀의 발급·재발급·취소, 만료, 실패 제한, 원자적 단일 사용.
- `TiliAgent`와 `Tili` 타깃 및 공용 scheme이 tili `main`에 병합됐다. [tili Issue #2](https://github.com/NuGuUnGa/tili/issues/2), [tili PR #15](https://github.com/NuGuUnGa/tili/pull/15)

- 로컬 TLS 1.3/WSS 서버·클라이언트와 QR v1 리프 지문 검증을 tili `main`에 병합했다. [PR #16](https://github.com/NuGuUnGa/tili/pull/16), [`f151ecd`](https://github.com/NuGuUnGa/tili/commit/f151ecd284bfaef0308b47a5dda49696dfef0bc3), [병합 후 GitHub Actions](https://github.com/NuGuUnGa/tili/actions/runs/48947024594)

## 진행 중인 기능

Issue #3은 종료됐다. Issue #4의 QR 표시·스캔·일회용 인증을 작업 브랜치에서 구현하고 로컬 TCP/TLS 경로를 검증했다. [코드 PR #17](https://github.com/NuGuUnGa/tili/pull/17) · [검증 결과](TEST_REPORT.md#2026-12-13-issue-4-qr-페어링-검증)

## 미구현 기능

- QR 표시·카메라 스캔, Wi-Fi 페어링과 세션 보관·철회·자동 재연결.
- 시스템 모니터링·제어, 기본 페이지·위젯·로컬 레이아웃, 감성 위젯과 화면 유지 옵션.
- Codex·GitHub·Apple Music 기본 연동과 설정·진단.

## 검증 완료 항목

- 두 앱 타깃의 빌드, macOS Agent 실행, iPhone·iPad 시뮬레이터의 시작 화면을 확인했다. [앱 타깃 검증](TEST_REPORT.md#2026-12-12-issue-2-앱-타깃-검증)

- tili로 이전한 공통 패키지 테스트 6개가 Apple Silicon Mac, iPhone 17 Pro 및 iPad Pro 13-inch (M5) 시뮬레이터(iOS 26.5)에서 각각 통과했다.
- iOS `arm64` 기기 타깃 패키지 빌드와 macOS `x86_64` 패키지 교차 빌드를 확인했다. [TEST_REPORT](TEST_REPORT.md)

## 미검증 및 차단 항목

- 이전 검증에서 iPhone 18 Pro(iOS 27.0)의 XCTest 러너가 시작 단계에서 정체됐다. [KNOWN_ISSUES](KNOWN_ISSUES.md)

- 실기기의 동일 Wi-Fi 연결, QR 페어링, Keychain·철회·재연결, 제품 통합 및 연동 테스트는 미실행이다. Issue #3의 로컬 TLS 검증과 병합 후 CI는 테스트 보고서에 기록했다.
- 마지막 기기 확인 때 등록된 iPhone·iPad가 연결 불가였다. Intel Mac 네이티브 실행 및 최소 타깃 macOS 14·iOS/iPadOS 17 실행도 미검증이다. [KNOWN_ISSUES](KNOWN_ISSUES.md)

## 다음 우선순위 작업

1. 같은 Wi-Fi에서 실제 QR 페어링과 권한·실패 경로를 검증한다.
2. 인증된 연결에서 실제 CPU/RAM 조회 및 음량 제어를 검증한다.

## 관련 테스트 및 문서

[TEST_PLAN](TEST_PLAN.md) · [TEST_REPORT](TEST_REPORT.md) · [DECISIONS](DECISIONS.md) · [SECURITY](SECURITY.md) · [DEVELOPMENT](DEVELOPMENT.md)
