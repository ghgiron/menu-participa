const output = document.createElement('output');
document.body.append(output);
const root = document.querySelector('.icbf-espacios-participacion-wrapper');
const get = selector => root.querySelector(selector);
const all = selector => [...root.querySelectorAll(selector)];

function check(condition, label) {
  if (!condition) throw Error(label);
}

function select(key, value) {
  const field = get('[data-key="' + key + '"]');
  field.value = value;
  field.dispatchEvent(new Event('change'));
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
  check(!get('img') && get('article').textContent.includes('<\/script>'), 'Texto escapado');
  check(all('label').every(label => label.control), 'Controles etiquetados');
  check(get('[role=status]').textContent === '1 espacio', 'Anuncio de resultados');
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
  check(get('[data-key=vigencia]').options[1].value === '2099', 'Nueva vigencia descendente');
  get('[data-tab=todos]').click();
  check(all('article').length === 8, 'Paginación inicial');
  check(all('.mp-state').slice(0, 3).map(el => el.textContent).join() === 'Abierto,Próximo,Sin fecha', 'Orden');
  check(all('.mp-cta').length === 1 && get('article .mp-cta').closest('article') === get('article'), 'CTA solo abierto');
  get('[data-action=more]').click();
  check(all('article').length === 16 && document.activeElement === all('article')[8].querySelector('h3'), 'Foco y paginación');
  get('[data-view=calendario]').click();
  check(get('.mp-month') && get('[role=status]').textContent.includes('499'), 'Calendario');
  select('anio', '2098');
  check(all('article').length === 1, 'Año de actividad distinto de vigencia');
  select('mes', '02');
  check(get('.mp-empty'), 'Mes sin actividades');
  get('[data-period=limpiar]').click();
  select('desde', '2098-01-01');
  select('hasta', '2098-01-01');
  check(all('article').length === 1, 'Extremos inclusivos');
  get('[data-period=finalizado]').click();
  check(get('.mp-state').textContent === 'Finalizado', 'Histórico');
  get('[data-period=limpiar]').click();
  select('regional', 'demo');
  check(get('[data-key=regional]').selectedOptions[0].text.includes('histórica'), 'Regional inactiva con historial');
  select('centro', 'zona');
  check(all('article').length === 1, 'Centro dependiente');
  get('.mp-chips button').click();
  check(!location.search.includes('centro='), 'Quitar dependencia elimina su centro');
  select('seccion', '6.2.6');
  select('regional', 'demo');
  select('misional', 'nueva');
  select('responsable', 'demo');
  select('centro', 'zona');
  select('modalidad', 'virtual');
  select('tipo', 'test');
  select('vigencia', '2000');
  select('estado', 'finalizado');
  check(all('[data-key=misional] option').some(option => option.text.includes('0 resultados')), 'Opciones sin coincidencias');
  get('[data-key=q]').value = 'zzzz';
  get('[data-key=q]').dispatchEvent(new Event('input'));
  await new Promise(resolve => setTimeout(resolve, 320));
  check(get('.mp-empty') && get('[role=status]').textContent === '0 espacios', 'Búsqueda sin resultados');
  get('[data-key=q]').value = 'DIALOGO';
  get('[data-key=q]').dispatchEvent(new Event('input'));
  await new Promise(resolve => setTimeout(resolve, 320));
  check(location.search.includes('q=DIALOGO') && all('article').length === 1, 'Búsqueda instantánea');
  get('[data-action=erase]').click();
  check(!location.search.includes('q=') && get('[data-key=q]').value === '', 'Borrado de búsqueda');
  check(all('article').length === 1, 'Filtros combinados');
  select('estado', 'abierto');
  check(get('.mp-empty'), 'Vacío');
  await navigate('back');
  check(all('article').length === 1, 'Atrás');
  await navigate('forward');
  check(get('.mp-empty'), 'Adelante');
  get('[data-action=clear]').click();
  for (const width of [320, 375, 390, 768, 1024, 1440]) {
    root.style.width = width + 'px';
    check(root.scrollWidth <= root.clientWidth, 'Reflujo ' + width);
    check(all('button,input,select,summary').filter(el => el.getClientRects().length).every(el => el.offsetHeight >= 44), 'Tamaño de controles');
  }
  output.textContent = 'Carga y primera representación de 500 registros en ' + Math.round(elapsed) + ' ms';
  document.body.dataset.test = 'ok';
}
run().catch(error => { output.textContent = error.stack; });
