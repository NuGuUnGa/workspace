# 진행 상황

## 현재 마일스톤

v0.1 기능 검증용 프로토타입. 성공 기준은 [PROTOTYPE](PROTOTYPE.md)를 따른다. 구현 순서와 선행 작업은 [v0.1 Prototype 마일스톤](https://github.com/NuGuUnGa/tili/milestone/1)의 Issue에서 관리한다.

## 마지막 갱신 날짜

2026-12-12

## 현재 구현 상태

실행 가능한 제품 앱에 앞서 공통 Swift 패키지의 QR v1과 로컬 일회용 인증 로직을 구현했다. 공통 패키지는 공식 개발 저장소인 [NuGuUnGa/tili](https://github.com/NuGuUnGa/tili)에서 관리한다. [ARCHITECTURE](ARCHITECTURE.md), [PROTOCOL](PROTOCOL.md)

### 리뷰 중인 Issue #2

작업 브랜치에서 `TiliAgent`와 `Tili` 타깃을 빌드·실행했고, 두 앱이 기존 `SharedSwift`의 QR 규격을 사용한다. macOS Agent는 실행 완료를 확인했고 iPhone·iPad 시뮬레이터에서는 시작 화면을 확인했다. 코드 PR은 main 병합 전이며, 검증 범위는 [TEST_REPORT](TEST_REPORT.md#2026-12-12-issue-2-앱-타깃-검증)에 기록했다. [tili Issue #2](https://github.com/NuGuUnGa/tili/issues/2), [tili PR #15](https://github.com/NuGuUnGa/tili/pull/15)

## 완료된 기능

- QR JSON 인코딩·디코딩·필드 검증과 JSON Schema 및 테스트 fixture.
- 일회용 비밀의 발급·재발급·취소, 만료, 실패 제한, 원자적 단일 사용.

## 진행 중인 기능

현재 기능 구현 작업 항목은 없다. 두 저장소의 관리 설정과 CI 구성은 환경 설정 Issue 및 PR에서 추적한다. [workspace Issue #1](https://github.com/NuGuUnGa/workspace/issues/1), [tili PR #14](https://github.com/NuGuUnGa/tili/pull/14)

## 미구현 기능

- Mac 메뉴바 Agent와 iOS/iPadOS 앱, 카메라 QR 스캔, 인증된 Wi-Fi 연결, 세션 보관·철회·자동 재연결.
- 시스템 모니터링·제어, 기본 페이지·위젯·로컬 레이아웃, 감성 위젯과 화면 유지 옵션.
- Codex·GitHub·Apple Music 기본 연동과 설정·진단.

## 검증 완료 항목

- tili로 이전한 공통 패키지 테스트 6개가 Apple Silicon Mac, iPhone 17 Pro 및 iPad Pro 13-inch (M5) 시뮬레이터(iOS 26.5)에서 각각 통과했다.
- iOS `arm64` 기기 타깃 패키지 빌드와 macOS `x86_64` 패키지 교차 빌드를 확인했다. [TEST_REPORT](TEST_REPORT.md)

## 미검증 및 차단 항목

- 이전 검증에서 iPhone 18 Pro(iOS 27.0)의 XCTest 러너가 시작 단계에서 정체됐다. [KNOWN_ISSUES](KNOWN_ISSUES.md)

- 실제 Wi-Fi 페어링, TLS 서버 신원 확인, Keychain·철회·재연결, 제품 앱 및 연동 테스트는 미실행이다.
- 마지막 기기 확인 때 등록된 iPhone·iPad가 연결 불가였다. Intel Mac 네이티브 실행 및 최소 타깃 macOS 14·iOS/iPadOS 17 실행도 미검증이다. [KNOWN_ISSUES](KNOWN_ISSUES.md)

## 다음 우선순위 작업

1. Mac Agent와 iOS 앱의 최소 타깃을 만들고 TLS/WSS 및 인증서 신원 검증을 통합한다.
2. 같은 Wi-Fi에서 실제 QR 페어링과 권한·실패 경로를 검증한다.
3. 인증된 연결에서 실제 CPU/RAM 조회 및 음량 제어를 검증한다.

## 관련 테스트 및 문서

[TEST_PLAN](TEST_PLAN.md) · [TEST_REPORT](TEST_REPORT.md) · [DECISIONS](DECISIONS.md) · [SECURITY](SECURITY.md) · [DEVELOPMENT](DEVELOPMENT.md)
