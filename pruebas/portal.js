const output = document.createElement('output');
document.body.append(output);
const root = document.querySelector('.icbf-espacios-participacion-wrapper');
const get = selector => root.querySelector(selector);
const all = selector => [...root.querySelectorAll(selector)];

function check(condition, label) {
  if (!condition) throw Error(label);
}

function openOptions(key) {
  const button = get('[data-key="' + key + '"]');
  if (button.getAttribute('aria-expanded') !== 'true') button.click();
  return button.closest('.mp-dropdown');
}

function select(key, value) {
  const field = get('[data-key="' + key + '"]');
  if (field.type === 'date') {
    field.value = value;
    field.dispatchEvent(new Event('change'));
    return;
  }
  const dropdown = openOptions(key);
  const listbox = dropdown.querySelector('[role=listbox]');
  const index = [...listbox.children].findIndex(option => option.firstChild.firstChild.textContent === value);
  check(index >= 0, 'Opción ' + value);
  listbox.children[index].click();
}

function keydown(element, key) {
  element.dispatchEvent(new KeyboardEvent('keydown', { key, bubbles: true }));
}

function navigate(direction) {
  return new Promise(resolve => {
    window.addEventListener('popstate', resolve, { once: true });
    history[direction]();
  });
}

async function run() {
  const elapsed = performance.now() - start;
  check(!get('h1') && get('.mp-heading h2').offsetHeight > 0, 'Encabezado explícito en Drupal');
  check(elapsed < 1500, 'Tiempo de carga con 500 ejercicios');
  check(all('article').length === 1 && get('article').innerText.includes('Diálogo'), 'Contexto inicial');
  check(!get('[data-key=centro]') && !get('.mp-chips').textContent.includes('Centro zonal'), 'Consulta hasta regional');
  check(get('.mp-chips').textContent.includes('Regional · Regional histórica'), 'Centro heredado conserva regional');
  check(!get('img') && get('article').textContent.includes('<\/script>'), 'Texto escapado');
  check(all('label').every(label => label.control), 'Controles etiquetados');
  check(get('.mp-count[role=status]').textContent === '1 espacio', 'Anuncio de resultados');
  check(get('.mp-info').hidden, 'Tarjeta compacta');
  get('.mp-bottom button').click();
  get('summary').click();
  check(get('details').open && get('details a').protocol === 'https:', 'Acordeón y enlace');
  check(get('.mp-context').textContent.includes('Consulta ciudadana'), 'Sección de origen');
  get('[data-tab=resultados]').click();
  check(get('.mp-empty') && location.search.includes('consulta=resultados'), 'Pestaña con filtros');
  get('[data-tab=todos]').click();
  get('[data-action=filters]').click();
  get('[data-action=clear]').click();
  check(location.search === '?otro=1&origen=6.2.3', 'Conservación del origen y parámetros ajenos');
  check(!get('[data-action=search]'), 'Sin botón Buscar');
  get('[data-tab=todos]').focus();
  get('[data-tab=todos]').dispatchEvent(new KeyboardEvent('keydown', {key: 'ArrowRight'}));
  check(document.activeElement === get('[data-tab=eventos]'), 'Teclado en pestañas dinámicas');
  get('[data-tab=nuevo]').click();
  check(all('article').length === 1, 'Pestaña de tipo nuevo');
  const years = openOptions('vigencia');
  check(years.querySelectorAll('[role=option]')[1].textContent.startsWith('2099'), 'Nueva vigencia descendente');
  keydown(years.querySelector('[role=listbox]'), 'Escape');
  get('[data-tab=todos]').click();
  check(all('article').length === 8, 'Paginación inicial');
  check(all('.mp-state').slice(0, 3).map(el => el.textContent).join() === 'Abierto,Próximo,Sin fecha', 'Orden');
  check(all('.mp-cta').length === 1 && get('article .mp-cta').closest('article') === get('article'), 'CTA solo abierto');
  get('[data-action=more]').click();
  check(all('article').length === 16 && document.activeElement === all('article')[8].querySelector('h3'), 'Foco y paginación');
  get('[data-view=calendario]').click();
  check(get('.mp-month') && get('.mp-count[role=status]').textContent.includes('499'), 'Calendario');
  select('anio', '2098');
  check(all('article').length === 1, 'Año de actividad distinto de vigencia');
  select('mes', 'febrero');
  check(get('.mp-empty'), 'Mes sin actividades');
  get('[data-period=limpiar]').click();
  select('desde', '2098-01-01');
  select('hasta', '2098-01-01');
  check(all('article').length === 1, 'Extremos inclusivos');
  get('[data-period=finalizado]').click();
  check(get('.mp-state').textContent === 'Finalizado', 'Histórico');
  get('[data-period=limpiar]').click();
  const dropdown = openOptions('misional');
  const input = dropdown.querySelector('input[type=search]');
  const choiceList = dropdown.querySelector('[role=listbox]');
  const names = [...choiceList.children].slice(1).map(option => option.firstChild.firstChild.textContent);
  const sorted = [...names].sort(new Intl.Collator('es-CO', { sensitivity: 'base' }).compare);
  check(names.length > 10 && JSON.stringify(names) === JSON.stringify(sorted), 'Orden alfabético');
  check(document.activeElement === input, 'Foco en buscador de opciones');
  input.value = 'ninguna opción de prueba';
  input.dispatchEvent(new Event('input'));
  check(choiceList.hidden && dropdown.textContent.includes('No hay opciones'), 'Búsqueda de opciones vacía');
  input.value = 'NUTRICION';
  input.dispatchEvent(new Event('input'));
  check(choiceList.children.length > 0 && [...choiceList.children].every(option =>
    option.textContent.includes('Nutrición')), 'Búsqueda de opciones sin tildes');
  keydown(input, 'ArrowDown');
  check(document.activeElement === choiceList && choiceList.getAttribute('aria-activedescendant'), 'Foco y opción activa');
  keydown(choiceList, 'Escape');
  check(document.activeElement === get('[data-key=misional]') && dropdown.querySelector('.mp-options').hidden, 'Escape restaura foco');
  select('seccion', 'Control social');
  const regional = openOptions('regional');
  const regionalSearch = regional.querySelector('input[type=search]');
  regionalSearch.value = 'regional historica';
  regionalSearch.dispatchEvent(new Event('input'));
  keydown(regionalSearch, 'Enter');
  check(location.search.includes('regional=demo') && !location.search.includes('centro='), 'Confirmación con Enter y regional histórica');
  select('misional', 'Área sintética');
  const owner = openOptions('responsable');
  const ownerSearch = owner.querySelector('input[type=search]');
  check(ownerSearch, 'Buscador de responsables');
  check(document.activeElement === ownerSearch,
    'Foco en responsables ' + document.activeElement.outerHTML.slice(0, 120));
  get('[data-key=q]').focus();
  check(owner.querySelector('.mp-options').hidden,
    'Cierre al salir con el foco ' + document.activeElement.outerHTML.slice(0, 120));
  select('responsable', 'Prueba ficticia');
  select('modalidad', 'Virtual');
  select('tipo', 'Prueba');
  select('vigencia', '2000');
  select('estado', 'Finalizado');
  const options = [...openOptions('misional').querySelectorAll('[role=option]')];
  check(options.length > 10 && options.every(option => option.textContent === option.firstChild.firstChild.textContent),
    'Opciones completas con etiquetas sin recuentos');
  const filteredYears = [...openOptions('vigencia').querySelectorAll('[role=option]')];
  check(filteredYears.map(option => option.textContent).join(',') === 'Todas,2099,2000',
    'Vigencias disponibles sin recuentos aunque alguna no coincida');
  check(all('article').length === 1, 'Consulta combinada al abrir opciones');
  get('[data-key=q]').focus();
  get('[data-key=q]').value = 'zzzz';
  get('[data-key=q]').dispatchEvent(new Event('input'));
  await new Promise(resolve => setTimeout(resolve, 320));
  check(get('.mp-empty') && get('.mp-count[role=status]').textContent === '0 espacios', 'Búsqueda sin resultados');
  get('[data-key=q]').value = 'DIALOGO';
  get('[data-key=q]').dispatchEvent(new Event('input'));
  await new Promise(resolve => setTimeout(resolve, 320));
  check(location.search.includes('q=DIALOGO') && all('article').length === 1, 'Búsqueda instantánea');
  get('[data-action=erase]').click();
  check(!location.search.includes('q=') && get('[data-key=q]').value === '', 'Borrado de búsqueda');
  check(all('article').length === 1, 'Filtros combinados');
  select('estado', 'Abierto');
  check(get('.mp-empty'), 'Vacío');
  await navigate('back');
  check(all('article').length === 1, 'Atrás');
  await navigate('forward');
  check(get('.mp-empty'), 'Adelante');
  get('[data-action=clear]').click();
  for (const width of [320, 375, 390, 768, 1024, 1440]) {
    root.style.width = width + 'px';
    check(root.scrollWidth <= root.clientWidth, 'Reflujo ' + width);
    const regionalOptions = openOptions('regional').querySelector('.mp-options');
    check(regionalOptions.getBoundingClientRect().right <= root.getBoundingClientRect().right, 'Menú sin desborde');
    keydown(regionalOptions.querySelector('input'), 'Escape');
    check(all('button,input,summary').filter(el => el.getClientRects().length).every(el => el.offsetHeight >= 44), 'Tamaño de controles');
  }
  output.textContent = 'Carga y primera representación de 500 registros en ' + Math.round(elapsed) + ' ms';
  document.body.dataset.test = 'ok';
}
run().catch(error => { output.textContent = error.stack; });
