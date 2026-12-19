// The table is both the source and the accessible, script-free version.
(() => {
  const figure = document.querySelector('.lucid-haloes');
  if (!figure) return;
  const chart = figure.querySelector('.clump-chart');
  const slider = chart.querySelector('input');
  const rows = figure.querySelectorAll('tbody tr');
  const names = Array.from(figure.querySelectorAll('thead th')).slice(1);
  const bars = names.map(name => {
    const row = document.createElement('div');
    const label = document.createElement('span');
    const value = document.createElement('strong');
    const track = document.createElement('div');
    label.textContent = name.textContent;
    row.append(label, value, track);
    chart.querySelector('.clump-bars').append(row);
    return {value, track};
  });

  function select() {
    const [cut, ...counts] = Array.from(rows[slider.value].cells, cell => cell.textContent);
    const means = counts.map(value => parseFloat(value));
    const maximum = [2, 5, 10, 20, 30, 50, 75, 100].find(limit => limit >= Math.max(...means));
    chart.querySelector('label strong').textContent = cut;
    slider.setAttribute('aria-valuetext', cut + ' of the host mass');
    bars.forEach(({value, track}, index) => {
      value.textContent = counts[index];
      track.style.setProperty('--extent', (100 * means[index] / maximum) + '%');
    });
    chart.querySelector('.clump-limit').textContent = maximum;
    chart.querySelector('[role=status]').textContent = 'Mean counts per 100 hosts. ' +
      names.map((name, i) => name.textContent + ' ' + counts[i]).join('. ');
  }

  slider.max = rows.length - 1;
  slider.addEventListener('input', select);
  select();
  chart.hidden = false;
})();
