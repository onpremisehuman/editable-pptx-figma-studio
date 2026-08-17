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
- 기본 경로: Figma Desktop, Figwright 개발 플러그인과 로컬 MCP 서버
- 대체 경로: 사용자가 명시적으로 요청했거나 로컬 연결을 사용할 수 없을 때 공식 Figma MCP 연결
- 계정 폰트 업로드 경로를 사용할 때는 해당 요금제와 글꼴 업로드 권한
- Figma 개인 접근 토큰은 이 스킬의 사전 조건이 아니며 요청하거나 저장하지 않음

## 폰트

AI Visual How-to는 `Paperlogy 8 ExtraBold`, `Paperlogy 6 SemiBold`, `Paperlogy 4 Regular`, `비트로 코어 TTF`를 정확히 요구한다.

폰트 파일을 저장소에 포함하기 전 재배포 라이선스를 확인한다. 기본 저장소에는 폰트 바이너리를 넣지 않고 설치 확인만 수행한다.

에이전트는 로컬 폰트를 직접 설치하거나 복구하지 않는다. Windows 글꼴 폴더에 파일을 복사하거나, `HKCU/HKLM ...\Fonts` 레지스트리를 편집하거나, name table을 변조하거나, Office 캐시를 삭제·재구성하지 않는다. 설치가 필요하면 공식 배포본과 Windows의 표준 설치 UI를 안내하고 사용자에게 맡긴다. OS 목록과 PowerPoint 목록이 다르면 이를 설치 실패로 단정하지 말고 PowerPoint에서 실제 적용 여부를 별도로 확인한다.

```powershell
pwsh -NoProfile -File scripts/check-prerequisites.ps1
```
