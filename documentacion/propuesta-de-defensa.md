# Propuesta de defensa contra el phishing bancario

## Controles técnicos que neutralizan o reducen el ataque (caso VVBA)

> **Carácter del documento:** Entregable académico de la **Fase 3 — Mitigación y concienciación**, con fines **estrictamente educativos**. Parte de la simulación controlada del banco **ficticio "VVBA"** (diseño inspirado en BBVA México solo como referencia visual), en aislamiento local y bajo la *Carta Compromiso de Ética, Confidencialidad y Uso Exclusivamente Académico*.

| Campo | Dato |
|---|---|
| Universidad | Universidad Veracruzana — Facultad de Negocios y Tecnologías |
| Experiencia educativa | Aspectos de seguridad para el desarrollo de software |
| Docente | Oscar Pulido Prieto |
| Estudiante | Elias Jesus Rendon Calvario — zs25023633 |
| Fase | 3 — Mitigación y concienciación |
| Entregable | Propuesta de defensa (solución técnica) |

---

## 1. Planteamiento: defensa en profundidad

El [Manual de detección](manual-de-deteccion.md) mostró que la detección depende de la **persona**. Pero una buena defensa **no debe suponer que el usuario siempre acertará**. La estrategia correcta es la **defensa en profundidad (capas)**: varios controles independientes, de modo que si uno falla (el usuario cae), otro **sigue protegiendo**.

Mapeamos cada control contra el momento del ataque VVBA que neutraliza:

```
   MOMENTO DEL ATAQUE                          CONTROL QUE LO NEUTRALIZA / MITIGA
┌──────────────────────────────┐
│ 1. Llega el señuelo (enlace)  │  ──►  DNS filtering (bloquea el dominio apócrifo)
├──────────────────────────────┤
│ 2. Usuario abre el sitio falso│  ──►  Gestor de contraseñas (no autollena en dominio falso)
│                               │       Verificación de dominio (el usuario/empresa confirma)
├──────────────────────────────┤
│ 3. Usuario teclea credenciales│  ──►  (aquí ya "cayó": las capas previas debieron frenarlo)
├──────────────────────────────┤
│ 4. Atacante usa las credenciales│ ──► MFA/2FA (la credencial robada NO basta para entrar)
└──────────────────────────────┘
```

> **Conclusión del mapa:** el **MFA/2FA** es la red de seguridad final —convierte en casi inútil la credencial robada—, pero las capas previas (DNS filtering, gestor de contraseñas, verificación de dominio) evitan que el usuario llegue siquiera a entregarla. Se proponen **las cuatro**.

---

## 2. Control 1 — Autenticación multifactor (MFA / 2FA)

### 2.1 Qué es
La **autenticación multifactor** exige **dos o más** pruebas de identidad de categorías distintas:
- **Algo que sabes** (contraseña, NIP).
- **Algo que tienes** (teléfono con app autenticadora, token físico, llave de seguridad).
- **Algo que eres** (huella, rostro).

### 2.2 Por qué neutraliza al phishing VVBA
En VVBA el atacante captura **número de tarjeta + contraseña**. Con MFA activo, **eso no basta**: al intentar entrar, el banco pide además el segundo factor (p. ej. un código de la app o la confirmación en el dispositivo del cliente), que el atacante **no tiene**. La credencial robada queda **devaluada**.

### 2.3 Tipos, de más débil a más fuerte

| Tipo | Cómo funciona | Resistencia al phishing |
|---|---|---|
| **SMS OTP** (código por mensaje) | El banco envía un código de un solo uso al móvil. | **Baja-media.** Mejora mucho sobre solo contraseña, pero es vulnerable a *SIM swapping* y a sitios que piden también el OTP en tiempo real. |
| **App TOTP** (Google/Microsoft Authenticator) | Código de 6 dígitos que cambia cada 30 s, generado en el dispositivo. | **Media-alta.** No viaja por SMS; sigue siendo *phishable* si el usuario teclea el código en el sitio falso. |
| **Push aprobación** (app del banco) | El banco manda una notificación "¿Fuiste tú?" al móvil. | **Alta** (cuidado con la *fatiga de notificaciones*: aprobar sin pensar). |
| **Llave de seguridad FIDO2 / passkeys** | Criptografía de clave pública ligada al **dominio**. | **La más alta: resistente al phishing.** La llave **se niega a autenticar** en un dominio que no sea el real, aunque el usuario quiera. |

### 2.4 Recomendación
- Para el usuario: activar MFA **siempre**, preferir **app autenticadora o passkey** sobre SMS.
- Para el banco/organización: ofrecer **FIDO2/passkeys** y **MFA resistente al phishing** como opción, y **obligar** MFA en operaciones sensibles.

---

## 3. Control 2 — Filtrado de DNS (DNS filtering)

### 3.1 Qué es
El **DNS** es la "agenda telefónica" de internet: traduce un nombre (`bbva.mx`) a una dirección IP. El **DNS filtering** usa un resolutor que **compara cada dominio solicitado contra listas de reputación** y **bloquea** los conocidos como maliciosos o de phishing **antes** de que el navegador los cargue.

### 3.2 Por qué mitiga al phishing VVBA
Ataca el **primer eslabón**: cuando la víctima hace clic en el enlace señuelo hacia el dominio apócrifo, el resolutor con filtrado **no resuelve** ese dominio y muestra una página de bloqueo. El usuario **nunca ve** el sitio falso. Es especialmente efectivo contra campañas ya catalogadas.

### 3.3 Cómo se implementa

