// Envía cada reserva del carrito al panel admin (Firebase, reservas_web/<código>).
// La reserva sigue llegando por WhatsApp aunque este envío falle.
(() => {
  const cfg = window.TB_FIREBASE_CONFIG, dlg = document.querySelector('.tb-dlg');
  if (!cfg || !cfg.databaseURL || !dlg || !window.Carrito) return;

  const datos = dlg.querySelector('.tb-datos'), form = dlg.querySelector('form').elements;
  datos.insertAdjacentHTML('beforeend', '<label style="grid-column:1/-1">Tu WhatsApp<input name="tel" type="tel" autocomplete="tel" maxlength="25"></label>');
  datos.insertAdjacentHTML('afterend', '<p class="tb-nota" style="margin:0 0 14px">Al reservar guardamos tu pedido, nombre, WhatsApp y hotel para gestionar tu reserva.</p>');

  const LUGAR = { sai: 'San Andrés', ctg: 'Cartagena', nissi: 'Islas del Rosario' };
  const cop = n => '$' + Math.round(n).toLocaleString('es-CO');
  const codigo = () => { const a = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; return 'TB-' + [...crypto.getRandomValues(new Uint8Array(6))].map(n => a[n % a.length]).join(''); };
  let ultimo = {}; // mismo pedido, mismo código: no se duplica si tocan dos veces

  const reserva = () => {
    const g = JSON.parse(localStorage.getItem('carrito') || '{}'), v = g.v || [];
    if (!v.length) return null;
    const tours = v.map(x => {
      const p = Carrito.PLANES.find(p => p.i === x.id) || {}, ninos = (x.ninos || []).filter(k => k.n), qty = x.adultos + ninos.reduce((a, k) => a + k.n, 0);
      return {
        tourId: x.id, tourName: x.n + (x.opcion ? ', ' + x.opcion : ''), schedule: x.hora || p.h || 'Por confirmar', checkIn: 'Por confirmar', meetingPoint: p.l || 'Por confirmar',
        description: [x.adultos + (x.adultos === 1 ? ' adulto' : ' adultos'), ...ninos.map(k => k.n + ' de ' + k.k)].join(', ') + (x.confirmar ? '. Falta confirmar parte del valor' : ''),
        date: x.fecha || 'Por definir', qty, unitPrice: p.p || 0, subtotal: x.total || 0
      };
    });
    const total = v.reduce((a, x) => a + (x.total || 0), 0), abono = v.reduce((a, x) => a + (x.abono || 0), 0);
    return {
      tourId: tours[0].tourId, tourName: tours.map(t => t.tourName).join(' + '), tourSchedule: tours[0].schedule, tours,
      clientName: form.nom.value.trim() || 'Sin nombre', clientDoc: '', clientPhone: form.tel.value.trim(), clientEmail: '', hotel: form.hot.value.trim(),
      tourDate: tours[0].date, qty: tours.reduce((a, t) => a + t.qty, 0), unitPrice: tours[0].unitPrice, subtotal: total, surcharge: 0, surchargePercent: 0, total,
      notes: tours.map((t, i) => t.tourName + ' (' + LUGAR[v[i].c] + '), ' + t.date + ': ' + t.description).join(' | ') + (total ? ' | Quiere pagar ' + (g.t ? 'todo: ' + cop(total) : 'el abono: ' + cop(abono)) : ''),
      status: 'pendiente', origen: 'web'
    };
  };

  dlg.addEventListener('click', e => {
    const wa = e.target.closest('a[data-wa]'), bold = !wa && e.target.closest('[data-bold] a');
    if (!wa && !bold) return;
    try {
      const r = reserva(); if (!r) return;
      const huella = JSON.stringify(r), nuevo = huella !== ultimo.huella;
      if (nuevo) ultimo = { huella, code: codigo() };
      if (wa) { const u = new URL(wa.href), t = u.searchParams.get('text'); if (!t.includes(ultimo.code)) wa.href = u.origin + u.pathname + '?text=' + encodeURIComponent(t.replace(/\nReserva: TB-\w+$/, '') + '\nReserva: ' + ultimo.code); }
      if (!nuevo) return;
      const actual = ultimo;
      fetch(cfg.databaseURL + '/reservas_web/' + actual.code + '.json', {
        method: 'PUT', keepalive: true, headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...r, code: actual.code, payMethod: bold ? 'bold' : 'por definir', createdAt: new Date().toISOString() })
      }).then(x => { if (!x.ok) throw new Error(x.status); }).catch(err => { actual.huella = ''; console.warn('La reserva no llegó al panel:', err.message); });
    } catch (err) { console.warn('La reserva no llegó al panel:', err.message); }
  }, true);
})();
