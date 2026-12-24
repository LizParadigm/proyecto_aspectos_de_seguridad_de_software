#!/usr/bin/env python3
"""
VVBA - Sembrado de datos de PRUEBA (dummy data) en la tabla `capturas`.
Proyecto academico. Uso exclusivamente educativo en laboratorio aislado.
TODOS los datos generados son FICTICIOS y aleatorios; no corresponden a
ninguna persona, tarjeta ni cuenta real.

Uso:
    python seed.py            # inserta 10 registros ficticios
    python seed.py 25         # inserta 25 registros ficticios
"""

import os
import sys
import random
import mysql.connector

DB = dict(
    host=os.environ.get("DB_HOST", "127.0.0.1"),
    port=int(os.environ.get("DB_PORT", 3306)),
    user=os.environ.get("DB_USER", "root"),
    password=os.environ.get("DB_PASSWORD", ""),
    database=os.environ.get("DB_NAME", "vvba_lab"),
)

# Contrasenas ficticias de ejemplo (claramente de prueba).
PASSWORDS_DEMO = [
    "Prueba123", "Demo2025!", "Lab_Vvba01", "Clave.Ficticia",
    "Test4567", "Usuario.Demo", "NoReal_000", "Academico22",
]


def tarjeta_ficticia() -> str:
    """Genera un numero de 16 digitos aleatorio (dato de prueba)."""
    return "".join(str(random.randint(0, 9)) for _ in range(16))


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    conn = mysql.connector.connect(**DB)
    cur = conn.cursor()
    for _ in range(n):
        cur.execute(
            "INSERT INTO capturas (numero_tarjeta, contrasena, ip_origen, user_agent) "
            "VALUES (%s, %s, %s, %s)",
            (tarjeta_ficticia(), random.choice(PASSWORDS_DEMO), "127.0.0.1", "seed-script"),
        )
    conn.commit()
    print(f"[VVBA] Insertados {n} registros FICTICIOS de prueba en `capturas`.")
    cur.close()
    conn.close()


if __name__ == "__main__":
    main()
