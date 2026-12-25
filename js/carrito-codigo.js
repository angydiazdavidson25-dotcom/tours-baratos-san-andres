// Pone un código de reserva en el mensaje de WhatsApp del carrito. No envía datos a ningún servidor.
(() => {
  const dlg = document.querySelector('.tb-dlg'); if (!dlg) return;
  dlg.querySelector('.tb-datos').insertAdjacentHTML('afterend', '<p class="tb-nota" style="margin:0 0 14px">Tu nombre y hotel solo van en el mensaje de WhatsApp que nos envías. Esta página no los manda a ningún otro lado.</p>');
  const codigo = () => { const a = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; return 'TB-' + [...crypto.getRandomValues(new Uint8Array(6))].map(n => a[n % a.length]).join(''); };
  let ultimo = {}; // mismo pedido, mismo código
  dlg.addEventListener('click', e => {
    const wa = e.target.closest('a[data-wa]'); if (!wa) return;
    const u = new URL(wa.href), pedido = (u.searchParams.get('text') || '').replace(/\nReserva: TB-\w+$/, '');
    if (pedido !== ultimo.pedido) ultimo = { pedido, code: codigo() };
    wa.href = u.origin + u.pathname + '?text=' + encodeURIComponent(pedido + '\nReserva: ' + ultimo.code);
  }, true);
})();
