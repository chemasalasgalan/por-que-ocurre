// Ayudantes para subir y programar en YouTube Studio desde la propia página.
// Studio no deja cargarlo con eval (Trusted Types): se pega este archivo entero en la consola o en la herramienta
// de JavaScript, en la pestaña de Contenido, y después:
//   await iniciar('<SHA de main>', '<SHA de entregas>'); cola(['s007plan', ...])   // y res() para ver cómo va
// Solo programa lo que está en la ficha JSON (aprobada por Chema) y se para al primer fallo.
(() => {
  const RAIZ = 'https://raw.githubusercontent.com/chemasalasgalan/por-que-ocurre/';
  const MESES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sept', 'oct', 'nov', 'dic'];
  const w = window;
  // MessageChannel rompe la cadena de temporizadores: con el panel oculto, el navegador los frena a uno por minuto.
  w.zz = ms => new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = () => { c.port1.close(); setTimeout(r, ms); }; c.port2.postMessage(0); });
  w.LOG = {}; w.RES = {}; w.PARO = null;
  w.iniciar = async (main, entregas, ficha = 'guiones/subida-006-008.json') => {
    w.MAIN = main; w.ENT = entregas;
    w.D = await fetch(`${RAIZ}${main}/${ficha}`).then(r => r.json());
    return D.length;
  };
  w.dl = () => document.querySelector('ytcp-uploads-dialog');
  w.pie = () => dl()?.querySelector('ytcp-video-upload-progress,.progress-label')?.innerText.replace(/\s+/g, ' ') || '';
  w.compartir = () => document.querySelector('ytcp-video-share-dialog')?.innerText.replace(/\s+/g, ' ') || '';
  const poner = async (el, t) => {
    el.focus(); getSelection().selectAllChildren(el);
    document.execCommand('insertText', false, t); await zz(400); return el.innerText.trim();
  };
  const archivo = (input, blob, nombre, type) => {
    const dt = new DataTransfer(); dt.items.add(new File([blob], nombre, { type }));
    input.files = dt.files; input.dispatchEvent(new Event('change', { bubbles: true }));
  };
  w.subir = async id => {
    const o = D.find(x => x.id == id);
    const b = await fetch(`${RAIZ}${ENT}/${o.f}.mp4`).then(r => r.arrayBuffer());
    const h = [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join('');
    if (h !== o.sha) throw 'SHA-256 distinto ' + h;
    const sel = 'ytcp-uploads-dialog input[type=file],input[type=file][name=Filedata]';
    if (!document.querySelector(sel)) {
      [...document.querySelectorAll('button,ytcp-button')].find(x => /^(Crear|Create)$/.test(x.innerText.trim()))?.click(); await zz(1000);
      [...document.querySelectorAll('tp-yt-paper-item')].find(x => /Subir v|Upload v/.test(x.innerText))?.click(); await zz(2000);
    }
    const i = document.querySelector(sel); if (!i) throw 'sin selector de archivo';
    archivo(i, b, o.f + '.mp4', 'video/mp4'); await zz(6000);
  };
  // Un canal nuevo no tiene idioma ni categoría por defecto: se eligen en cada subida si hace falta.
  w.elegir = async (sel, re) => {
    const c = dl().querySelector(sel); if (re.test(c.innerText.trim())) return;
    (c.querySelector('ytcp-dropdown-trigger') || c).click(); await zz(2000);
    [...document.querySelectorAll('tp-yt-paper-item')].find(x => x.offsetParent && re.test(x.innerText.trim()))?.click(); await zz(1500);
  };
  w.fichar = async id => {
    const o = D.find(x => x.id == id), d = dl();
    const t = await poner(d.querySelector('#title-textarea #textbox'), o.t);
    if (t !== o.t.trim()) throw 'título ' + t;
    const n = (await poner(d.querySelector('#description-textarea #textbox'), o.d)).length;
    if (Math.abs(n - o.d.length) > 3) throw 'descripción ' + n;
    if (o.mini) {
      const b = await fetch(`${RAIZ}${MAIN}/recursos/miniaturas/${o.mini}.jpg`).then(r => r.blob());
      const i = d.querySelector('ytcp-thumbnail-uploader input[type=file],input#file-loader');
      if (i) archivo(i, b, 'mini.jpg', 'image/jpeg');
    }
    const mas = d.querySelector('#toggle-button');
    if (mas && /Mostrar más|Show more/.test(mas.innerText)) mas.click(); await zz(2500);
    await elegir('#language-input', o.idioma == 'en' ? /^(Idioma del vídeo\s+)?Inglés$/ : /^(Idioma del vídeo\s+)?Español$/);
    await elegir('#category', /^Educación$/);
    if (!d.querySelector('#tags-container ytcp-chip')) {
      const ti = d.querySelector('#tags-container #text-input'); ti.focus(); ti.value = o.tags + ',';
      ti.dispatchEvent(new Event('input', { bubbles: true }));
      ti.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', keyCode: 13, bubbles: true })); await zz(600);
    }
    const N = ['VIDEO_MADE_FOR_KIDS_NOT_MFK', 'VIDEO_HAS_ALTERED_CONTENT_NO', 'VIDEO_PAID_PRODUCT_PLACEMENT_NO'];
    for (const x of N) { d.querySelector(`tp-yt-paper-radio-button[name=${x}]`)?.click(); await zz(300); }
    if (N.some(x => d.querySelector(`tp-yt-paper-radio-button[name=${x}]`)?.getAttribute('aria-checked') !== 'true')) throw 'declaraciones';
    const idioma = d.querySelector('#language-input')?.innerText || '';
    if (!(o.idioma == 'en' ? /Inglés|English/ : /Español/).test(idioma)) throw 'idioma ' + idioma;
    if (!/Educación/.test(d.querySelector('#category')?.innerText)) throw 'categoría';
    return [n, d.querySelectorAll('#tags-container ytcp-chip').length + ' etiquetas', idioma.trim(), d.querySelector('#category')?.innerText.trim()].join(' · ');
  };
  // El día se elige pulsando en el calendario: el campo de texto no confirma la fecha si la ventana no tiene el foco.
  // Se repite hasta que el botón muestra la fecha: el calendario puede existir, pero vacío u oculto.
  w.dia = async (d, mes) => {
    const meses = () => [...document.querySelectorAll('ytcp-date-picker .calendar-month')], boton = () => dl().querySelector('#datepicker-trigger');
    for (let k = 0; k < 8 && boton().innerText.trim() !== `${d} ${mes}`; k++) {
      if (!meses().length) boton().click(); await zz(2500);
      const cal = meses().find(m => new RegExp(mes, 'i').test(m.innerText));
      [...(cal?.querySelectorAll('.calendar-day') || [])].find(x => x.innerText.trim() == String(d))?.click(); await zz(2000);
    }
  };
  const fecharUna = async id => {
    const o = D.find(x => x.id == id), [y, m, dd] = o.fecha.split('-').map(Number), texto = `${dd} ${MESES[m - 1]} ${y}`;
    const boton = () => dl().querySelector('#datepicker-trigger'), abrir = () => dl().querySelector('#second-container-expand-button');
    for (let k = 0; k < 4 && !abrir()?.offsetParent && !boton()?.offsetParent; k++) { dl().querySelector('#next-button').click(); await zz(2000); }
    if (!boton()?.offsetParent) { abrir()?.click(); await zz(1500); }
    if (boton().innerText.trim() !== texto) await dia(dd, `${MESES[m - 1]} ${y}`);
    const ti = dl().querySelector('#time-of-day-container input, tp-yt-iron-input input');
    if (ti.value !== o.hora) {
      ti.click(); ti.focus(); await zz(1200);
      [...document.querySelectorAll('tp-yt-paper-item')].filter(x => x.innerText.trim() == o.hora).forEach(x => x.click()); await zz(800);
    }
    if (boton().innerText.trim() !== texto || ti.value !== o.hora) throw 'fecha ' + boton().innerText + ' ' + ti.value;
  };
  w.fechar = async id => { let e; for (let k = 0; k < 4; k++) { try { return await fecharUna(id); } catch (x) { e = x; await zz(2500); } } throw e; };
  // Con el borrador ya abierto: rellena, espera las comprobaciones, programa y confirma.
  w.termina = async id => {
    for (let k = 0; k < 20 && !dl()?.querySelector('#title-textarea #textbox'); k++) await zz(1000); await zz(2000);
    LOG[id] = await fichar(id);
    for (let k = 0; k < 600 && !/Comprobaciones completadas|Checks complete/.test(pie()); k++) await zz(2000);
    if (!/No se han encontrado problemas|No issues found/.test(pie())) throw 'comprobaciones: ' + pie();
    for (let k = 0; k < 30 && !/Guardado como|Saved as/.test(dl().innerText); k++) await zz(1000);
    await fechar(id); dl().querySelector('#done-button').click();
    for (let k = 0; k < 120 && !/programado|scheduled/i.test(compartir()); k++) await zz(1000);
    if (!compartir()) throw 'sin confirmación'; RES[id] = compartir();
  };
  w.cierra = () => [...document.querySelectorAll('ytcp-video-share-dialog ytcp-button, ytcp-button#close-button')]
    .filter(x => x.offsetParent && /Cerrar|Close/.test(x.innerText)).forEach(x => x.click());
  w.cola = async (ids, abierto = false) => {
    for (const id of ids) {
      try { if (!abierto) { cierra(); await zz(1500); await subir(id); } abierto = false; await termina(id); }
      catch (e) { RES[id] = 'ERR ' + e; w.PARO = id; return; }
    }
    w.PARO = 'fin';
  };
  w.res = () => JSON.stringify({ paro: PARO, pie: pie(), LOG, r: Object.entries(RES).map(([k, v]) => k + ': ' + (v.match(/el (\d+ de \w+ de \d+ a las [\d:]+)/)?.[1] || v) + ' ' + (v.match(/shorts\/([\w-]+)|youtu\.be\/([\w-]+)/)?.[0] || '')) });
})();
