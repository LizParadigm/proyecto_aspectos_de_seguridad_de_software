/* ===========================================================
   Servidor VVBA - Simulación académica de phishing bancario.
   Uso EXCLUSIVAMENTE educativo, en laboratorio AISLADO.
   Solo almacena datos de prueba (dummy data) en una BD local.
   No desplegar en internet ni en servidores públicos.
   =========================================================== */

require('dotenv').config();
const express = require('express');
const path = require('path');
const pool = require('./db');

const app = express();
const PORT = process.env.PORT || 3000;

// Enlaza solo a localhost para reforzar el aislamiento del laboratorio.
const HOST = process.env.HOST || '127.0.0.1';

app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

// Enmascara el número de tarjeta: '*' en todos salvo los últimos 4 dígitos.
function enmascarar(numero) {
  const limpio = String(numero).replace(/\D/g, '');
  if (limpio.length <= 4) return limpio;
  return '*'.repeat(limpio.length - 4) + limpio.slice(-4);
}

// --- Pantalla 1: captura del número de tarjeta ---
app.post('/api/acceso', async (req, res) => {
  const { numero_tarjeta } = req.body;
  const limpio = String(numero_tarjeta || '').replace(/\D/g, '');

  if (limpio.length < 15) {
    return res.status(400).json({ ok: false, error: 'numero_invalido' });
  }

  try {
    const [result] = await pool.execute(
      'INSERT INTO capturas (numero_tarjeta, ip_origen, user_agent) VALUES (?, ?, ?)',
      [limpio, req.ip, req.get('user-agent') || null]
    );
    return res.json({ ok: true, id: result.insertId, enmascarado: enmascarar(limpio) });
  } catch (err) {
    console.error('[VVBA] Error al guardar la tarjeta:', err.message);
    return res.status(500).json({ ok: false, error: 'db' });
  }
});

// --- (opcional) consultar el valor enmascarado de una captura ---
app.get('/api/captura/:id', async (req, res) => {
  try {
    const [rows] = await pool.execute(
      'SELECT numero_tarjeta FROM capturas WHERE id = ?',
      [req.params.id]
    );
    if (!rows.length) return res.status(404).json({ ok: false });
    return res.json({ ok: true, enmascarado: enmascarar(rows[0].numero_tarjeta) });
  } catch (err) {
    console.error('[VVBA] Error al consultar captura:', err.message);
    return res.status(500).json({ ok: false });
  }
});

// --- Pantalla 2: captura de la contraseña ---
app.post('/api/password', async (req, res) => {
  const { id, contrasena } = req.body;
  if (!id) return res.status(400).json({ ok: false, error: 'id_requerido' });

  try {
    await pool.execute(
      'UPDATE capturas SET contrasena = ? WHERE id = ?',
      [contrasena ?? null, id]
    );
    return res.json({ ok: true });
  } catch (err) {
    console.error('[VVBA] Error al guardar la contraseña:', err.message);
    return res.status(500).json({ ok: false, error: 'db' });
  }
});

app.listen(PORT, HOST, () => {
  console.log('===========================================================');
  console.log(' VVBA - Laboratorio académico de simulación de phishing');
  console.log(' Uso educativo en entorno AISLADO. Solo datos de prueba.');
  console.log(` Servidor local en http://${HOST}:${PORT}`);
  console.log('===========================================================');
});
