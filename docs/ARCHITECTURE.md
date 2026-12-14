# Architecture

## 실제 구현

아래 구현 경로는 [NuGuUnGa/tili](https://github.com/NuGuUnGa/tili)를 기준으로 한다.

- `packages/SharedSwift`는 앱 간에 공유할 QR JSON 코덱, 페어링 오류 타입과 일회용 비밀 검증을 제공한다. [QR v1 규격](PROTOCOL.md#구현된-qr-v1)
- `shared/protocol`에 QR JSON Schema를, 패키지 테스트 리소스에 fixture를 둔다. 현재 동작은 공통 패키지 내부에서 검증했다. [TEST_REPORT](TEST_REPORT.md)

## Issue #3 로컬 WSS 전송

- `packages/SharedSwift`의 `LocalWSSServer`와 `PinnedWSSClient`가 Network.framework로 전송을 구성한다. macOS Agent 메뉴와 iOS/iPadOS 화면은 공개 연결 상태를 표시한다.
- `LocalWSSEndpoint`는 기존 `PairingOffer`에서 호스트·포트·지문만 추출한다. 일회용 발급·검증 모듈과 QR v1 스키마를 유지한다. [PROTOCOL](PROTOCOL.md#issue-3-전송-구현)

## Issue #5 Keychain 세션

작업 브랜치의 `SessionKeychain`은 역할별 등록 하나를 저장한다. `SessionRegistry`는 Agent의 등록 상태와 검증, `SessionMessage`는 WSS 메시지 계약을 맡는다. `PinnedWSSClient`는 전송 검증과 인증, 재시도 및 snapshot 수신을 관리한다. 앱 화면은 상태를 구독하고 페어링·해제·철회 동작을 호출한다. [코드 PR #18](https://github.com/NuGuUnGa/tili/pull/18)

## 확정된 v0.1 구조와 미구현 항목

| 구성 요소 | 책임 |
|---|---|
| Mac 메뉴바 Agent | Swift/SwiftUI 및 필요한 AppKit을 사용한다. 로컬 네트워크에서 인증 연결을 받고, OS 시스템 정보와 허용된 제어·연동 어댑터를 제공한다. |
| iOS/iPadOS 단일 앱 | SwiftUI 화면과 상태·기능 로직을 분리한다. QR 카메라 스캔, 로컬 네트워크 및 카메라 권한 안내, 단일 Mac 연결 상태, 페이지·위젯 레지스트리와 렌더링, 로컬 레이아웃 저장을 맡는다. |
| 신원과 세션 | QR v1의 리프 인증서 지문으로 신원을 확인하는 WSS/TLS를 사용한다. 기기 단위 세션 인증·Keychain, 철회 및 재연결 동작은 [PROTOCOL](PROTOCOL.md)에 정의한다. |
| 조회와 상태 | 실제 값·오프라인·권한 부족·미지원·오래된 데이터를 구분한다. 시스템 값은 필요한 동안만 구독하고, 외부 API는 별도 캐시와 수동 새로고침을 제공한다. 재연결 후 최신 snapshot을 요청한다. |

## 검토 중

- 전송 계층은 Network.framework의 TLS와 WebSocket 조합을 사용한다. 로컬 통합에서 검증했으며 실기기 검증은 남아 있다. 별도 서버 라이브러리가 필요해지면 [AGENTS](../AGENTS.md)의 확인 절차를 따른다. [NWProtocolTLS](https://developer.apple.com/documentation/network/nwprotocoltls), [NWProtocolWebSocket](https://developer.apple.com/documentation/network/nwprotocolwebsocket)
- AVFoundation 등 공식 스캔 API의 호환성, 인증서 발급·갱신 방법, 구체적인 메시지 이름과 envelope는 검토 중이다. [PROTOCOL](PROTOCOL.md)

## v0.1 연동 계획

- Codex: 공식 App Server의 설치 버전 스키마 확인. `account/rateLimits/read`, `thread/list` 등 지원되는 읽기 API 사용. 새 App Server가 별개 Desktop/CLI 세션의 live 이벤트를 받는다고 가정하지 않는다. 추가 추론 요청 없이 검증. 계정 자격 증명 복사 금지.
- GitHub: 공식 GraphQL `contributionsCollection.contributionCalendar` 및 REST/GraphQL의 읽기 전용 저장소 조회. 토큰의 실제 권한에 따른 결과를 표시하고 rate limit 준수.
- 음악: Apple Music에서 공개적으로 지원되는 AppleScript/자동화 등으로 검증. 비공개 시스템 프레임워크에 의존하지 않는다. Automation 권한이 필요한 경우 안내. 앱/단축키 실행은 등록된 타입만 허용.

## tili 저장소 구조 (목표)

```text
apps/ios/
apps/macos-agent/
packages/SharedSwift/
shared/protocol/
shared/widget-schema/
shared/layout-schema/
shared/action-schema/
presets/
tests/fixtures/
.github/workflows/
AGENTS.md
README.md
```

상세 명세와 진행 기록은 [NuGuUnGa/workspace](https://github.com/NuGuUnGa/workspace)에서 관리한다. Android·Windows 디렉터리와 플러그인 SDK는 해당 마일스톤에 추가한다. 빈 스캐폴딩을 불필요하게 생성하지 않는다.

## 장기 개발 범위

Android·Windows, 다중 컴퓨터 및 등록 기기 자동 발견 등은 [VISION](VISION.md)과 [ROADMAP](ROADMAP.md)을 따른다. v0.1 재연결은 저장된 endpoint를 사용한다. 네트워크 변경 후 자동 탐색은 Bonjour 등 후속 방식을 검토한다.

## 공식 참고 자료

- <https://learn.chatgpt.com/docs/app-server>
- <https://github.com/openai/codex/blob/main/codex-rs/app-server/README.md>
- <https://docs.github.com/en/graphql/reference/users>
- <https://developer.apple.com/documentation/Technotes/tn3179-understanding-local-network-privacy>
