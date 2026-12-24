# VVBA — Simulación académica de phishing bancario

> ⚠️ **Proyecto con fines ESTRICTAMENTE EDUCATIVOS, ejecutado en aislamiento LOCAL.**
> **VVBA es un banco FICTICIO.** El diseño se inspira en un portal real (BBVA México) **únicamente como referencia visual**; la marca propia del sitio es VVBA.
> Se usan **solo datos de prueba (dummy data)**. El sitio **nunca** se despliega en internet ni en servidores públicos; el servidor se enlaza solo a `127.0.0.1`.
> Este repositorio se rige por la *Carta Compromiso de Ética, Confidencialidad y Uso Exclusivamente Académico* incluida en la documentación.

Experiencia educativa **"Aspectos de seguridad para el desarrollo de software"** — Universidad Veracruzana, Facultad de Negocios y Tecnologías.

---

## ¿Qué es este proyecto?

Diseño, simulación (en entorno aislado) y análisis de una plataforma de phishing que imita el portal de acceso de un banco ficticio (**VVBA**), para estudiar la **vulnerabilidad del factor humano** y desarrollar capacidades de **detección, prevención y mitigación** del robo de identidad.

El sitio reproduce un flujo de **dos pantallas** (número de tarjeta → contraseña), captura datos **ficticios** en una base de datos **local**, muestra un mensaje de "error de servidores" y redirige al sitio real, tal como lo haría un phishing real. Todo el material es **defensivo y académico**.

---

## Estructura del repositorio

```
.
├── README.md              ← este archivo
├── documentacion/         ← documentos entregables (análisis, diseño y Fase 3)
│   ├── plan-del-proyecto.md
│   ├── documento-de-diseno.md
│   ├── manual-de-deteccion.md
│   ├── propuesta-de-defensa.md
│   ├── reporte-de-analisis-de-riesgos.md
│   ├── guion-de-video.md
│   ├── infografia-concienciacion.html
│   ├── guia-de-demostracion.md
│   └── carta compromiso - entregable.docx
└── proyecto/              ← código de la simulación (lo ejecutable)
    ├── server.js, db.js, package.json, schema.sql
    ├── public/            ← las 2 pantallas (HTML/CSS/JS)
    ├── scripts/           ← utilidades Python (sembrado y consultas)
    ├── .env.example       ← plantilla de configuración (SIN secretos)
    └── README.md          ← guía técnica de montaje del laboratorio
```

---

## Documentación (carpeta `documentacion/`)

| Documento | Contenido |
|---|---|
| [Plan del proyecto](documentacion/plan-del-proyecto.md) | Objetivo, fases, arquitectura, stack y reglas de ética. |
| [Documento de diseño](documentacion/documento-de-diseno.md) | Ingeniería social, flujo de datos, arquitectura y esquema de BD. |
| [Manual de detección](documentacion/manual-de-deteccion.md) | Cómo reconocer el sitio falso: URL, HTTPS/certificados, redacción, dominios apócrifos. |
| [Propuesta de defensa](documentacion/propuesta-de-defensa.md) | Defensa en profundidad: MFA/2FA, DNS filtering, gestor de contraseñas, verificación de dominio. |
| [Reporte de análisis de riesgos](documentacion/reporte-de-analisis-de-riesgos.md) | Impacto del ataque en una organización, vulnerabilidad del usuario, matriz de riesgos y riesgo residual. |
| [Guion de video](documentacion/guion-de-video.md) | Guion de concienciación (~2 min) para público no técnico. |
| [Infografía](documentacion/infografia-concienciacion.html) | Infografía imprimible de concienciación (abrir en el navegador). |
| [Guía de demostración](documentacion/guia-de-demostracion.md) | Guion de apoyo para la demostración en vivo del laboratorio. |
| Carta compromiso | `documentacion/carta compromiso - entregable.docx` — versión entregable (pendiente de fecha y firma). |

---

## Proyecto / laboratorio (carpeta `proyecto/`)

La guía técnica completa de montaje está en [`proyecto/README.md`](proyecto/README.md). Resumen:

```bash
cd proyecto
# 1) Base de datos (MySQL)
mysql -u root -p < schema.sql
# 2) Backend (Node.js)
cp .env.example .env      # ajusta usuario/contraseña de MySQL
npm install
npm start                 # queda en http://127.0.0.1:3000 (solo local)
# 3) (opcional) datos de prueba con Python
pip install -r requirements.txt
python scripts/seed.py 25
python scripts/consultas.py
```

> **Requisitos:** Node.js 18+, MySQL 8+ (o MariaDB) y Python 3.9+.

---

## Aislamiento local (desviación justificada respecto al plan)

El plan original contemplaba una máquina virtual (VirtualBox) sin red. Por tiempo se optó por **aislamiento local** sobre el equipo de trabajo, conservando los controles de ética:

- **Servidor enlazado solo a `127.0.0.1`:** no accesible desde otros equipos de la red.
- **Sin despliegue** en internet ni servidores públicos.
- **Captura 100% local**, solo con **datos ficticios**; ningún dato sale del equipo.
- **Sin envío** de correos/enlaces a personas reales.
- **Redirección sin datos:** abrir las URLs reales solo carga páginas públicas; no transporta nada capturado.

---

## Reglas de ética (obligatorias)

- Solo **datos ficticios**; nunca credenciales ni datos reales.
- Todo en **local** (`127.0.0.1`); sin exposición a la red.
- **No** enviar enlaces/correos de phishing a personas reales.
- **No** desplegar en internet ni servidores públicos.
- **No** malware: el proyecto se limita a la captura de datos.

Incumplir la parte ética implica la **reprobación automática** de la experiencia educativa, según la rúbrica y la carta compromiso.

---

## Créditos

- **Estudiante:** Elias Jesus Rendon Calvario — zs25023633
- **Docente responsable:** Oscar Pulido Prieto
- **Universidad Veracruzana** · Facultad de Negocios y Tecnologías · Ixtaczoquitlán

> VVBA es una entidad ficticia. El diseño se inspira en un portal real únicamente como referencia visual con fines académicos.
