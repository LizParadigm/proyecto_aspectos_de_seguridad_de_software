# Documento de Diseño — Fase 1

## Simulación controlada de phishing bancario (banco ficticio "VVBA")

> **Carácter del documento:** Entregable académico con fines **estrictamente educativos**, para ejecución en un **laboratorio aislado** (máquinas virtuales sin red externa). Se rige por la *Carta Compromiso de Ética, Confidencialidad y Uso Exclusivamente Académico*.

| Campo | Dato |
|---|---|
| Universidad | Universidad Veracruzana — Facultad de Negocios y Tecnologías |
| Experiencia educativa | Aspectos de seguridad para el desarrollo de software |
| Docente | Oscar Pulido Prieto |
| Estudiante | Elias Jesus Rendon Calvario — zs25023633 |
| Fase | 1 — Análisis y diseño |

---

## 1. Introducción y objetivo

El phishing es una técnica de **ingeniería social** en la que un atacante suplanta la identidad de una entidad de confianza (en este caso, un banco) para inducir a la víctima a entregar voluntariamente sus credenciales. Este proyecto diseña y simula —en un entorno aislado y con datos ficticios— una plataforma que imita el portal de acceso de un banco inventado, **VVBA**, replicando el diseño del portal real de BBVA México únicamente como **referencia visual**.

El objetivo de esta Fase 1 es dejar documentado, antes de programar:
1. Los **disparadores psicológicos** que explotaría el ataque.
2. El **flujo completo** del ataque y de los datos.
3. La **arquitectura** del laboratorio y el **esquema de la base de datos**.
4. La **justificación tecnológica** del stack.

---

## 2. Análisis de ingeniería social

El phishing no explota una falla del software, sino del **factor humano**. El sitio VVBA está diseñado para activar los siguientes disparadores psicológicos:

| Disparador | Cómo se explota en el ataque | Dónde se refleja en el diseño |
|---|---|---|
| **Autoridad** | La víctima obedece a una institución percibida como legítima (su banco). | Logotipo, colores azul corporativo, tipografía y textos idénticos a los de un banco real; dominio y copyright "oficiales". |
| **Confianza / familiaridad** | Un entorno que se ve exactamente como el habitual baja las defensas. | Réplica fiel de las dos pantallas; aviso "Estás en un entorno con seguridad VVBA". |
| **Urgencia** | La prisa reduce la verificación racional. | Mensaje de "Error con los servidores, intente de nuevo" que empuja a reintentar de inmediato. |
| **Miedo / pérdida** | El temor a perder el acceso a la cuenta motiva la acción. | Flujo que simula un acceso bancario normal; el "error" sugiere un problema con la cuenta. |
| **Prueba social / normalidad** | Enlaces y textos secundarios reales hacen el sitio indistinguible del legítimo. | Enlaces funcionales (Aviso legal, Registro, Avisos de privacidad…) que llevan a las URLs reales. |

> **Conclusión de análisis:** la eficacia del phishing bancario depende sobre todo de la **fidelidad visual** y de la **coherencia del flujo**, no de la sofisticación técnica. Esto justifica por qué la mitigación (Fase 3) debe centrarse en el usuario (concienciación) y en controles que no dependan solo de que la víctima "no caiga" (MFA, verificación de dominio).

---

## 3. Flujo completo del ataque y de los datos

```mermaid
flowchart TD
    A["Correo / mensaje señuelo<br/>(enlace al sitio VVBA)"] --> B["Pantalla 1 — Acceso VVBA<br/>Captura: Número de Tarjeta"]
    B -->|POST| C[("BD local MySQL<br/>INSERT captura")]
    B --> D["Pantalla 2 — VVBA<br/>Tarjeta enmascarada + Contraseña"]
    D -->|POST| E[("BD local MySQL<br/>UPDATE captura")]
    D --> F["Mensaje: 'Error con los servidores,<br/>intente de nuevo'"]
    F --> G["Redirección FUNCIONAL<br/>a la URL real de acceso"]
    B -. clic en enlaces .-> H["URLs reales<br/>(Aviso legal, Registro, etc.)"]
    D -. clic en enlaces .-> H
```

