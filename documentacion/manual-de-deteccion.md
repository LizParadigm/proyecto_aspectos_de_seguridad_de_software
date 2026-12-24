# Manual de detección de phishing bancario

## Cómo reconocer que un portal de banco es falso (caso VVBA)

> **Carácter del documento:** Entregable académico de la **Fase 3 — Mitigación y concienciación**, con fines **estrictamente educativos**. Forma parte de la simulación controlada del banco **ficticio "VVBA"** (diseño inspirado en BBVA México solo como referencia visual), ejecutada en aislamiento local y regida por la *Carta Compromiso de Ética, Confidencialidad y Uso Exclusivamente Académico*.

| Campo | Dato |
|---|---|
| Universidad | Universidad Veracruzana — Facultad de Negocios y Tecnologías |
| Experiencia educativa | Aspectos de seguridad para el desarrollo de software |
| Docente | Oscar Pulido Prieto |
| Estudiante | Elias Jesus Rendon Calvario — zs25023633 |
| Fase | 3 — Mitigación y concienciación |
| Entregable | Manual de detección (guía técnica/visual) |

---

## 1. Propósito y alcance

Este manual enseña a **identificar que un sitio que pide credenciales bancarias es una suplantación (phishing)**, usando como caso de estudio el portal falso **VVBA** construido en las fases 1 y 2. El objetivo es que tanto un usuario técnico como uno no técnico puedan aplicar una **rutina de verificación** antes de escribir su número de tarjeta o su contraseña.

Se cubren cuatro frentes de detección:

1. **Análisis de la URL** (la pista más fiable).
2. **HTTPS y certificados** (qué garantiza y qué *no* garantiza el candado).
3. **Errores de redacción y de diseño**.
4. **Dominios apócrifos** y otras señales de contexto (cómo se llega al sitio, comportamiento tras "enviar").

> **Idea central:** el phishing bancario no rompe el software del banco; engaña a la **persona**. Por eso la defensa más barata y efectiva es una **lista de verificación** aplicada con disciplina, reforzada por los controles técnicos de la Fase 3 (MFA, verificación de dominio, gestor de contraseñas).

---

## 2. La regla de oro: mirar la URL antes de teclear

La apariencia se puede copiar al 100 %; la **dirección real** no. Un atacante puede clonar logotipo, colores, tipografía y textos, pero **no puede** servir su página desde el dominio oficial del banco. Por eso la barra de direcciones es el indicador más confiable.

### 2.1 Cómo leer una URL correctamente

El dominio que importa es el que está **inmediatamente antes de la primera barra `/`**, leído de derecha a izquierda:

```
https://portal.bbva.mx/informes/novo_access.jsp
         └─────┬─────┘ └──────────┬────────────┘
         dominio real          ruta (no importa para la identidad)
```

- El **dominio base** es `bbva.mx`. El `portal.` que lo precede es un **subdominio** legítimo que el propio banco controla.
- Todo lo que viene **después de la primera `/`** (`/informes/novo_access.jsp`) es solo la ruta interna; **no cambia** quién es el dueño del sitio.

### 2.2 Trucos que usan los atacantes en la URL

| Técnica | Ejemplo (ficticio, ilustrativo) | Por qué engaña | Cómo detectarlo |
|---|---|---|---|
| **Subdominio señuelo** | `bbva.mx.seguridad-login.com` | El ojo ve "bbva.mx" al principio. | El dominio real es el del final: `seguridad-login.com`, **no** bbva.mx. Lee de derecha a izquierda. |
| **Typosquatting** | `bbwa.mx`, `bbva-mx.com`, `bbva.com.mx.co` | Una letra cambiada o un `.algo` extra que casi no se nota. | Compara carácter por carácter con el dominio oficial que ya conoces. |
| **Guiones y palabras tranquilizadoras** | `bbva-acceso-seguro.com`, `banca-bbva.net` | "seguro", "acceso", "banca" dan falsa confianza. | El banco real no necesita esas palabras en el dominio. |
| **Homoglifos (IDN)** | `bbvа.mx` con una `а` cirílica | El carácter se ve igual pero es otro. | Desconfía si copiaste/pegaste el enlace; escribe tú la dirección. |
| **Acortadores** | `bit.ly/xxxx`, `cutt.ly/xxxx` | Ocultan el destino real. | Nunca metas credenciales llegando desde un acortador; pasa el cursor para ver el destino. |
| **IP cruda o `localhost`** | `http://127.0.0.1:3000`, `http://192.168.x.x` | Es un servidor local o de laboratorio, no el banco. | Un banco **jamás** se sirve desde una IP numérica. |

