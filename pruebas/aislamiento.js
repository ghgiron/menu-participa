// La página de prueba se ejecuta en un perfil temporal de Chrome.
const output = document.createElement('output');
document.body.append(output);
const root = document.querySelector('.icbf-espacios-participacion-wrapper');
const host = root.parentElement;
const get = selector => root.querySelector(selector);
const size = element => getComputedStyle(element).fontSize;
const check = (condition, message) => {
  if (!condition) throw new Error(message);
};

function measure() {
  const fields = [root, get('.mp-heading h2'), get('.mp-heading p'), get('article h3'),
    get('.mp-bottom button'), get('label'), get('.mp-meta'), get('.mp-state'), get('.mp-select')];
  return fields.map(size).join(' ');
}

function run() {
  const interference = document.createElement('style');
  interference.textContent = `
    body { font: 1rem/1.2 Arial; margin: 0; }
    .field h2, .field h3 { font: bold 2rem/1.1 Georgia; margin: 1rem; }
    .field p { font-size: .8rem; margin-bottom: 1rem; }
    label, button, input, select { font: 1rem/1.5 Arial; padding: .25rem; }
    button, select { text-transform: uppercase; height: 2rem; }
    .field summary { padding: 1rem; }
    .field article { padding: 2rem; }
  `;
  document.head.append(interference);
  const baseline = new Map();
  for (const themed of [false, true]) {
    interference.disabled = !themed;
    for (const px of [16, 10, 12, 14]) {
      document.documentElement.style.fontSize = px + 'px';
      check(size(document.documentElement) === px + 'px', 'Raíz');
      for (const width of [1120, 856, 855, 720, 390, 320]) {
        host.style.width = width + 'px';
        const grid = getComputedStyle(get('.mp-items'));
        const columns = grid.gridTemplateColumns.split(' ').length;
        const key = [measure(), columns, grid.gap, getComputedStyle(get('.mp-icon'), '::before').height,
          get('.mp-bottom button').offsetHeight, get('.mp-items article').offsetHeight].join('|');
        if (!baseline.has(width)) baseline.set(width, key);
        check(key === baseline.get(width), 'Variación ' + [themed, px, width, key, baseline.get(width)]);
        check(columns === (width >= 856 ? 2 : 1), 'Columnas a ' + width);
        check(root.scrollWidth <= root.clientWidth, 'Desbordamiento a ' + width);
        check(get('.mp-bottom button').offsetHeight >= 44, 'Área táctil');
        if (width === 1120) check(measure() === '16px 30px 16px 18px 15px 14px 14px 13px 16px', measure());
      }
    }
  }
  host.style.width = '100%';
  const zoom = Number(new URLSearchParams(location.search).get('zoom'));
  check(Math.abs(devicePixelRatio - zoom) < .02, 'Zoom real ' + devicePixelRatio + ' ancho ' + innerWidth);
  check(root.scrollWidth <= root.clientWidth, 'Reflujo con zoom');
  check(getComputedStyle(get('.mp-items')).gridTemplateColumns.split(' ').length === (zoom === 2 ? 1 : 2), 'Reflujo de tarjetas');
  output.textContent = 'Zoom ' + zoom + ' · ventana ' + innerWidth + ' · ' + baseline.get(1120);
  document.body.dataset.isolation = 'ok';
}
try { run(); } catch (error) { output.textContent = error.message; }
