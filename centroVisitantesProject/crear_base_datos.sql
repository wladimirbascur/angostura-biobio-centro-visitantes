-- Script para crear la base de datos en MySQL
-- Ejecuta este script en MySQL Workbench o desde la línea de comandos

-- Crear la base de datos
CREATE DATABASE IF NOT EXISTS centro_visitantes_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- Usar la base de datos
USE centro_visitantes_db;

-- Crear usuario (opcional, si quieres un usuario específico)
-- CREATE USER 'centro_admin'@'localhost' IDENTIFIED BY 'tu_contraseña_segura';
-- GRANT ALL PRIVILEGES ON centro_visitantes_db.* TO 'centro_admin'@'localhost';
-- FLUSH PRIVILEGES;

-- Mostrar las tablas (estará vacío hasta que ejecutes las migraciones de Django)
SHOW TABLES;
