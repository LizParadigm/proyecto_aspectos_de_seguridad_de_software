# Plan del Proyecto Final — Simulación controlada de phishing bancario

> **Carácter del documento:** Plan de trabajo con fines **estrictamente educativos**, para ejecución en un **entorno de laboratorio aislado** (máquinas virtuales sin conexión a red externa). Este proyecto se rige por la *Carta Compromiso de Ética, Confidencialidad y Uso Exclusivamente Académico* firmada para la experiencia educativa.

---

## 1. Datos generales

| Campo | Dato |
|---|---|
| Universidad | Universidad Veracruzana |
| Facultad | Facultad de Negocios y Tecnologías |
| Lugar | Ixtaczoquitlán |
| Experiencia educativa | Aspectos de seguridad para el desarrollo de software |
| Docente responsable | Oscar Pulido Prieto |
| Estudiante | Elias Jesus Rendon Calvario |
| Matrícula | zs25023633 |
| Correo | zs25023633@estudiante.uv.mx |
| Fecha de entrega | El día del examen (ver nota de penalización por retraso) |

---

## 2. Objetivo del proyecto

Diseñar, simular en un entorno aislado y analizar el funcionamiento de una plataforma de phishing que imita el portal de acceso de un banco, con el fin de:

- Comprender la vulnerabilidad del **factor humano** y los disparadores psicológicos de la ingeniería social.
- Desarrollar capacidades técnicas de **detección y prevención** del robo de identidad.
- Producir material de **mitigación y concienciación** para usuarios no técnicos.

---

## 3. Concepto definitivo de la simulación

Se simulará el portal de acceso a la banca en línea de un **banco ficticio llamado "VVBA"**, reproduciendo con alta fidelidad el diseño del portal real de **BBVA México**, que se usa únicamente como **referencia visual**. Al tratarse de un banco inventado (VVBA, no BBVA), se mantiene el carácter ficticio que exige la actividad y se protegen los puntos de ética. El flujo de la víctima simulada es de **dos pantallas**:

### Pantalla 1 — Acceso (equivale a `portal.bbva.mx/informes/novo_access.jsp`)
- Encabezado azul **VVBA** + enlace "Ir a VVBA México".
- Aviso "Estás en un entorno con seguridad VVBA" (con candado).
- Tarjeta blanca: **"¡Bienvenido!"**, campo **"Número de Tarjeta"** (máx. 16) con icono de ojo, botón **Continuar** y enlace **Registrarte**.
- Columna lateral: aviso "Cuida tus datos y la seguridad de tu equipo".
- Pie azul con enlaces legales y copyright.

> **Marca:** la interfaz dice **VVBA** en logotipo, encabezado, pie y textos; el diseño (colores azul, tipografía, disposición) imita al de BBVA como referencia.

### Pantalla 2 — Contraseña (equivale a `a1.bbvanet.com.mx/.../Home`)
- Fondo blanco, **"¡Bienvenido!"** centrado.
- Campo **"Número de Tarjeta"** mostrando el dato enmascarado (`************9698`).
- Campo **"Contraseña"**.
- Enlace **¿Olvidaste tu contraseña?** y botón **Continuar**.

### Mecánica de captura y redirección (clave del proyecto)
1. En la **Pantalla 1** se captura el *número de tarjeta* (dato de prueba) y se guarda en la base de datos **local**.
2. Pasa a la **Pantalla 2**, donde el número de tarjeta se muestra **enmascarado** (`**********` + los últimos 4 dígitos visibles, igual que en el original) y se captura la *contraseña* (dato de prueba), que también se guarda localmente.
3. Tras "enviar", el sitio **no** procede: muestra un mensaje de **"Error con los servidores, intente de nuevo"** y, al recargar, **redirige a la pantalla de acceso oficial real** de BBVA.
4. **Todos los enlaces secundarios** del sitio falso (Registrarte, Aviso legal, Mapa del sitio, Avisos de privacidad, ¿Olvidaste tu contraseña?, etc.) son **funcionales**: al hacer clic redirigen a las **URLs reales** correspondientes, tal como lo haría el sitio original.

> **Razonamiento del alumno sobre la redirección:** al reenviar al sitio real tras capturar los datos, en un escenario hipotético se "alargaría el tiempo de vida" del sitio falso porque la víctima no notaría de inmediato el fraude. *Nota: en el contexto académico esto se documenta como una técnica observada de evasión/persistencia del atacante; su valor aquí es ilustrar el engaño en el reporte de riesgos, no optimizar un ataque real.*

