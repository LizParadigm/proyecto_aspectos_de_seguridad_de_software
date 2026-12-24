-- ===========================================================
-- VVBA - Esquema de base de datos (laboratorio académico)
-- Ejecutar dentro de la VM aislada:  mysql -u root -p < schema.sql
-- Solo almacena datos de prueba (dummy data).
-- ===========================================================

CREATE DATABASE IF NOT EXISTS vvba_lab CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE vvba_lab;

CREATE TABLE IF NOT EXISTS capturas (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    numero_tarjeta VARCHAR(16)  NOT NULL,                 -- dato de prueba (valor completo)
    contrasena     VARCHAR(255) DEFAULT NULL,             -- dato de prueba (pantalla 2)
    fecha_hora     DATETIME     DEFAULT CURRENT_TIMESTAMP,
    ip_origen      VARCHAR(45)  DEFAULT NULL,             -- siempre IP local de la VM
    user_agent     VARCHAR(255) DEFAULT NULL
) ENGINE=InnoDB;
