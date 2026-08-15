# 공공느낌 HTML 슬라이드 디자인 계약

## 1. Research log

- 사용자 로컬 기준 화면: `user-polished-reference-full.png`의 성과 패널 문법을 시각 정본으로 사용한다.
- 디자인 원칙: `pencil-visual-studio/references/government-work-report/DESIGN.md`의 결론 우선, 시각 근거, 편집성 계약을 적용한다.
- 이미지 자산: 기존 이미지 모델 생성 삽화 3종을 별도 `<img>` 레이어로 재사용한다. 새 이미지 생성은 스타일 흔들림과 불필요한 범위 확대를 피하기 위해 생략한다.
- 폰트 게이트: 에이투지체는 시스템에서 확인되지 않았고 Paperlogy 전 굵기와 KoPubWorld 돋움은 확인됐다. Paperlogy를 실제 1순위로 사용한다.

## 2. Atmosphere

- 차분하고 신뢰감 있는 보건·돌봄 공공성과 브리핑 화면.
- 옅은 청색 캔버스, 흰 본문 패널, 자연스러운 딥 네이비→청록 헤더 그라디언트.
- SaaS 대시보드처럼 보이는 단색 고채도 띠, 장식용 카드 남발, 유리 효과는 쓰지 않는다.
- 모든 장은 `결론 → 시각 근거 → 검증 문구` 순서로 읽힌다.

## 3. Tokens

```css
--ink: #172536;
--navy: #063d68;
--navy-deep: #052f51;
--teal: #0c8390;
--teal-bright: #10aaa8;
--canvas: #eaf7fc;
--surface: #ffffff;
--subtle: #e7f5fb;
--line: #8fcaf2;
--muted: #637381;
--yellow: #ffd35a;
--gray-bar: #c6ced5;
--shadow: rgba(23, 37, 54, 0.14);
```

- 헤더: `linear-gradient(105deg, #052f51 0%, #0c8390 56%, #06465f 100%)` 위에 부드러운 방사형 하이라이트를 겹친다.
- 강조색은 청록과 노랑만 의미 있게 사용한다. 노랑은 개선값과 결론에 한정한다.

## 4. Typography

- 제목: `Paperlogy 8 ExtraBold`, `Paperlogy`, `KoPubWorld Dotum`, `Noto Sans KR`, sans-serif.
- 본문: `Paperlogy 5 Medium`, `KoPubWorld Dotum`, `Noto Sans KR`, sans-serif.
- 1600×900 기준 표지 제목 78px, 내용 제목 38~48px, 거대 수치 72~116px, 본문 24~30px, 주석 17~19px.
- 연도·금액·비율·기관명은 `white-space: nowrap` 또는 줄 단위 래퍼로 보호한다.
- 문안은 명사구와 판단구 중심으로 압축하고 완결형 서술문 반복을 피한다.

## 5. Layout and components

- 캔버스: 1600×900 비율, 안전 여백 58px, 상단 메타 50px, 하단 주석 30px.
- 기본 구성요소: `report-kicker`, `gradient-header`, `report-panel`, `subhead`, `metric`, `flow`, `evidence-card`, `image-layer`, `deck-controls`.
- 패널은 1.5~2px 저채도 청색 외곽선으로 분리하고, 그림자는 캔버스와 핵심 부유 패널에만 제한한다.
- 삽화는 텍스트와 분리된 교체 가능한 레이어로 유지하며 `object-fit: contain`을 사용한다.
- 프로세스 연결선은 먼저 그리고 노드·라벨을 그 위에 올린다. 화살표 문자는 쓰지 않고 CSS 선과 SVG 화살촉을 사용한다.
- 5장 구성: 표지/전체 성과 → 통합돌봄 작동 구조 → 490분→80분 증거 → 지역의료 3축 → 국민 체감 결론.

## 6. Motion and interaction

- 좌우 화살표, Home/End, 화면 버튼으로 이동한다.
- 전환은 180ms opacity/translate만 사용하고 `prefers-reduced-motion`에서 제거한다.
- 버튼은 hover, focus-visible, disabled 상태를 모두 제공한다.
- 인쇄 시 조작부를 숨기고 모든 슬라이드를 한 장씩 출력한다.

## 7. Depth and imagery

- 깊이는 캔버스의 얕은 외곽 그림자, 헤더의 자연스러운 다중 그라디언트, 핵심 숫자 주변의 미세한 광도 차이로 만든다.
- 생성 삽화는 배경·문안·수치에 굽지 않고 `assets/`에서 독립 교체한다.
- 3D 삽화는 작은 크기에서도 장면 섬이 구분되게 충분한 흰 여백을 유지한다.

## 8. Accessibility, QA, debt

- 슬라이드는 의미 있는 `<section>`과 제목 관계를 유지하며 현재 장만 접근성 트리에 노출한다.
- 모든 이미지에 설명형 `alt`, 모든 조작부에 한국어 레이블, 키보드 포커스를 제공한다.
- 1280px 이상에서는 16:9 캔버스를 온전히 표시하고, 좁은 화면에서는 동일 캔버스를 축소해 정보 위계를 보존한다.
- 수치는 레이아웃 테스트용 예시이며 실제 행정 통계가 아니라는 주석을 유지한다.
- 알려진 부채: HTML은 Figma/PPT 네이티브 도형으로 자동 변환되지 않는다. 브라우저 안에서의 DOM/CSS 편집성을 목표로 한다.
