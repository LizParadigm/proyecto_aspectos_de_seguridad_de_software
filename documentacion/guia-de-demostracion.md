# Guía de demostración en vivo

## Cómo presentar el laboratorio VVBA funcionando (captura + error + redirección)

> **Carácter del documento:** Guion de apoyo para el entregable *"Demostración en vivo"* de la actividad, con fines **estrictamente educativos**. El laboratorio es el del banco **ficticio "VVBA"**, en **aislamiento local** (servidor enlazado a `127.0.0.1`), con **solo datos ficticios**, bajo la *Carta Compromiso*.

| Campo | Dato |
|---|---|
| Universidad | Universidad Veracruzana — Facultad de Negocios y Tecnologías |
| Experiencia educativa | Aspectos de seguridad para el desarrollo de software |
| Docente | Oscar Pulido Prieto |
| Estudiante | Elias Jesus Rendon Calvario — zs25023633 |
| Entregable | Demostración en vivo (guion de apoyo) |

---

## 1. Objetivo de la demo

Mostrar, en un entorno **aislado**, que la plataforma VVBA **funciona de extremo a extremo**: captura el número de tarjeta y la contraseña (ficticios), los **almacena** en la base de datos local, muestra el **mensaje de error** y ejecuta la **redirección** al sitio real. Con esto se cubre el criterio *Implementación de la simulación* y se evidencia el *Rigor técnico* y el *Aislamiento y ética*.

---

## 2. Preparación (antes de presentar)

1. **MySQL en marcha** y base `vvba_lab` creada:
   ```bash
   mysql -u root -p < schema.sql
   ```
2. **Configuración local:**
   ```bash
   cp .env.example .env     # ajusta usuario/contraseña de MySQL
   npm install
   ```
3. **Levantar el servidor** (queda solo en local):
   ```bash
   npm start                # http://127.0.0.1:3000
   ```
4. (Opcional) **Sembrar datos ficticios** para mostrar consultas:
   ```bash
   pip install -r requirements.txt
   python scripts/seed.py 10
   ```
5. Abrir dos ventanas visibles: el **navegador** en `http://127.0.0.1:3000` y una **terminal** para las consultas.

> **Checklist previo:** servidor en `127.0.0.1`, internet disponible solo para mostrar la redirección, y **ningún dato real** a la vista.

---

## 3. Guion paso a paso (qué mostrar y qué decir)

### Paso 1 — Aislamiento (abrir la demo)
- **Muestra:** la barra de direcciones en `http://127.0.0.1:3000` y el **banner** "ENTORNO DE PRUEBA · NO ES UN SITIO REAL".
- **Di:** "Todo corre en local, enlazado a `127.0.0.1`; no es accesible desde la red y no hay despliegue público."

### Paso 2 — Pantalla 1: captura del número de tarjeta
- **Muestra:** escribe un número **ficticio** (p. ej. `4111 1111 1111 9698`). Señala el **enmascarado mientras se teclea**, el **icono de ojo** y el botón **limpiar**.
- **Di:** "El valor real se conserva internamente; la interfaz imita al portal original. Al continuar, el dato se envía al backend."

### Paso 3 — Almacenamiento en la base de datos
- **Muestra:** en la terminal, la captura recién guardada:
  ```bash
  python scripts/consultas.py
  ```
- **Di:** "El número se guardó en la tabla `capturas` de MySQL **local**. La consulta lo muestra **enmascarado**, dejando ver solo los últimos 4 dígitos."

### Paso 4 — Pantalla 2: contraseña con tarjeta enmascarada
- **Muestra:** la segunda pantalla con la tarjeta como `**********9698` y el campo de **contraseña**. Escribe una contraseña **ficticia**.
- **Di:** "Igual que el original, la tarjeta aparece enmascarada; ahora se captura la contraseña, que también se persiste en local."

### Paso 5 — Mensaje de error
- **Muestra:** tras enviar, el mensaje **"Error con los servidores, intente de nuevo"**.
- **Di:** "Esta es la táctica de persistencia: hacer creer que fue un fallo temporal para que la víctima no sospeche que ya entregó sus datos."

### Paso 6 — Redirección al sitio real
- **Muestra:** la **redirección** a la página de acceso real.
- **Di:** "El sitio falso reenvía al verdadero. Importante: la redirección **solo abre una página pública**; **no transporta** ningún dato capturado."

### Paso 7 — Enlaces secundarios funcionales
- **Muestra:** clic en "Aviso legal", "Registrarte" o el pie → abren las **URLs reales**.
- **Di:** "Los enlaces secundarios funcionan como en el original, lo que aumenta la credibilidad del engaño."

### Paso 8 — Cierre: de la amenaza a la defensa
- **Di:** "Con esto se ve por qué el phishing explota al usuario. La mitigación está en el [manual de detección](manual-de-deteccion.md), la [propuesta de defensa](propuesta-de-defensa.md) y la [campaña de concienciación](guion-de-video.md)."

---

## 4. Puntos de ética para recalcar durante la demo

- **Banco ficticio (VVBA):** la marca propia es VVBA; BBVA solo se usó como **referencia visual**.
- **Solo datos ficticios:** nunca se teclean ni almacenan datos reales.
- **Aislamiento local:** servidor en `127.0.0.1`, sin despliegue ni exposición a la red.
- **Sin envío a personas:** la demo se abre manualmente; no se mandó ningún enlace a nadie.
- **Sin malware:** el proyecto se limita a la captura de datos.

> Recuerda: fallar en la parte ética implica la **reprobación automática** de la experiencia educativa.

---

## 5. Plan B (si no hay internet o falla algo)

- **Sin internet:** la **captura** se demuestra igual (es 100% local). Para la **redirección**, explica el comportamiento y, si lo tienes, apóyate en las **capturas de pantalla** de verificación del proyecto.
- **Si MySQL no levanta:** muestra el `schema.sql` y el `server.js` para explicar el flujo, y usa las capturas de la verificación como evidencia de funcionamiento.
- **Si el puerto 3000 está ocupado:** cambia `PORT` en `.env` y reinicia.

---

> **Nota:** esta guía es material **de apoyo académico**; la demostración debe realizarse siempre en el entorno aislado y con datos ficticios.
