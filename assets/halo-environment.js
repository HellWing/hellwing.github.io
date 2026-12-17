(() => {
  'use strict';
  const figure = document.getElementById('halo-environment');
  if (!figure) return;
  const get = selector => figure.querySelector(selector);
  const svg = get('svg');
  const slider = get('input[type="range"]');

  // Hellwing et al. (2021), arXiv:2011.08840v3, Eqs. 4, 6, 7 and Tables I and II.
  // Both panels end at the break. The formation fit predicts 1 + mean redshift.
  const min = 2e8, max = 6.12e10;
  const massAt = t => min * Math.pow(max / min, t);
  const position = mass => Math.log(mass / min) / Math.log(max / min);
  const views = {
    concentration: {
      measure: 'Median concentration, c₂₀₀',
      mass: '200', ticks: [10, 12, 14, 16], bottom: 9, top: 16,
      fit: m => [9.97 * (m / max) ** -0.076, 9.72 * (m / max) ** -0.046],
      note: 'At fixed mass, a more concentrated halo has more mass near its centre. We selected relaxed haloes and measured the mass inside a sphere whose mean density is 200 times the critical density.'
    },
    formation: {
      measure: 'Mean formation redshift, z₁⁄₂',
      mass: 'FoF', ticks: [1.5, 2, 2.5, 3], bottom: 1.1, top: 3.4,
      fit: m => [2.54 * (m / max) ** -0.09 - 1, 2.37 * (m / max) ** -0.032 - 1],
      note: 'A higher redshift means earlier assembly. We traced when the main progenitor reached half of today’s halo mass. We measured mass by linking neighbouring particles with the friends-of-friends algorithm.'
    }
  };

  function element(tag, attributes, text = '') {
    const node = document.createElementNS(svg.namespaceURI, tag);
    for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
    node.textContent = text;
    svg.append(node);
    return node;
  }

  function draw() {
    const view = views[get('input[name="halo-property"]:checked').value];
    const left = 26, right = svg.clientWidth - 14, bottom = svg.clientHeight - 33;
    const x = t => left + (right - left) * t;
    const y = v => bottom - (v - view.bottom) / (view.top - view.bottom) * (bottom - 14);
    const line = (x1, y1, x2, y2, stroke) => element('line', {x1, y1, x2, y2, stroke});
    const label = (x, y, text, anchor) =>
      element('text', {x, y, 'text-anchor': anchor, fill: '#526472', 'font-size': 12}, text);
    svg.replaceChildren();
    for (const tick of view.ticks) {
      line(left, y(tick), right, y(tick), '#dce4e5');
      label(left - 6, y(tick) + 4, tick, 'end');
    }
    const marks = [[min, '2×10⁸'], [1e9, '10⁹'], [1e10, '10¹⁰'], [max, '6.12×10¹⁰']];
    for (const [mass, name] of marks) {
      const px = x(position(mass));
      line(px, bottom, px, bottom + 8, '#8296a0');
      if (mass === max) label(svg.clientWidth - 1, bottom + 25, name, 'end');
      else label(px, bottom + 25, name, 'middle');
    }
    for (const index of [0, 1]) {
      const points = Array.from({length: 101}, (_, i) =>
        x(i / 100) + ',' + y(view.fit(massAt(i / 100))[index]));
      element('polyline', {
        points: points.join(' '), fill: 'none', 'stroke-width': 2.6,
        stroke: index ? 'var(--halo-void)' : 'var(--halo-fil)',
        'stroke-dasharray': index ? '7 4' : 'none'
      });
    }
    const guide = line(0, 10, 0, bottom, '#8799a6');
    guide.setAttribute('stroke-dasharray', '2 3');
    const dot = element('circle', {r: 5.5, fill: 'var(--halo-fil)', stroke: 'white', 'stroke-width': 2});
    const box = element('rect', {width: 10, height: 10, fill: 'var(--halo-void)', stroke: 'white', 'stroke-width': 2});

    get('.halo-measure').textContent = view.measure;
    get('.halo-mass sub').textContent = view.mass;
    get('.halo-explain').textContent = view.note;

    function select() {
      const step = Number(slider.value);
      // Snap the closest slider steps to the labelled powers of ten.
      const mass = step === 28 ? 1e9 : step === 68 ? 1e10 : massAt(step / 100);
      const px = x(position(mass));
      const [filament, voids] = view.fit(mass);
      guide.setAttribute('x1', px);
      guide.setAttribute('x2', px);
      dot.setAttribute('cx', px);
      dot.setAttribute('cy', y(filament));
      box.setAttribute('x', px - 5);
      box.setAttribute('y', y(voids) - 5);
      const exponent = Math.floor(Math.log10(mass));
      const coefficient = Number((mass / 10 ** exponent).toPrecision(3));
      const units = {8: '10⁸', 9: '10⁹', 10: '10¹⁰'};
      get('.halo-mass b').textContent = (coefficient === 1 ? '' : coefficient + ' × ') + units[exponent];
      get('.halo-filaments b').textContent = filament.toFixed(2);
      get('.halo-voids b').textContent = voids.toFixed(2);
      slider.setAttribute('aria-valuetext', coefficient + ' times ten to the ' + exponent + ' h inverse solar masses');
      get('[role=status]').textContent = view.measure + '. Filaments ' + filament.toFixed(2) + '. Voids ' + voids.toFixed(2) + '.';
    }
    slider.oninput = select;
    select();
  }

  get('.halo-explorer').hidden = false;
  draw();
  get('.halo-summary').hidden = true;
  get('.halo-controls').addEventListener('change', draw);
  if ('ResizeObserver' in window) new ResizeObserver(draw).observe(svg);
  else window.addEventListener('resize', draw);
})();
