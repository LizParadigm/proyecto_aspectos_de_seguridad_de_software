# Reporte de análisis de riesgos

## Impacto del phishing bancario en una organización y vulnerabilidad del usuario (caso VVBA)

> **Carácter del documento:** Entregable académico con fines **estrictamente educativos**. Analiza el escenario simulado por el laboratorio del banco **ficticio "VVBA"** (diseño inspirado en BBVA México solo como referencia visual), ejecutado en aislamiento local y bajo la *Carta Compromiso de Ética, Confidencialidad y Uso Exclusivamente Académico*. No se usan datos reales ni se promueve actividad ofensiva alguna.

| Campo | Dato |
|---|---|
| Universidad | Universidad Veracruzana — Facultad de Negocios y Tecnologías |
| Experiencia educativa | Aspectos de seguridad para el desarrollo de software |
| Docente | Oscar Pulido Prieto |
| Estudiante | Elias Jesus Rendon Calvario — zs25023633 |
| Entregable | Reporte de análisis de riesgos |

---

## 1. Objetivo y alcance

Este reporte responde al entregable *"Reporte de análisis de riesgos"* de la actividad: **explicar el impacto real que tendría este ataque en una organización y la vulnerabilidad del usuario**. A partir del ataque simulado en VVBA (suplantación del portal de acceso bancario con captura de número de tarjeta y contraseña), se identifican:

- Los **activos** en riesgo.
- La **vulnerabilidad del factor humano** que explota el ataque.
- Los **puntos débiles del ataque** (dónde se puede romper la cadena).
- El **impacto** para una organización (financiero, operativo, reputacional, legal y en cadena).
- Una **matriz de riesgos** cualitativa y el **riesgo residual** tras aplicar los controles de la [propuesta de defensa](propuesta-de-defensa.md).

> El análisis es **cualitativo** (probabilidad × impacto) por tratarse de un ejercicio académico sin datos de incidentes reales de la organización.

---

## 2. Metodología

Se usa una matriz cualitativa de **probabilidad × impacto**, con escalas de 1 a 5:

| Probabilidad | Significado | | Impacto | Significado |
|---|---|---|---|---|
| 1 Muy baja | Improbable | | 1 Insignificante | Sin efecto relevante |
| 2 Baja | Poco frecuente | | 2 Menor | Molestia, costo bajo |
| 3 Media | Ocurre a veces | | 3 Moderado | Pérdida apreciable |
| 4 Alta | Frecuente | | 4 Mayor | Daño grave |
| 5 Muy alta | Casi seguro | | 5 Crítico | Daño severo/irreversible |

**Nivel de riesgo = Probabilidad × Impacto** → Bajo (1–6), Medio (8–12), Alto (15–20), Crítico (25).

---

## 3. Activos en riesgo

| Activo | Descripción | Propietario típico |
|---|---|---|
| **Credenciales del usuario** | Número de tarjeta, contraseña, OTP. | Cliente / empleado |
| **Fondos y líneas de crédito** | Dinero en cuentas, transferencias, compras. | Cliente / organización |
| **Datos personales (PII)** | Información que permite fraude de identidad posterior. | Cliente |
| **Acceso a sistemas corporativos** | Si se reutiliza la contraseña, el atacante entra a correo/ERP/VPN. | Organización |
| **Reputación y confianza** | Imagen de la marca suplantada y de la organización víctima. | Organización |
| **Continuidad operativa** | Tiempo y recursos dedicados a responder al incidente. | Organización |

---

## 4. El escenario del ataque (resumen)

Cadena de ataque reproducida en VVBA:

```
Señuelo (correo/SMS con enlace)
      ─► Landing page falsa idéntica al banco
            ─► Pantalla 1: captura número de tarjeta
                  ─► Pantalla 2: captura contraseña (tarjeta enmascarada)
                        ─► "Error de servidores, intente de nuevo"
                              ─► Redirección al sitio REAL (la víctima no sospecha)
```

El valor del ataque **no** está en sofisticación técnica, sino en la **fidelidad visual** y en el **flujo creíble**: por eso explota a la persona, no al software del banco.

---

## 5. Vulnerabilidad del usuario (factor humano)

El ataque se apoya en disparadores psicológicos (ver [documento de diseño](documento-de-diseno.md) §2):

| Disparador | Por qué hace vulnerable al usuario |
|---|---|
| **Autoridad** | Obedece a "su banco"; no cuestiona una institución percibida como legítima. |
| **Confianza / familiaridad** | Un entorno idéntico al habitual baja las defensas. |
| **Urgencia y miedo** | El "error, reintenta" y el temor a perder la cuenta reducen la verificación racional. |
| **Hábito** | Teclear credenciales es automático; casi nadie revisa la URL antes. |
| **Sobrecarga / prisa** | En móvil y con poco tiempo, la barra de direcciones ni se mira. |

**Factores agravantes frecuentes:**
- **Reutilización de contraseñas:** una credencial robada abre varias cuentas.
- **Ausencia de MFA:** la contraseña sola basta para entrar.
- **Dispositivos personales** sin filtrado ni gestor de contraseñas.

---

## 6. Puntos débiles del ataque (dónde se rompe la cadena)

Identificar las debilidades del atacante es la base de la defensa (criterio *Capacidad de Análisis*). Cada eslabón es una oportunidad de corte:

| Eslabón del ataque | Debilidad del atacante | Control que la explota |
|---|---|---|
| **Señuelo (dominio apócrifo)** | Debe usar un dominio que **no** es el del banco. | DNS filtering; SPF/DKIM/DMARC frenan el correo falso. |
| **Landing page** | Su **URL** no puede ser la oficial; el gestor de contraseñas no autollena. | Verificación de dominio; gestor de contraseñas; educación. |
| **Captura de credenciales** | Solo obtiene lo que la víctima teclea. | Concienciación: la víctima no teclea si detecta la señal. |
| **Uso de la credencial** | La contraseña sola no basta si hay segundo factor. | **MFA/2FA**, en especial passkeys (resistentes al phishing). |
| **Persistencia (redirección)** | Depende de que la víctima **no** note el robo. | Monitoreo de accesos, alertas del banco, cambio de contraseña. |

