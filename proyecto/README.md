# VVBA — Simulación académica de phishing bancario

> ⚠️ **Uso EXCLUSIVAMENTE educativo, en un laboratorio AISLADO.**
> Banco **ficticio** (VVBA). Diseño inspirado en un portal real solo como referencia visual.
> Solo se usan **datos de prueba (dummy data)**. **No** desplegar en internet ni en servidores públicos.
> Proyecto de la experiencia educativa *Aspectos de seguridad para el desarrollo de software* — Universidad Veracruzana.

Este proyecto simula el portal de acceso de un banco ficticio para estudiar la **vulnerabilidad del factor humano** ante el phishing. Captura un número de tarjeta y una contraseña (ficticios) en dos pantallas, los guarda en una base de datos **local**, muestra un "error de servidores" y **redirige** a la página real, tal como lo haría un sitio de phishing real.

## Arquitectura

```
Navegador  ──►  Node.js/Express (sirve las 2 pantallas y recibe los POST)  ──►  MySQL (tabla capturas)
                                                                             ▲
                           Scripts Python (sembrado dummy data / consultas) ─┘
```

- **Frontend:** `public/` — HTML, CSS y JS (2 pantallas).
- **Backend:** `server.js` + `db.js` (Node.js/Express).
- **Base de datos:** `schema.sql` (MySQL, tabla `capturas`).
- **Soporte:** `scripts/seed.py` y `scripts/consultas.py` (Python).

## Requisitos (dentro de la VM aislada)

- Node.js 18+ y npm
- MySQL 8+ (o MariaDB) — p. ej. vía XAMPP
- Python 3.9+

## Montaje del laboratorio aislado

1. **Red de la VM:** en VirtualBox configura la máquina en **Red interna** o **Host-Only**, o sin adaptador de red, para que **no tenga salida a internet** durante la captura.
   > Nota: la redirección a las URLs reales solo funciona si hay internet. Para la demostración, la **captura** se muestra siempre offline; la **redirección** puede grabarse en un clip aparte con red, o documentarse.

2. **Base de datos:**
   ```bash
   mysql -u root -p < schema.sql
   ```

3. **Backend (Node.js):**
   ```bash
   cp .env.example .env     # ajusta usuario/contraseña de MySQL si hace falta
   npm install
   npm start
   ```
   El servidor queda en `http://127.0.0.1:3000`.

4. **Abrir la simulación:** en el navegador de la VM visita `http://127.0.0.1:3000`.

## Scripts de apoyo (Python)

```bash
pip install -r requirements.txt

python scripts/seed.py 25      # inserta 25 registros FICTICIOS de prueba
python scripts/consultas.py    # muestra el resumen de capturas (tarjeta enmascarada)
```

## Flujo de la simulación

1. **Pantalla 1** (`/`): captura el *Número de Tarjeta* → se guarda en `capturas`.
2. **Pantalla 2** (`/password.html`): muestra la tarjeta **enmascarada** (`**********` + últimos 4) y captura la *Contraseña* → se guarda en `capturas`.
3. Tras enviar: mensaje **"Error con los servidores, intente de nuevo"** y **redirección** a la página de acceso real.
4. Los enlaces secundarios (Aviso legal, Registro, etc.) abren las **URLs reales**.

## Base de datos — tabla `capturas`

| Campo | Tipo | Descripción |
|---|---|---|
| `id` | INT PK | Identificador |
| `numero_tarjeta` | VARCHAR(16) | Dato de prueba (completo) |
| `contrasena` | VARCHAR(255) | Dato de prueba |
| `fecha_hora` | DATETIME | Momento de la captura |
| `ip_origen` | VARCHAR(45) | IP local de la VM |
| `user_agent` | VARCHAR(255) | Navegador usado |

## Reglas de ética (obligatorias)

- Solo **datos ficticios**; nunca credenciales ni datos reales.
- Todo en **local**, dentro de la VM aislada.
- **No** enviar enlaces/correos a personas reales.
- **No** desplegar en internet ni servidores públicos.
- **No** malware: el proyecto se limita a la captura de datos.

Incumplir la parte ética implica la **reprobación automática** de la experiencia educativa.
