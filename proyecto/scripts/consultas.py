#!/usr/bin/env python3
"""
VVBA - Consultas y resumen de las capturas (dummy data) para el reporte
de analisis de riesgos (Fase 3). Proyecto academico, laboratorio aislado.

Muestra el numero de tarjeta SIEMPRE enmascarado (ultimos 4 digitos),
para no exhibir valores completos innecesariamente, incluso de prueba.

Uso:
    python consultas.py
"""

import os
import mysql.connector

DB = dict(
    host=os.environ.get("DB_HOST", "127.0.0.1"),
    port=int(os.environ.get("DB_PORT", 3306)),
    user=os.environ.get("DB_USER", "root"),
    password=os.environ.get("DB_PASSWORD", ""),
    database=os.environ.get("DB_NAME", "vvba_lab"),
)


def enmascarar(numero: str) -> str:
    numero = "".join(ch for ch in str(numero) if ch.isdigit())
    if len(numero) <= 4:
        return numero
    return "*" * (len(numero) - 4) + numero[-4:]


def main():
    conn = mysql.connector.connect(**DB)
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT COUNT(*) AS total FROM capturas")
    total = cur.fetchone()["total"]

    cur.execute("SELECT COUNT(*) AS con_pass FROM capturas WHERE contrasena IS NOT NULL")
    con_pass = cur.fetchone()["con_pass"]

    print("=" * 60)
    print(" VVBA - Resumen de capturas (datos de PRUEBA)")
    print("=" * 60)
    print(f" Total de registros capturados : {total}")
    print(f" Registros con contrasena      : {con_pass}")
    completitud = (con_pass / total * 100) if total else 0
    print(f" Completaron ambas pantallas   : {completitud:.1f}%")
    print("-" * 60)
    print(f" {'ID':<4} {'Tarjeta (enmascarada)':<24} {'Contrasena':<16} Fecha")
    print("-" * 60)

    cur.execute(
        "SELECT id, numero_tarjeta, contrasena, fecha_hora "
        "FROM capturas ORDER BY id DESC LIMIT 50"
    )
    for r in cur.fetchall():
        print(
            f" {r['id']:<4} {enmascarar(r['numero_tarjeta']):<24} "
            f"{(r['contrasena'] or '-'):<16} {r['fecha_hora']}"
        )

    print("=" * 60)
    cur.close()
    conn.close()


if __name__ == "__main__":
    main()
