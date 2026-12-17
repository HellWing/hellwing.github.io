// Each photograph is a direct file link until the native dialog is available.
(() => {
  const links = Array.from(document.querySelectorAll('a.wh-photo'));
  const viewer = document.createElement('dialog');
  if (!links.length || !viewer.showModal) return;

  viewer.className = 'wh-viewer';
  viewer.setAttribute('aria-label', 'Photographs');
  viewer.innerHTML = `
    <div class="wh-toolbar">
      <span class="wh-count"></span>
      <button type="button" class="wh-close" autofocus>Close ×</button>
    </div>
    <div class="wh-stage"><img alt=""></div>
    <div class="wh-controls">
      <button type="button" aria-label="Previous photograph">←</button>
      <p aria-live="polite" aria-atomic="true"></p>
      <button type="button" aria-label="Next photograph">→</button>
    </div>`;
  document.body.append(viewer);

  const img = viewer.querySelector('img');
  const label = viewer.querySelector('p');
  const [close, prev, next] = viewer.querySelectorAll('button');
  let group, index;
  function show(i) {
    index = (i + group.length) % group.length;
    const link = group[index];
    img.alt = link.querySelector('img').alt;
    img.src = link.href;
    const caption = link.closest('figure').querySelector('figcaption');
    label.replaceChildren(...Array.from(caption.children, node => node.cloneNode(true)));
    viewer.querySelector('.wh-count').textContent = (index + 1) + ' / ' + group.length;
    prev.hidden = next.hidden = group.length < 2;
  }
  for (const link of links) {
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', event => {
      if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      group = links.filter(item => item.dataset.album === link.dataset.album);
      show(group.indexOf(link));
      viewer.showModal();
    });
  }
  prev.onclick = () => show(index - 1);
  next.onclick = () => show(index + 1);
  close.onclick = () => viewer.close();
  viewer.addEventListener('click', e => {
    if (e.target === viewer || e.target.classList.contains('wh-stage')) viewer.close();
  });
  viewer.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') show(index - 1);
    if (e.key === 'ArrowRight') show(index + 1);
  });
  let start;
  img.addEventListener('touchstart', e => { start = e.touches.length === 1 ? e.touches[0] : null; });
  img.addEventListener('touchend', e => {
    if (!start || e.touches.length) return;
    const dx = e.changedTouches[0].clientX - start.clientX;
    const dy = e.changedTouches[0].clientY - start.clientY;
    if (Math.abs(dx) > Math.max(50, Math.abs(dy) * 1.5)) show(index + (dx < 0 ? 1 : -1));
    start = null;
  });
})();
