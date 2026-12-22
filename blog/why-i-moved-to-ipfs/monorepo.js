(() => {
  const svg = document.querySelector('.monorepo-board');
  if (!svg) return;
  const items = [...svg.querySelectorAll('.monorepo-item')];
  const links = [...svg.querySelectorAll('.monorepo-link')];
  const hub = { x: 330, y: 160, halfWidth: 45, halfHeight: 45 };
  const bounds = { width: 660, height: 290 };
  let drag = null;

  function position(item) {
    return { x: Number(item.dataset.x), y: Number(item.dataset.y) };
  }

  function redraw(item, index) {
    const p = position(item);
    const box = item.getBBox();
    const cx = p.x + box.x + box.width / 2;
    const cy = p.y + box.y + box.height / 2;
    const dx = cx - hub.x;
    const dy = cy - hub.y;
    const hubScale = Math.max(Math.abs(dx) / hub.halfWidth, Math.abs(dy) / hub.halfHeight);
    const textScale = Math.max(Math.abs(dx) / (box.width / 2 + 9), Math.abs(dy) / (box.height / 2 + 9));
    if (!hubScale || !textScale || 1 / hubScale + 1 / textScale >= 1) {
      links[index].setAttribute('d', `M ${hub.x} ${hub.y} L ${hub.x} ${hub.y}`);
      return;
    }
    const sx = hub.x + dx / hubScale;
    const sy = hub.y + dy / hubScale;
    const ex = cx - dx / textScale;
    const ey = cy - dy / textScale;
    const mx = (sx + ex) / 2 + (index % 2 ? 1 : -1);
    const my = (sy + ey) / 2 + (index % 3 - 1);
    links[index].setAttribute('d', `M ${sx} ${sy} Q ${mx} ${my} ${ex} ${ey}`);
  }

  function move(item, index, x, y) {
    const box = item.getBBox();
    x = Math.max(-box.x, Math.min(bounds.width - box.x - box.width, x));
    y = Math.max(-box.y, Math.min(bounds.height - box.y - box.height, y));
    item.dataset.x = String(x);
    item.dataset.y = String(y);
    item.setAttribute('transform', `translate(${x} ${y})`);
    redraw(item, index);
  }

  function point(event) {
    const matrix = svg.getScreenCTM();
    if (!matrix) return null;
    const p = svg.createSVGPoint();
    p.x = event.clientX;
    p.y = event.clientY;
    return p.matrixTransform(matrix.inverse());
  }

  items.forEach((item, index) => {
    item.addEventListener('pointerdown', event => {
      if (event.button !== 0 && event.pointerType !== 'touch') return;
      const p = point(event);
      if (!p) return;
      const current = position(item);
      drag = { item, index, pointerId: event.pointerId, offsetX: p.x - current.x, offsetY: p.y - current.y };
      item.setPointerCapture(event.pointerId);
      item.classList.add('is-dragging');
      event.preventDefault();
    });
    item.addEventListener('pointermove', event => {
      if (!drag || drag.item !== item || drag.pointerId !== event.pointerId) return;
      const p = point(event);
      if (p) move(item, index, p.x - drag.offsetX, p.y - drag.offsetY);
    });
    const stop = event => {
      if (!drag || drag.item !== item || drag.pointerId !== event.pointerId) return;
      item.classList.remove('is-dragging');
      drag = null;
    };
    item.addEventListener('pointerup', stop);
    item.addEventListener('pointercancel', stop);
    item.addEventListener('lostpointercapture', stop);
    item.addEventListener('keydown', event => {
      const directions = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
      const direction = directions[event.key];
      if (!direction) return;
      event.preventDefault();
      const current = position(item);
      const step = event.shiftKey ? 20 : 5;
      move(item, index, current.x + direction[0] * step, current.y + direction[1] * step);
    });
  });

  const drawAll = () => items.forEach((item, index) => redraw(item, index));
  drawAll();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(drawAll);
})();
