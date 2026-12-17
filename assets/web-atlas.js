// The links remain full-resolution image destinations if scripting is unavailable.
(() => {
  const atlas = document.getElementById('web-atlas');
  if (!atlas) return;
  const frame = atlas.querySelector('.atlas-image');
  const links = Array.from(atlas.querySelectorAll('.atlas-views a'));
  const note = atlas.querySelector('.atlas-note');
  links[0].dataset.alt = frame.querySelector('img').alt;
  let request = 0;

  async function display(link) {
    const current = ++request;
    const image = new Image();
    image.alt = link.dataset.alt;
    image.src = link.href;
    atlas.setAttribute('aria-busy', 'true');
    try {
      await image.decode();
      if (request !== current) return;
      frame.href = link.href;
      frame.replaceChildren(image);
      for (const item of links) item.removeAttribute('aria-current');
      link.setAttribute('aria-current', 'true');
      note.textContent = link.dataset.note;
      atlas.querySelector('.atlas-stat').hidden = link.dataset.component !== 'nodes';
    } catch {
      if (request === current) note.textContent = 'This map could not load. Select it again to retry.';
    } finally {
      if (request === current) atlas.removeAttribute('aria-busy');
    }
  }

  links.forEach((link, index) => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.altKey || event.shiftKey || event.button) return;
      event.preventDefault();
      display(link);
    });
    link.addEventListener('keydown', event => {
      if (!['ArrowRight', 'ArrowLeft'].includes(event.key)) return;
      event.preventDefault();
      const next = links[(index + (event.key === 'ArrowRight' ? 1 : -1) + links.length) % links.length];
      next.focus();
      display(next);
    });
  });
})();