**Secuencia:**
1. **Señuelo:** en un escenario real, un correo/mensaje contendría el enlace. *En el laboratorio no se envía a nadie*; el enlace se documenta y la demo se abre manualmente dentro de la VM.
2. **Pantalla 1 (Acceso):** se captura el *número de tarjeta* (dato de prueba) y se guarda en la BD local.
3. **Pantalla 2 (Contraseña):** el número de tarjeta se muestra **enmascarado** (`**********` + últimos 4 dígitos visibles) y se captura la *contraseña* (dato de prueba), que se guarda en la BD local.
4. **Error + redirección:** se muestra "Error con los servidores, intente de nuevo" y se redirige de forma **funcional** a la pantalla de acceso real; así la víctima simulada creería que fue un fallo temporal.
5. **Enlaces secundarios funcionales:** Registrarte, Aviso legal, Mapa del sitio, Avisos de privacidad, ¿Olvidaste tu contraseña?, etc. abren las **URLs reales**, tal como el sitio original.

> **Aislamiento:** la captura y el almacenamiento ocurren **100% en local** dentro de la VM. La redirección funcional solo abre páginas públicas reales en el navegador y **nunca transmite** los datos capturados.

---

## 4. Arquitectura del laboratorio

```
┌──────────────────────── VM aislada (VirtualBox, red Host-Only / sin NIC) ─────────────────────────┐
│                                                                                                    │
│   [ Navegador ]                                                                                     │
│        │  HTTP localhost                                                                            │
│        v                                                                                            │
│   [ Servidor Node.js (Express) ]  ── sirve las 2 pantallas (HTML/CSS/JS)                            │
│        │                                                                                            │
│        ├─ POST /captura-tarjeta   ─► inserta número de tarjeta (dummy) ─┐                           │
│        ├─ POST /captura-password  ─► actualiza contraseña (dummy)       │                           │
│        │                                                                 v                          │
│        │                                                        [ MySQL local: tabla capturas ]     │
│        │                                                                 ^                          │
│   [ Scripts Python ]  ── sembrado de datos de prueba, consultas y reportes ─┘                       │
│                                                                                                    │
└────────────────────────────────────────────────────────────────────────────────────────────────┘
      (la redirección funcional sale al navegador → URLs públicas reales; no transporta datos)
```

**Componentes:**
- **Frontend:** HTML5 + CSS3 + JavaScript. Reproduce fielmente el diseño de BBVA con marca **VVBA**.
- **Backend servidor (Node.js + Express):** sirve las páginas, recibe los `POST` de los formularios, aplica el enmascarado y persiste en MySQL.
- **Backend soporte (Python):** scripts de sembrado de *dummy data*, consultas sobre las capturas y generación de datos/estadísticas para el reporte de riesgos (Fase 3).
- **Base de datos (MySQL):** almacena las capturas de prueba.
- **Entorno (VirtualBox):** VM sin acceso a red externa para la captura.

---

## 5. Diseño de las pantallas

### Pantalla 1 — Acceso (`novo_access.jsp` de referencia)
- Encabezado blanco con logotipo **VVBA** (azul) y enlace "Ir a VVBA México" (→ URL real de referencia).
- Aviso con candado: "Estás en un entorno con seguridad VVBA".
- Tarjeta central: título **"¡Bienvenido!"**, campo **"Número de Tarjeta"** (máx. 16, icono de ojo), botón **Continuar** y enlace **Registrarte**.
- Columna lateral: aviso "Cuida tus datos y la seguridad de tu equipo" + "Más información".
- Pie azul: Aviso legal · Mapa del sitio · Avisos de privacidad · tarifario + copyright.

### Pantalla 2 — Contraseña (`Home` servlet de referencia)
- Fondo blanco, título **"¡Bienvenido!"** centrado.
- Campo **"Número de Tarjeta"** mostrando el valor **enmascarado** (`**********9698`).
- Campo **"Contraseña"**.
- Enlace **¿Olvidaste tu contraseña?** (→ en VVBA muestra el "error" y redirige) y botón **Continuar**.

