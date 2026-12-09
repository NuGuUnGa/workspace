# Architecture

## v0.1
- Swift/SwiftUI: iOS/iPadOS 단일 앱과 macOS 메뉴바 앱, AppKit 필요 부분 사용.
- 공통 Swift Package: 메시지/데이터 모델, 프로토콜 검증, 오류/상태 타입. 장기 타 플랫폼을 위해 JSON Schema 및 예시 fixture 유지.
- macOS Agent: Network.framework 또는 검증된 TLS/WebSocket 서버 라이브러리, 시스템 API, 연동 어댑터. 설치 SDK와 공식 API 확인 후 선택 근거 기록.
- iOS: QR 스캔(AVFoundation 등), TLS/WSS 클라이언트, ViewModel/상태 저장, 위젯 레지스트리 및 렌더러, 로컬 레이아웃 저장. 네트워크·카메라 권한 처리.
- QR에는 호스트/포트, 프로토콜 버전, 만료되는 충분한 엔트로피의 1회 페어링 비밀, 서버 공개키/인증서 지문을 포함한다. QR에 장기 세션 토큰을 넣지 않는다.
- 네트워크가 바뀌면 재탐색은 추후 Bonjour 지원 또는 새 QR 페어링으로 처리할 수 있다. v0.1은 고정된 저장 endpoint 재연결을 기본으로 하고 한계를 기록한다.
- 실제 값/권한 부족/미지원/오프라인/오래된 데이터를 구분한다.

## 현재 구현

- `packages/SharedSwift`는 QR JSON 코덱과 일회용 비밀 검증을 제공한다. `shared/protocol`에 QR 스키마, 패키지 테스트 리소스에 테스트 전용 fixture를 둔다.
- 전송 계층은 Network.framework의 TLS 및 WebSocket 조합을 우선 검증한다. Mac 서버와 iOS 클라이언트, 인증서 발급·보관·검증의 통합 검증이 다음 단계다. [NWProtocolTLS](https://developer.apple.com/documentation/network/nwprotocoltls), [NWProtocolWebSocket](https://developer.apple.com/documentation/network/nwprotocolwebsocket)

## 통신 계약 (제안)
공통 envelope: protocolVersion, messageId, requestId(응답 시 연계), deviceId, timestamp, type, payload, error. 메시지는 handshake, pair.request/result, auth, capabilities, telemetry.subscribe/snapshot/update, action.execute/result, integration.snapshot, ping/pong, error 등으로 구성한다. 입력 유효성 검사, 최대 메시지 크기, 타임아웃 및 중복 실행 방지. 재연결 시 최신 snapshot 요청. 시스템 값은 필요한 동안만 적정 주기로 구독하고 외부 API는 별도 캐시/수동 새로고침을 제공한다.

## 연동
- Codex: 공식 App Server의 설치 버전 스키마 확인. `account/rateLimits/read`, `thread/list` 등 지원되는 읽기 API 사용. 새 App Server가 별개 Desktop/CLI 세션의 live 이벤트를 받는다고 가정하지 않는다. 추가 추론 요청 없이 검증. 계정 자격 증명 복사 금지.
- GitHub: 공식 GraphQL `contributionsCollection.contributionCalendar` 및 REST/GraphQL의 읽기 전용 저장소 조회. 토큰의 실제 권한에 따른 결과를 표시하고 rate limit 준수.
- 음악: Apple Music에서 공개적으로 지원되는 AppleScript/자동화 등으로 검증. 비공개 시스템 프레임워크에 의존하지 않는다. Automation 권한이 필요한 경우 안내. 앱/단축키 실행은 등록된 타입만 허용.

## 저장소 구조 (목표)
```
apps/ios/
apps/macos-agent/
packages/SharedSwift/
shared/protocol/
shared/widget-schema/
shared/layout-schema/
shared/action-schema/
presets/
tests/fixtures/
docs/
.github/workflows/
AGENTS.md
README.md
CODEX_PROMPT.md
```
Android·Windows 디렉터리와 플러그인 SDK는 해당 마일스톤에 추가한다. 빈 스캐폴딩을 불필요하게 생성하지 않는다.

## 공식 참고 자료
- https://learn.chatgpt.com/docs/app-server
- https://github.com/openai/codex/blob/main/codex-rs/app-server/README.md
- https://docs.github.com/en/graphql/reference/users
- https://developer.apple.com/documentation/Technotes/tn3179-understanding-local-network-privacy
