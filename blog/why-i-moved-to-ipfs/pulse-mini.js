(() => {
  document.querySelectorAll('[data-pulse-mini]').forEach(figure => {
    const controls = figure.querySelector('.pulse-mini-controls');
    const button = figure.querySelector('.pulse-mini-play');
    const slider = figure.querySelector('.pulse-mini-slider');
    const cursor = figure.querySelector('.pulse-mini-cursor');
    const points = [...figure.querySelectorAll('.pulse-mini-point')];
    if (!controls || !button || !slider || !cursor || !points.length) return;
    let playing = false;
    let timer = null;

    function render() {
      const block = Math.max(1, Math.min(10, Number(slider.value) || 1));
      points.forEach(point => point.classList.toggle('is-future', Number(point.dataset.step) > block));
      const x = 62 + (block - 1) * 39;
      cursor.setAttribute('d', `M${x} 23 Q${x - 1} 69 ${x} 114`);
      slider.setAttribute('aria-valuetext', `Block ${block} of 10`);
    }
    function pause() {
      playing = false;
      if (timer !== null) clearInterval(timer);
      timer = null;
      button.textContent = 'Play';
    }
    button.addEventListener('click', () => {
      if (playing) { pause(); return; }
      playing = true;
      button.textContent = 'Pause';
      if (Number(slider.value) >= 10) { slider.value = '1'; render(); }
      timer = setInterval(() => {
        slider.value = String(Math.min(10, Number(slider.value) + 1));
        render();
        if (Number(slider.value) >= 10) pause();
      }, 500);
    });
    slider.addEventListener('input', () => { pause(); render(); });
    render();
    figure.classList.add('is-ready');
    controls.hidden = false;
  });
})();