> El CSS original (`styles_novo.css`) no se incluyó en los insumos; se reconstruirá a partir de los screenshots y del HTML extraído.

---

## 6. Esquema de la base de datos

**Tabla `capturas`** (SQL / MySQL)

```sql
CREATE DATABASE IF NOT EXISTS vvba_lab CHARACTER SET utf8mb4;
USE vvba_lab;

CREATE TABLE capturas (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    numero_tarjeta VARCHAR(16)  NOT NULL,          -- dato de prueba (valor completo)
    contrasena     VARCHAR(255) DEFAULT NULL,      -- dato de prueba (capturado en pantalla 2)
    fecha_hora     DATETIME     DEFAULT CURRENT_TIMESTAMP,
    ip_origen      VARCHAR(45)  DEFAULT NULL,       -- siempre IP local de la VM
    user_agent     VARCHAR(255) DEFAULT NULL
) ENGINE=InnoDB;
```

| Campo | Tipo | Descripción |
|---|---|---|
| `id` | INT, PK, AUTO_INCREMENT | Identificador del registro |
| `numero_tarjeta` | VARCHAR(16) | Capturado en pantalla 1 (completo). En pantalla 2 se muestra enmascarado: `**********` + últimos 4 dígitos. |
| `contrasena` | VARCHAR(255) | Capturada en pantalla 2 |
| `fecha_hora` | DATETIME | Momento de la captura |
| `ip_origen` | VARCHAR(45) | IP dentro de la VM (local) |
| `user_agent` | VARCHAR(255) | Navegador usado en la demo |

> **Solo datos ficticios (dummy data).** La BD se siembra con tarjetas y contraseñas inventadas para la demostración; nunca se usan datos reales.

---

## 7. Justificación del stack tecnológico

| Capa | Tecnología | Justificación |
|---|---|---|
| Frontend | HTML5 / CSS3 / JavaScript | Único stack que permite reproducir con fidelidad la interfaz; el HTML real ya se extrajo como base. |
| Backend servidor | Node.js + Express | Ligero y rápido de montar; manejo directo de rutas `POST` para los formularios y del enmascarado; corre offline en la VM. |
| Backend soporte | Python | Scripts de sembrado de *dummy data*, consultas y análisis estadístico de las capturas para el reporte de riesgos. |
| Base de datos | MySQL | Modelo relacional claro para la tabla de capturas; accesible desde Node.js y Python; estándar y bien documentado. |
| Entorno | VirtualBox (VM aislada) | Aislamiento por máquina virtual sin red externa, como exige la actividad. |

> Tecnologías detectadas en el sitio real (vía Wappalyzer, solo informativo, **no se replican**): Akamai Bot Manager, Font Awesome, Java, CDN Akamai.

---

## 8. Ética y aislamiento (resumen)

- ✅ Banco **ficticio** (VVBA); BBVA solo como referencia visual.
- ✅ Captura y almacenamiento **100% locales** en la VM aislada.
- ✅ **Solo datos de prueba**; jamás credenciales ni datos reales.
- ✅ **Sin despliegue** en internet ni servidores públicos.
- ✅ **Sin malware**: el proyecto se limita a la captura de datos.
- ✅ **Sin envío** de correos/mensajes a personas reales.
- ✅ La redirección funcional solo abre páginas públicas; **no transmite** datos capturados.

> Incumplir la parte ética implica la **reprobación automática** de la experiencia educativa (según la rúbrica y la carta compromiso).

---

## 9. Entregables de la Fase 1

1. Este **documento de diseño** (`contenido/documentacion/documento-de-diseno.md`).
2. La **carta compromiso entregable** rellenada (`contenido/documentacion/carta compromiso - entregable.docx`).

**Siguiente fase (2):** construcción del sitio VVBA (Node.js + Python + MySQL) en `contenido/proyecto`, dentro de la VM aislada.