> **Conclusión:** la cadena se puede romper en **varios** puntos. Por eso la defensa debe ser **multicapa** (ver [propuesta de defensa](propuesta-de-defensa.md)); el MFA es el corte más robusto porque **devalúa** la credencial aunque todo lo anterior falle.

---

## 7. Impacto en una organización

### 7.1 Financiero
- **Fraude directo:** transferencias, compras y retiros no autorizados.
- **Costos de respuesta:** investigación forense, reemisión de tarjetas, soporte, horas de TI/seguridad.
- **Reembolsos y sanciones:** devoluciones a clientes y posibles multas regulatorias.

### 7.2 Operativo
- **Interrupción:** bloqueo de cuentas comprometidas, restablecimiento masivo de contraseñas.
- **Movimiento lateral:** si se reutilizó la contraseña corporativa, el atacante accede a correo, VPN o ERP, y escala el incidente (incluido el riesgo de BEC —fraude del correo corporativo— y de ransomware por acceso inicial).

### 7.3 Reputacional
- **Pérdida de confianza** de clientes y socios.
- **Exposición mediática** y en redes si el incidente se difunde.
- Daño a la **marca suplantada** (en el caso de estudio, un banco), que debe emitir alertas de "sitios apócrifos".

### 7.4 Legal y regulatorio
- Obligaciones de **notificación** de brechas de datos personales a autoridades y afectados.
- Posibles **responsabilidades** por protección de datos (en México, la normativa de protección de datos personales; en entornos internacionales, marcos equivalentes).
- Incumplimiento de estándares del sector (p. ej. de medios de pago).

### 7.5 En cadena (terceros)
- Las credenciales robadas se **venden o reutilizan** (credential stuffing) contra otros servicios.
- Las cuentas comprometidas sirven para **nuevos señuelos** contra contactos de la víctima.

---

## 8. Matriz de riesgos (escenarios)

| # | Escenario de riesgo | Prob. | Impacto | Nivel | Mitigación principal |
|---|---|---|---|---|---|
| R1 | Usuario entrega credenciales en el sitio falso | 4 | 4 | **Alto (16)** | Concienciación + gestor de contraseñas + verificación de dominio |
| R2 | Atacante accede a la cuenta con la credencial robada | 4 | 5 | **Alto (20)** | **MFA/2FA** (passkeys) |
| R3 | Reutilización de contraseña → acceso a sistemas corporativos | 3 | 5 | **Alto (15)** | Contraseñas únicas (gestor) + MFA corporativo |
| R4 | Fraude financiero directo (transferencias/compras) | 3 | 4 | **Medio-Alto (12)** | MFA en operaciones + alertas y límites del banco |
| R5 | Fuga/difusión del incidente (daño reputacional) | 3 | 3 | **Medio (9)** | Plan de respuesta + comunicación + takedown del dominio |
| R6 | Reventa de credenciales / credential stuffing a terceros | 3 | 3 | **Medio (9)** | Rotación de credenciales + monitoreo de accesos |
| R7 | Incumplimiento regulatorio por mala gestión de la brecha | 2 | 4 | **Medio (8)** | Procedimiento de notificación + registro/trazabilidad |

> Los valores son **estimaciones académicas** para ilustrar el método; en un caso real se calibran con datos históricos de la organización.

---

## 9. Riesgo residual tras aplicar los controles

Aplicando la defensa multicapa de la [propuesta de defensa](propuesta-de-defensa.md), el riesgo **baja** sustancialmente:

| Escenario | Nivel inicial | Control aplicado | Nivel residual |
|---|---|---|---|
| R1 Entrega de credenciales | Alto (16) | DNS filtering + gestor + concienciación | **Medio (8)** |
| R2 Acceso con credencial robada | Alto (20) | MFA / passkeys | **Bajo (4)** |
| R3 Movimiento lateral corporativo | Alto (15) | Contraseñas únicas + MFA corporativo | **Bajo-Medio (6)** |
| R4 Fraude financiero | Medio-Alto (12) | MFA en operaciones + límites/alertas | **Bajo-Medio (6)** |

> **Lectura clave:** ningún control elimina el riesgo por completo (siempre hay **riesgo residual**), pero el **MFA resistente al phishing** convierte el escenario más peligroso (R2) en uno de bajo riesgo, porque la credencial robada deja de ser suficiente.

---

## 10. Conclusiones y recomendaciones

1. **El eslabón más débil es el usuario, no el software.** La inversión más rentable es combinar **concienciación** con controles que **no dependan** de que la persona acierte siempre.
2. **Priorizar el MFA (idealmente passkeys):** es el control con mayor reducción de riesgo frente al robo de credenciales.
3. **Defensa multicapa:** DNS filtering + gestor de contraseñas + verificación de dominio (SPF/DKIM/DMARC) cortan el ataque **antes** de que el usuario entregue datos.
4. **Preparar la respuesta a incidentes:** detección de accesos anómalos, procedimiento de notificación, rotación de credenciales y comunicación para limitar el daño reputacional y legal.
5. **Eliminar la reutilización de contraseñas**, principal multiplicador del impacto en cadena.

> **Nota de ética:** este reporte es **defensivo y académico**. Describe impactos y controles estándar de la industria aplicados al caso simulado VVBA; no contiene técnicas ofensivas, datos reales ni instrucciones para realizar ataques.