> **En nuestro laboratorio VVBA:** la simulación se sirve desde `http://127.0.0.1:3000` (aislamiento local). Esa dirección —una **IP local** y **sin HTTPS**— es por sí sola una delación total: ningún banco real opera así de cara al cliente.

### 2.3 Rutina de verificación de URL (3 pasos)

1. **Localiza el dominio base** (lo que está justo antes de la primera `/`, leyendo de derecha a izquierda).
2. **Compáralo con el oficial** que ya conoces o que escribes tú mismo. Debe coincidir **exactamente**.
3. Ante la mínima duda, **no teclees nada**: abre una pestaña nueva y escribe tú la dirección del banco, o entra desde la app oficial.

---

## 3. HTTPS y certificados: qué garantizan y qué no

### 3.1 El candado NO significa "sitio legítimo"

Un error muy extendido es creer que el **candado 🔒** (HTTPS) garantiza que el sitio es del banco. **No es así.** El candado solo indica que la conexión está **cifrada** entre el navegador y ese servidor; **no** dice **quién** es el dueño del servidor.

Hoy cualquiera obtiene un certificado TLS gratuito (p. ej. Let's Encrypt) en minutos. Por eso **la mayoría de los sitios de phishing también usan HTTPS** y muestran candado. El candado protege *el transporte*, no *la identidad*.

| El candado SÍ garantiza | El candado NO garantiza |
|---|---|
| Que el tráfico va cifrado (nadie lo lee en el camino). | Que el sitio pertenezca al banco. |
| Que nadie modificó la página en tránsito. | Que la persona detrás sea honesta. |
| Que el certificado corresponde a **ese dominio**. | Que **ese dominio** sea el correcto. |

### 3.2 Cómo inspeccionar el certificado (usuario técnico)

1. Haz clic en el **candado** → "La conexión es segura" → "El certificado es válido" (o, en el navegador, candado → *Certificate*).
2. Revisa el campo **"Emitido para" (Subject / CN / SAN)**: debe ser el **dominio oficial** del banco. Si dice otro dominio, es phishing aunque el candado esté verde.
3. Revisa el **emisor (Issuer)** y la **validez (fechas)**. Un certificado recién emitido (horas o días) para un dominio parecido al del banco es muy sospechoso.
4. **Ausencia de HTTPS** (solo `http://`) en una página que pide tarjeta o contraseña = descártala de inmediato.

> **En VVBA:** el laboratorio corre en `http://` sobre `127.0.0.1`, es decir **sin certificado** y sin cifrado. En un phishing real, en cambio, lo normal es que **sí** haya candado; por eso insistimos: el candado **no** basta, hay que validar el **dominio**.

---

## 4. Errores de redacción y de diseño

Aunque el objetivo del atacante es una copia "indistinguible", casi siempre quedan grietas. Búscalas:

### 4.1 Lenguaje y textos
- **Faltas de ortografía o acentos**, espacios dobles, mayúsculas raras.
- **Traducciones torpes** o frases que "suenan a máquina".
- **Tono alarmista o de urgencia**: "Su cuenta será bloqueada", "verifique en 24 horas", "actividad sospechosa detectada".
- **Saludos genéricos** ("Estimado cliente") en lugar de tu nombre.
- Mezcla de marcas o textos legales incoherentes (copyright de otra empresa, año equivocado).

### 4.2 Diseño e interfaz
- Logotipo **pixelado**, desalineado o de proporción extraña.
- Enlaces del pie (Aviso legal, Mapa del sitio, Privacidad) que **no funcionan** o que **saltan a otro dominio**.
- Formularios que piden **más datos de los normales** (NIP, CVV, token y contraseña a la vez).
- Favicon ausente o genérico; ventanas emergentes inusuales.
- Campos que se comportan raro (p. ej. el campo acepta cualquier cosa sin validación real).

### 4.3 Comportamiento del flujo
- Mensajes de **"error de servidor, intente de nuevo"** justo después de enviar tus datos, seguidos de una **redirección** al sitio real. Es una **táctica deliberada**: hace creer que fue un fallo temporal para que la víctima no sospeche que ya entregó sus datos.
- Que tras "iniciar sesión" te manden a la **página pública** del banco en lugar de a tu cuenta.

> **En VVBA (señales deliberadamente reproducidas para el estudio):**
> - Tras enviar los datos aparece **"Error con los servidores, intente de nuevo"** y luego **redirige a la página real** de acceso. Reconocer este patrón "error → reintenta → te mando al sitio verdadero" es clave: es exactamente lo que haría un phishing real.
> - El número de tarjeta se muestra **enmascarado** (`**********9698`) en la segunda pantalla para imitar al original; la fidelidad visual **no** prueba legitimidad.
> - El sitio incluye un **banner de laboratorio** ("ENTORNO DE PRUEBA · NO ES UN SITIO REAL") y un pie que declara que VVBA es una **entidad ficticia**: son marcas de que es un ejercicio académico, no un banco.

---

## 5. Dominios apócrifos y señales de contexto

Un **dominio apócrifo** es uno falso que se hace pasar por el del banco. Más allá de la URL en sí, vigila **cómo llegaste** al sitio y **qué te pide**:

### 5.1 Cómo llegaste
- **Enlaces en correo, SMS o WhatsApp**: es el vector típico. Un banco **no** te pide iniciar sesión desde un enlace recibido. Entra siempre tú por la app o escribiendo la dirección.
- **Anuncios o resultados de búsqueda patrocinados**: pueden llevar a dominios apócrifos. Verifica la URL antes de hacer clic.
- **Códigos QR** en lugares públicos: pueden apuntar a un dominio falso.

### 5.2 Qué te pide
- Un banco legítimo **nunca** te pide por correo/SMS tu contraseña completa, NIP, CVV o el código de un token.
- Desconfía de cualquier página que exija **todos** tus datos "para verificar tu identidad".

### 5.3 El recurso oficial de referencia
BBVA (el banco real usado como referencia visual) publica una guía de **"sitios apócrifos"**: `https://www.bbva.mx/personas/centro-de-ayuda/consejos-de-seguridad/sitios-apocrifos.html`. Consultar la sección de seguridad del banco real es una buena práctica para conocer sus dominios oficiales y canales legítimos.

---

## 6. Lista de verificación rápida (para imprimir o memorizar)

Antes de escribir tu tarjeta o tu contraseña, confirma **todo** lo siguiente. Si algo falla, **detente**:

- [ ] **La URL** muestra el dominio oficial **exacto** del banco (leído de derecha a izquierda, justo antes de la primera `/`).
- [ ] **No** llegué por un enlace de correo, SMS, WhatsApp, anuncio o QR; entré yo por la app o escribiendo la dirección.
- [ ] Hay **HTTPS**, y al revisar el **certificado** el "Emitido para" coincide con el dominio oficial. *(Recuerda: el candado por sí solo no basta.)*
- [ ] **No** hay faltas de ortografía, urgencia exagerada ni saludos genéricos.
- [ ] El sitio **no** pide de golpe contraseña + NIP + CVV + token.
- [ ] **No** es una IP numérica (`192.168.x.x`, `127.0.0.1`) ni un acortador.
- [ ] Si tras enviar aparece un "error, reintenta" y me **redirige** al sitio real, sospecho que ya entregué mis datos y **cambio mi contraseña** y aviso al banco.

> **Si algo no cuadra:** cierra la página, no escribas nada, entra por el canal oficial del banco y, si ya tecleaste datos, **cambia tu contraseña de inmediato** y reporta al banco.

---

## 7. Relación con el resto de la Fase 3

Este manual es el primer entregable de la Fase 3. La detección depende de la **persona**, por lo que se complementa con:

- **Propuesta de defensa** (Paso 2): controles técnicos que reducen el daño **aunque** la persona caiga —MFA/2FA, DNS filtering, gestor de contraseñas, verificación de dominio.
- **Campaña de concienciación** (Paso 3): infografía y guion de video que llevan estas señales a un público **no técnico**.

> **Nota de ética:** todo ejemplo de este manual es ilustrativo y se enmarca en la simulación académica aislada VVBA. No se usan datos reales ni se promueve ninguna actividad ofensiva; el fin es **defensivo y formativo**.
