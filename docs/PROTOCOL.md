# 통신 규격

## 구현된 QR v1

공통 패키지는 최대 512바이트의 JSON 페어링 제안을 읽고 쓰며, 인코더는 UTF-8을 출력한다. [스키마](https://github.com/NuGuUnGa/tili/blob/main/shared/protocol/pairing-v1.schema.json)와 [테스트 전용 예시](https://github.com/NuGuUnGa/tili/blob/main/packages/SharedSwift/Tests/SharedSwiftTests/Fixtures/pairing-v1.json)를 참고한다.

| 필드 | 규격 |
|---|---|
| `version` | 정수 `1`. 지원하지 않는 버전은 거부한다. |
| `offerID` | 현재 일회용 발급을 식별하는 UUID 문자열. |
| `host` | Mac의 IPv4 리터럴. 루프백, 0번 대역, 멀티캐스트와 예약 대역은 거부한다. Agent가 사용할 로컬 인터페이스 주소 선택은 전송 계층 요구사항이다. |
| `port` | WSS 포트. 범위는 1–65535다. |
| `certificateSHA256` | TLS 서버 리프 인증서 DER 바이트의 SHA-256, 소문자 16진수 64자. 현재 코덱은 문자열 형식을 검사한다. |
| `expiresAt` | 클라이언트 안내에 쓰는 Unix epoch 초. 유효 범위는 1–253402300799다. 실제 유효성은 Agent의 단조 시계 마감 시각으로 판정한다. |
| `secret` | 플랫폼 난수 32바이트. 표준 Base64 문자열에 패딩을 포함한다. |

발급은 한 번에 하나만 활성화한다. 새 발급은 이전 제안을 무효화하며, 120초 만료, 취소, 성공, 또는 현재 ID에 대한 다섯 번째 잘못된 비밀 제출 시 활성 발급을 폐기한다. 코드에는 테스트 전용 fixture가 포함되며 실제 비밀과 QR 원문은 저장소나 로그에 남기지 않는다.

JSON Schema는 JSON 필드 구조와 포맷을 나타낸다. Swift 디코더는 별도로 입력 바이트 수, IPv4 주소 범위 및 비밀 형식을 검사한다. 인증서 지문의 진위와 QR 발급의 실제 네트워크 사용은 이 코덱 밖에서 검증한다.

## Issue #3 전송 구현

tili `main`의 전송은 TLS 1.3을 사용하는 `wss://<IPv4>:<port>/`로 연결한다. 리스너는 Agent가 선택한 Wi-Fi 인터페이스의 사설 또는 링크 로컬 IPv4 주소에만 바인딩하며, 같은 서브넷의 피어 한 대를 받는다. 클라이언트는 사설·링크 로컬 IPv4 및 포트와 QR v1 지문 형식을 요구한다.

`verified` 상태는 인증서 검증과 WebSocket 업그레이드가 모두 성공한 뒤에만 표시한다. 이 전송만으로 애플리케이션 인증이나 기기 등록이 성립하지 않는다. Issue #3의 전송은 제어 프레임만 다룬다. Issue #4 병합에서 아래의 페어링 메시지를 추가했다. 서버·클라이언트는 연결 수립을 최대 10초 기다린다. [SECURITY](SECURITY.md#issue-3-tls-신원-정책)

## Issue #4 페어링 메시지

[코드 PR #17](https://github.com/NuGuUnGa/tili/pull/17)에서 TLS 신원 검증과 WebSocket 업그레이드가 완료된 뒤 클라이언트가 바이너리 프레임으로 `pair.request`를 한 번 보낸다. UTF-8 JSON의 `version`은 1이며, 본문에는 `offerID`(UUID)와 `secret`(32바이트의 Base64)만 포함한다. 응답은 `pair.result`, 버전 1, `result`의 `accepted`·`rejected`·`expired` 중 하나다. 앱은 전송 준비와 일회용 인증 성공을 구분하고, 결과 후 해당 단기 연결을 닫는다.

Agent는 1 KiB 메시지 한도, 연결당 한 요청 및 연결 수립을 포함한 10초 피어 제한을 적용한다. QR 인증 프레임은 10초 이동 구간에서 리스너 전체 최대 5개를 처리하며, 형식 오류도 이 한도에 포함한다. 새 QR 발급으로 이 한도가 초기화되지 않는다.

## Issue #5 Keychain 세션

아래 계약은 [코드 PR #18](https://github.com/NuGuUnGa/tili/pull/18)의 작업 브랜치 기준이다. QR v1과 `pair.request`를 그대로 사용한다. QR을 단 한 번 소비한 뒤 Agent가 대기 등록을 저장한다. `pair.result`의 `accepted`에는 `credentials`(`deviceID` UUID 및 `token` 32바이트 Base64)가 들어간다. 저장 또는 발급 실패는 `storageUnavailable`로 반환한다. 모바일은 저장 후 같은 연결에서 토큰을 제출해 대기 등록을 확정한다. 확정 전에 연결이 닫히면 대기 등록을 철회한다.

| 메시지 | 필드 및 처리 |
|---|---|
| `session.auth` | `credentials` 필수. 한 연결에서 한 번 처리한다. 재연결에서도 저장된 TLS 지문 검증 후에 보낸다. |
| `session.auth.result` | `result`는 `accepted`, `rejected`, `revoked`, `storageUnavailable` 중 하나다. |
| `session.snapshot` / `session.snapshot.result` | 인증된 연결만 요청할 수 있다. 응답의 `result`는 `accepted`이며 현재 세션 연결만 확인한다. |
| `session.revoke` / `session.revoke.result` | 인증된 연결에서 요청한다. 응답은 `revoked` 또는 `storageUnavailable`이며 Agent 로컬 철회에도 결과를 알린 뒤 연결을 닫는다. |

메시지는 바이너리 WSS 프레임 안의 UTF-8 JSON이며, 각 `type`과 정수 `version: 1`이 필요하다. 각 프레임은 최대 1 KiB이고 잘못된 메시지와 인증 전 snapshot·액션은 연결을 닫는다. 첫 인증은 QR과 함께 리스너의 10초당 5건 한도를 사용한다. 같은 연결의 대기 등록 확인은 별도 시도를 소비하지 않는다.

재연결은 저장된 IPv4·포트에만 시도한다. 포그라운드에서 1·2·4·8·16초 간격으로 제한해 재시도하며, 네트워크 경로 복구 시 다시 연결한다. 저장 지문 검증과 토큰 인증, 최신 snapshot 수신이 모두 완료되면 연결 성공을 표시한다. 지문이 변경됐거나 기존 주소를 사용할 수 없으면 새 QR 등록 경로를 안내한다. 오프라인 해제는 모바일 Keychain만 지우고 서버 철회 미확인으로 표시한다.

## 확정된 전송·세션 요구사항

아래 표는 전체 v0.1 요구사항을 정의한다. Issue #3의 구현은 위의 전송과 서버 신원 검증 범위에 해당한다. 필수 보안 조건은 [SECURITY](SECURITY.md)를 따른다.

| 단계 | 요구 동작 | 검증 기준 |
|---|---|---|
| QR 연결 준비 | 사용자가 페어링 모드를 열면 Agent가 선택한 로컬 주소·포트와 실제 리프 인증서에 대응하는 QR을 표시한다. 앱은 저장된 Mac 등록이 있으면 기존 연결을 해제한 뒤 새로 페어링한다. | 실제 iPhone/iPad에서 카메라 스캔과 같은 Wi-Fi의 Mac 연결을 확인하고, 페어링 모드 종료 후 발급이 사용되지 않는지 확인한다. T02, T03, T07 |
| TLS와 WSS | QR의 `certificateSHA256`을 TLS가 제시한 리프 인증서의 DER에서 계산한 값과 대조한 뒤 연결을 진행한다. 검증 실패·불일치 시 종료한다. 검증 완료 후 `offerID`와 `secret`을 보낸다. | 일치 시에만 다음 단계로 진행하고, 불일치·TLS 검증 실패 시 페어링 요청, 토큰 또는 액션이 전송되지 않는지 확인한다. T02, T04 |
| 첫 세션 | 현재 QR을 성공적으로 단일 사용한 뒤 기기별 인증 정보를 발급한다. Mac과 모바일에서 장기 인증 정보를 Keychain으로 관리한다. 인증된 세션에만 상태 및 허용된 액션을 제공한다. | 재시작 후 자격 증명을 복구하고 누락·잘못됨·만료·철회 상태에선 데이터와 액션을 거부하는지 확인한다. T03, T04, T05 |
| 연결 해제와 철회 | 모바일은 등록과 저장 자격 증명을 제거한다. Agent가 철회를 받거나 로컬에서 철회하면 해당 자격 증명과 활성 세션 권한을 무효화한다. Agent에 닿지 못한 상태의 해제는 로컬 완료와 서버 철회 확인을 각각 표시한다. | Agent의 철회 완료 후 기존 토큰의 재사용과 기존 세션을 통한 다음 액션이 거부되는지 확인한다. T05 |
| 재연결 | 같은 Mac의 저장 endpoint로 다시 연결하고 저장 지문과 인증 정보를 재검증한다. 성공 후 최신 snapshot을 받아 표시한다. 주소 변경으로 연결이 불가능하거나 지문이 바뀌면 상태를 알리고 새 QR 경로를 제공한다. | Wi-Fi 단절·앱 재실행 뒤 신원 확인과 snapshot 갱신을 확인한다. 주소 변경·지문 불일치·철회 상태에서는 연결 완료를 표시하지 않는지 확인한다. T04, T06 |

## 검토 중인 전송 규격

- 공통 envelope 후보는 `protocolVersion`, `messageId`, `requestId`, `deviceId`, `timestamp`, `type`, `payload`, `error`다. 요청·응답을 연결하고, 메시지 버전과 크기, 필수 필드 및 허용 타입을 검증한다.
- 메시지 후보는 `handshake`, `pair.request/result`, `auth`, `capabilities`, `telemetry.subscribe/snapshot/update`, `action.execute/result`, `integration.snapshot`, `ping/pong`, `error`다.
- WSS 경로, 인증서 발급·신뢰 검증 및 갱신 방식, 토큰 만료 정책, 요청 제한 수치, 오류 코드, 재시도·타임아웃·중복 방지 정책과 오프라인 철회 전달 방식은 검토 중이다. QR v1의 512바이트 제한은 QR 데이터에 적용한다. WSS 메시지 한도는 별도로 검증한다.

## 장기 개발 범위

자동 발견, 복수 Mac 및 QR 이외의 연결 방식은 [ROADMAP](ROADMAP.md)에서 관리한다. v0.1의 세션 대상은 저장된 Mac 한 대다.