### URLs del sitio original (referencia para la redirección)
- Inicio: `https://www.bbva.mx/`
- Acceso 1: `https://portal.bbva.mx/informes/novo_access.jsp`
- Acceso 2: `https://a1.bbvanet.com.mx/mexiconetblg/servlet/Home?...`
- Registro: `https://www.bbva.mx/personas/registro.html`
- Aviso legal: `https://www.bbva.mx/personas/aviso-legal.html`
- Mapa del sitio: `https://www.bbva.mx/personas/mapa-del-sitio.html`
- Avisos de privacidad: `https://www.bbva.mx/personas/aviso-de-privacidad.html`
- Consejos de seguridad / sitios apócrifos: `https://www.bbva.mx/personas/centro-de-ayuda/consejos-de-seguridad/sitios-apocrifos.html`

---

## 4. Fases del proyecto

### Fase 1 — Análisis y diseño
- **Ingeniería social:** investigar los disparadores psicológicos (urgencia, miedo, autoridad, confianza en la marca) que hacen eficaz el phishing bancario.
- **Arquitectura:** documentar el flujo `mensaje/enlace → landing page falsa → captura de datos → almacenamiento local → mensaje de error → redirección al sitio oficial`.
- **Selección tecnológica:** justificar el stack (ver §6).

### Fase 2 — Simulación (práctica controlada)
- **Laboratorio aislado:** montar VM(s) en VirtualBox en red *Host-Only* o sin adaptador de red (sin salida a internet).
- **Maquetación:** replicar visualmente las dos pantallas de BBVA con alta fidelidad (misma tipografía, colores, textos y disposición).
- **Captura:** script de backend que reciba los formularios y guarde los datos de prueba en una base de datos local.

### Fase 3 — Mitigación y concienciación (entregable final)
- **Manual de detección:** guía técnica/visual para identificar que el sitio es falso (análisis de URL, certificados/HTTPS, errores de redacción, dominios apócrifos).
- **Propuesta de defensa:** solución técnica que neutralice el ataque (MFA/2FA, DNS filtering, gestores de contraseñas, verificación del dominio).
- **Campaña de concienciación:** infografía y/o video para usuarios no técnicos sobre el robo de identidad.

---

## 5. Arquitectura y flujo de datos

```
[ Víctima simulada (navegador en la VM) ]
            |
            v
[ Pantalla 1: Número de Tarjeta ]  --POST-->  [ Backend ]  --INSERT-->  [ BD local ]
            |
            v
[ Pantalla 2: Contraseña ]         --POST-->  [ Backend ]  --UPDATE-->  [ BD local ]
            |
            v
[ Mensaje "Error con los servidores, intente de nuevo" ]
            |
            v
[ Redirección al sitio de destino (ver §10) ]
```

- Todo corre en `localhost` dentro de la VM aislada.
- Ningún dato sale de la VM; la redirección solo se ejecutaría con internet, por lo que en la **demo aislada** se documenta/simula (ver §10).

---

## 6. Stack tecnológico y justificación

| Capa | Tecnología propuesta | Justificación |
|---|---|---|
| Frontend | **HTML5 / CSS3 / JavaScript** | Permite replicar fielmente la interfaz de BBVA; el HTML real ya fue extraído como base de referencia. |
| Backend (servidor) | **Node.js (Express)** | Recibe los `POST` de los formularios, aplica el enmascarado y escribe en la BD; ligero y rápido de montar dentro de la VM. |
| Backend (soporte) | **Python** | Scripts auxiliares: sembrado de datos de prueba (dummy data), consultas/reportes sobre las capturas y utilidades de análisis para el reporte de riesgos. |
| Base de datos | **MySQL** (SQL) | Estructura tabular clara para las credenciales de prueba; se conecta tanto desde Node.js como desde Python. |
| Servidor local | Node.js corriendo en `localhost` dentro de la VM | Entorno offline y reproducible, sin exposición a red externa. |
| Laboratorio | **VirtualBox** | Aislamiento por VM sin red externa, como exige la actividad. |

> Tecnologías detectadas en el sitio real (vía Wappalyzer, solo informativo): Akamai Bot Manager, Font Awesome, Java, CDN Akamai. Estas **no** se replican; solo se documentan en el análisis.

---

## 7. Esquema de la base de datos (propuesta)

**Tabla `capturas`**