| Nivel | Opciones | Nota |
|---|---|---|
| **Usuario doméstico** | DNS protector (p. ej. resolutores con filtrado de amenazas), DNS over HTTPS en el navegador. | Fácil de activar; protege todo el equipo/red. |
| **Hogar/red** | Filtrado a nivel de router o un resolutor con bloqueo de dominios maliciosos. | Protege todos los dispositivos de la casa. |
| **Empresa** | **Secure Web Gateway / Protective DNS** corporativo, con *feeds* de amenazas y políticas por categoría. | Registra y bloquea; integra con el SOC. |

### 3.4 Límites
- Solo bloquea lo que ya está en listas: un dominio **recién creado** (horas) puede no estar catalogado todavía. Por eso **no** sustituye al MFA ni a la concienciación; **suma**.

---

## 4. Control 3 — Gestor de contraseñas

### 4.1 Qué es
Un **gestor de contraseñas** almacena cifradas las credenciales y las **autocompleta** en los sitios. Cada credencial queda **asociada al dominio exacto** donde se creó.

### 4.2 Por qué ayuda contra VVBA (detección "silenciosa")
Es una defensa elegante y a menudo subestimada: el gestor **solo autollena** si el dominio de la página **coincide exactamente** con el guardado. En el sitio falso VVBA (dominio apócrifo o `127.0.0.1`), el gestor **no ofrecerá** la credencial de BBVA. Esa **ausencia de autocompletado** es una **alerta automática**: "esta no es la página donde guardé mi acceso". El usuario no tiene que inspeccionar la URL a mano; la máquina ya lo hizo por él.

Ventajas adicionales:
- Fomenta contraseñas **largas, únicas y aleatorias** (si una se filtra, no compromete otras cuentas).
- Reduce la reutilización de contraseñas, principal multiplicador del daño.
- Muchos gestores integran **passkeys** (ver §2.3), reforzando el MFA resistente al phishing.

### 4.3 Recomendación
Usar un gestor reputado (de navegador o dedicado), con una **contraseña maestra fuerte** protegida a su vez con MFA, y **confiar en la señal**: si el gestor no autollena en el sitio del banco, **detente y verifica**.

---

## 5. Control 4 — Verificación de dominio

La "verificación de dominio" abarca controles que aseguran que **el dominio es realmente el del banco**, tanto del lado del usuario como del lado de la organización.

### 5.1 Del lado del usuario
- **Marcadores / app oficial:** guardar el acceso del banco en Favoritos y entrar **siempre** desde ahí o desde la app, **nunca** desde enlaces recibidos.
- **Escribir la dirección a mano** en vez de hacer clic.
- **Revisar el certificado** ("Emitido para" = dominio oficial), como en el Manual de detección §3.

### 5.2 Del lado del banco / organización
Controles que dificultan la suplantación y el uso del correo del banco como señuelo:

| Control | Qué hace | Efecto anti-phishing |
|---|---|---|
| **SPF, DKIM y DMARC** (correo) | Autentican que un correo "de @bbva.mx" fue enviado realmente por el banco. | Impiden que el atacante envíe señuelos **falsificando** el dominio del banco; con DMARC en *reject*, esos correos se rechazan. |
| **Registro/monitoreo de dominios parecidos** | El banco registra variantes (typosquatting) y vigila dominios apócrifos. | Reduce el terreno disponible para el atacante y acelera los *takedowns*. |
| **Certificados y HSTS** | Fuerzan HTTPS y ligan el navegador al dominio real. | Dificultan ataques de intermediario y degradación a HTTP. |
| **Educación del cliente** | El banco publica sus dominios oficiales y canales (p. ej. su guía de "sitios apócrifos"). | Da al usuario una referencia verificable. |

> En el caso de referencia, BBVA publica su guía de sitios apócrifos: `https://www.bbva.mx/personas/centro-de-ayuda/consejos-de-seguridad/sitios-apocrifos.html`.

---

## 6. Tabla resumen: control vs. ataque

| Control | Momento que ataca | Si el usuario ya cayó, ¿sigue protegiendo? | Fortaleza principal |
|---|---|---|---|
| **MFA / 2FA** | Uso de la credencial robada | **Sí** (red de seguridad final) | Devalúa la credencial robada; passkeys = resistente al phishing |
| **DNS filtering** | Clic en el enlace señuelo | No (actúa antes) | Bloquea el dominio apócrifo antes de cargarlo |
| **Gestor de contraseñas** | Apertura del sitio falso | Parcial (avisa por no autollenar) | Detección automática del dominio + contraseñas únicas |
| **Verificación de dominio** | Señuelo y apertura | Parcial | SPF/DKIM/DMARC frenan el correo falso; el usuario confirma el dominio |

> **Mensaje para la organización y el usuario:** ninguna capa es suficiente por sí sola. La combinación **MFA (sobre todo passkeys) + DNS filtering + gestor de contraseñas + verificación de dominio + concienciación** reduce drásticamente tanto la probabilidad de caer como el daño si se cae.

---

## 7. Relación con el resto de la Fase 3

- **Manual de detección** (Paso 1): la capa humana; qué debe mirar la persona.
- **Esta propuesta de defensa** (Paso 2): las capas técnicas que protegen **aunque** la persona falle.
- **Campaña de concienciación** (Paso 3): lleva ambos a un público **no técnico** (infografía + guion de video).

> **Nota de ética:** esta propuesta es **defensiva**. Describe controles de protección estándar de la industria aplicados al caso académico VVBA; no contiene técnicas ofensivas ni datos reales.
