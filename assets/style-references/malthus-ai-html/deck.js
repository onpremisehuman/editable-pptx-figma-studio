// 공통 슬라이드 엔진: 1920×1080 무대를 창 크기에 맞춰 축소, ←/→·스페이스·클릭으로 넘김.
// ?p=3 으로 특정 장 열기(캡처용), ?all=1 은 전 장을 세로로 나열(검수용).
(function () {
  const slides = [...document.querySelectorAll('.slide')];
  const params = new URLSearchParams(location.search);
  if (params.get('all')) {
    document.body.classList.add('all');
    return;
  }
  let i = Math.min(Math.max((parseInt(params.get('p'), 10) || 1) - 1, 0), slides.length - 1);
  const stage = document.querySelector('.stage');
  function fit() {
    const s = Math.min(innerWidth / 1920, innerHeight / 1080);
    stage.style.transform = `translate(-50%, -50%) scale(${s})`;
  }
  function show(n) {
    i = Math.min(Math.max(n, 0), slides.length - 1);
    slides.forEach((el, k) => el.classList.toggle('on', k === i));
    const pn = slides[i].querySelector('[data-page]');
    if (pn) pn.textContent = i + 1;
    history.replaceState(null, '', `?p=${i + 1}`);
  }
  addEventListener('resize', fit);
  addEventListener('keydown', (e) => {
    if (['ArrowRight', 'PageDown', ' '].includes(e.key)) show(i + 1);
    if (['ArrowLeft', 'PageUp'].includes(e.key)) show(i - 1);
  });
  stage.addEventListener('click', (e) => show(e.clientX > innerWidth / 2 ? i + 1 : i - 1));
  fit();
  show(i);
})();