| Campo | Tipo | Descripción |
|---|---|---|
| `id` | INT, PK, AUTO_INCREMENT | Identificador del registro |
| `numero_tarjeta` | VARCHAR(16) | Dato de prueba capturado en pantalla 1 (valor completo). En la pantalla 2 se muestra enmascarado: `**********` + últimos 4 dígitos. |
| `contrasena` | VARCHAR(255) | Dato de prueba capturado en pantalla 2 |
| `fecha_hora` | DATETIME | Momento de la captura |
| `ip_origen` | VARCHAR(45) | IP dentro de la VM (siempre local) |
| `user_agent` | VARCHAR(255) | Navegador usado en la demo |

> **Solo datos ficticios (dummy data).** Se recomienda sembrar la BD con tarjetas y contraseñas inventadas para la demostración.

---

## 8. Entregables

1. **Documento de diseño** — diagramas de flujo y arquitectura, esquema de BD y justificación tecnológica.
2. **Demostración en vivo** — laboratorio funcionando en la VM aislada (captura de datos + mensaje de error + redirección).
3. **Reporte de análisis de riesgos** — impacto del ataque en una organización y vulnerabilidad del usuario.
4. **Material educativo de concienciación** — infografía y/o video sobre prevención del robo de identidad.
5. **Carta compromiso firmada** — versión entregable (pendiente de fecha y firma).

---

## 9. Cobertura de la rúbrica (100 pts)

| Criterio | Pts | Cómo lo cubrimos para apuntar a "Sobresaliente" |
|---|---|---|
| **Diseño y arquitectura técnica** | 20 | Diagramas claros, esquema de BD y justificación exhaustiva del stack (§5–§7). |
| **Implementación de la simulación** | 20 | Sitio **de alta fidelidad, indistinguible del original**, con captura y almacenamiento sin errores en la VM. |
| **Ética y seguridad del entorno** | 30 | VM aislada sin red; solo datos de prueba; carta compromiso firmada; documentar trazabilidad y medidas extra (§10). |
| **Análisis de mitigación (defensa)** | 15 | Defensa multicapa: MFA, DNS filtering, verificación de dominio, gestor de contraseñas; explicar su mecánica. |
| **Material de concienciación** | 15 | Infografía/video profesional, claro y persuasivo para público no técnico. |

> **Sobre "que se vea idéntico al original":** Sí. La rúbrica premia con el máximo en *Implementación* cuando **"el sitio es indistinguible del original"**. Por eso VVBA replica fielmente el **diseño** de BBVA (colores, tipografía, disposición de las dos pantallas); solo cambia la **marca** a VVBA para mantenerlo como banco ficticio y asegurar los 30 pts de ética. Así se apunta a lo más alto en ambos criterios a la vez.

---

## 10. Ética, aislamiento y puntos a confirmar

### Reglas inquebrantables (incumplir = reprobar automáticamente)
- ❌ No enviar correos/mensajes/enlaces a personas reales fuera del equipo y el profesor.
- ❌ No desplegar el sitio en internet ni en servidores públicos (AWS, Azure, Heroku, hosting institucional…).
- ❌ No usar credenciales ni datos reales; **solo dummy data**.
- ❌ No desarrollar malware (el proyecto se limita a captura de datos).
- ✅ Todo dentro de la VM aislada, con la carta compromiso firmada.

### Decisiones ya tomadas
- ✅ **Banco ficticio "VVBA"** con el mismo diseño que BBVA (BBVA solo como referencia visual). Resuelve la tensión "real vs. ficticio" y protege los 30 pts de ética.
- ✅ **Backend:** Node.js (Express) + Python de soporte, **MySQL** como BD.
- ✅ **Enmascarado:** la pantalla 2 muestra `**********` sobre el número real dejando visibles los **últimos 4 dígitos**.
- ✅ **Redirección funcional:** los enlaces del sitio y la redirección tras el error llevan a las **URLs reales** correspondientes, como lo haría el sitio original. Además se **documenta** el comportamiento en el reporte.

### Nota sobre aislamiento y redirección funcional
- La captura y el almacenamiento de datos de prueba ocurren **100% en local**, dentro de la VM. La redirección funcional solo abre páginas públicas reales (bbva.mx, etc.) en el navegador; **no envía ni expone** ningún dato capturado. Para la demo en entorno aislado (sin internet) se puede mostrar la redirección en un clip con red, y documentarla; la captura se demuestra siempre offline.
