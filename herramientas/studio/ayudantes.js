// Ayudantes para subir vídeos a YouTube Studio con Claude in Chrome (pegar con javascript_tool).
//
// Por qué: `file_upload` solo admite 3,8 MB por llamada y no funciona dentro de browser_batch.
// Método: trocear el vídeo con `split -b 3700000 video.mp4 trozos/parte-`, subir cada trozo
// (una llamada a file_upload por trozo) al campo auxiliar #trozo, juntarlo con __unir(),
// comprobar el SHA-256 contra `sha256sum` y entregarlo al diálogo de subida con __entregar().
//
// Las funciones viven en la página: abrir cada subida con «Crear» → «Subir vídeos», sin
// navegar, para no perderlas. Si se navega, volver a pegar este archivo.
(() => {
  if (!document.querySelector('#trozo')) {
    const i = document.createElement('input');
    i.type = 'file';
    i.id = 'trozo';
    i.multiple = true;
    i.style.cssText = 'position:fixed;left:0;top:0;width:2px;height:2px;opacity:0.01;z-index:99999';
    document.body.appendChild(i);
    i.addEventListener('change', () => {
      for (const f of i.files) window.__trozos.push(f);
    });
  }
  window.__trozos = window.__trozos || [];

  const hex = (buf, n = 8) => [...new Uint8Array(buf)].slice(0, n).map(b => b.toString(16).padStart(2, '0')).join('');

  // Junta los trozos en orden de nombre y devuelve [bytes, primeros 16 hex del SHA-256].
  window.__unir = async (nombre, tipo = 'video/mp4') => {
    const trozos = [...window.__trozos].sort((a, b) => a.name.localeCompare(b.name));
    const f = new File(trozos, nombre, { type: tipo });
    window.__archivo = f;
    return [trozos.length, f.size, hex(await crypto.subtle.digest('SHA-256', await f.arrayBuffer()))];
  };

  // Vacía la lista de trozos antes de subir otro archivo.
  window.__vaciar = () => { window.__trozos = []; return 0; };

  // Entrega un archivo a un <input type=file> (diálogo de subida, miniatura o subtítulos).
  window.__entregar = (input, f = window.__archivo) => {
    if (typeof input === 'string') input = document.querySelector(input);
    const dt = new DataTransfer();
    dt.items.add(f);
    input.files = dt.files;
    input.dispatchEvent(new Event('change', { bubbles: true }));
    return input.files.length;
  };

  // Sustituye el texto de un cuadro editable de Studio (título o descripción).
  window.__escribir = (selector, texto) => {
    const caja = document.querySelector(selector);
    caja.focus();
    document.execCommand('selectAll', false, null);
    document.execCommand('insertText', false, texto);
    return caja.innerText.length;
  };
  return 'ayudantes listos';
})();
