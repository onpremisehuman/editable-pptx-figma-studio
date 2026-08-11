# 설치와 사전 조건

## 공통 필수

- Codex 또는 동등한 에이전트 실행 환경
- Git
- Node.js: PPTX 생성과 검증 도구 실행
- PowerShell 7 (`pwsh`): Windows 사전점검 스크립트 실행
- 선택한 한글 폰트의 정확한 패밀리

## PPTX 경로

- PowerPoint: 생성에는 불필요, 직접 편집과 최종 충실도 QA에는 권장
- PPTX 생성 엔진: 현재 Codex Presentations 런타임 또는 동등한 라이브러리
- 호환 렌더러와 오버플로 검사 도구

## Figma 경로

- Figma 계정
- 원격 생성 시 Figma MCP 연결
- 로컬 폰트 적용 시 Figma Desktop과 개발 플러그인
- 계정 폰트 업로드 경로를 사용할 때는 해당 요금제와 글꼴 업로드 권한

## 폰트

AI Visual How-to는 `Paperlogy 8 ExtraBold`, `Paperlogy 6 SemiBold`, `Paperlogy 4 Regular`, `비트로 코어 TTF`를 정확히 요구한다.

폰트 파일을 저장소에 포함하기 전 재배포 라이선스를 확인한다. 기본 저장소에는 폰트 바이너리를 넣지 않고 설치 확인만 수행한다.

```powershell
pwsh -NoProfile -File scripts/check-prerequisites.ps1
```
