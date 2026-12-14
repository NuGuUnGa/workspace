# 변경 이력

## 2026-12-14 Keychain 세션 변경 제안

- 작업 브랜치에 세션 토큰 발급·Keychain 저장, 재연결·snapshot, 양쪽 철회 및 오프라인 해제를 추가했다. 코드 PR은 리뷰 중이다. [코드 PR #18](https://github.com/NuGuUnGa/tili/pull/18) · [Issue #5 검증 결과](TEST_REPORT.md#2026-12-14-issue-5-keychain-세션-검증)

## 2026-12-13 QR 페어링 병합

- Agent의 QR 발급과 iOS/iPadOS 스캔을 기존 TLS 신원 검증 및 원자적 일회용 인증에 연결했다. Issue #4를 종료했고 병합 후 CI가 통과했다. [코드 PR #17](https://github.com/NuGuUnGa/tili/pull/17) · [`35eb134`](https://github.com/NuGuUnGa/tili/commit/35eb1345a64e303086045b98293b649044436404) · [병합 후 GitHub Actions](https://github.com/NuGuUnGa/tili/actions/runs/49099904216) · [검증 결과](TEST_REPORT.md#2026-12-13-issue-4-qr-페어링-검증)

## 2026-12-12 로컬 WSS 전송 병합

- 로컬 WSS 서버·클라이언트, QR v1 지문 및 IP SAN 검증을 tili `main`에 Squash Merge했다. Issue #3은 종료됐고 병합 후 CI가 통과했다. [코드 PR #16](https://github.com/NuGuUnGa/tili/pull/16), [`f151ecd`](https://github.com/NuGuUnGa/tili/commit/f151ecd284bfaef0308b47a5dda49696dfef0bc3), [병합 후 GitHub Actions](https://github.com/NuGuUnGa/tili/actions/runs/48947024594) [검증 결과](TEST_REPORT.md#2026-12-12-issue-3-wss-검증)

## 2026-12-12 앱 타깃 병합

- macOS 메뉴바 Agent 및 iOS/iPadOS SwiftUI 타깃이 로컬 SharedSwift를 사용하도록 구성했다. 두 scheme의 빌드와 Mac·iPhone/iPad 시뮬레이터 실행을 확인했다. tili `main` 병합 후 CI가 통과했다. [tili PR #15](https://github.com/NuGuUnGa/tili/pull/15), [병합 커밋 `5c5ab89`](https://github.com/NuGuUnGa/tili/commit/5c5ab89cb419531dafb5960615d27ee88743d720), [TEST_REPORT](TEST_REPORT.md#2026-12-12-issue-2-앱-타깃-검증)

## 개발 중인 v0.1

- 공식 Monorepo에 프로젝트 기획과 검증·결정·진행 기록을 위한 문서를 추가했다.
- macOS 및 iOS/iPadOS 공통 QR v1 코덱과 JSON 스키마, 일회용 페어링 비밀의 만료·취소·시도 제한·단일 사용 검증을 추가했다.
- Mac 개발 환경, 패키지 검증 명령 및 실기기 제약을 기록했다.
- 문서 작업 흐름과 결정·제약 기록을 정비하고, 공통 패키지 검증과 앱·실기기 검증 범위를 구분했다. GitHub API에서 확인한 저장소 공개 상태를 README에 반영했다.

## 2026-12-09 저장소 분리

- 프로젝트 이름을 tili(틸리)로 확정하고 workspace에 공식 개발 지침, 상세 기획, 개발 진행 및 검증 기록을 모았다. 기존 코드와 Git 이력은 workspace에 보존했다. [D007](DECISIONS.md#d007-프로젝트-이름과-저장소-분리)
- workspace의 원본 구현 [`1aa8ef9988583ed160a1587b184c5bff7b691b93`](https://github.com/NuGuUnGa/workspace/commit/1aa8ef9988583ed160a1587b184c5bff7b691b93)을 기준으로 공통 Swift 패키지, QR v1 스키마, 테스트와 fixture 및 `.gitignore`를 옮겼다. tili의 첫 커밋 [`bd6aa9b38ea7469e66094a20ca12665ccd462d84`](https://github.com/NuGuUnGa/tili/commit/bd6aa9b38ea7469e66094a20ca12665ccd462d84)을 푸시하고 원격 `main`의 SHA를 대조했다.

## 2026-12-09 GitHub 운영 변경 제안

- 공식 개발 규칙에 Issue·PR 기반 작업 절차를 추가하고 두 저장소의 CI 구성을 제안했다. 병합 여부와 실제 CI 결과는 PR에서 확인한다. [workspace Issue #1](https://github.com/NuGuUnGa/workspace/issues/1), [tili PR #14](https://github.com/NuGuUnGa/tili/pull/14)
- v0.1 프로토타입 개발 Issue를 마일스톤에 등록했다. [v0.1 Prototype](https://github.com/NuGuUnGa/tili/milestone/1)
