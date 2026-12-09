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

## 확정된 전송·세션 요구사항

아래 동작은 후속 구현 대상이다. 필수 보안 조건은 [SECURITY](SECURITY.md)를 따른다.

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
