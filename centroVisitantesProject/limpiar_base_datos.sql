-- Eliminar tablas antiguas
DROP TABLE IF EXISTS centrovisitantesapp_reserva;
DROP TABLE IF EXISTS centrovisitantesapp_horario;
DROP TABLE IF EXISTS centrovisitantesapp_visitante;
DROP TABLE IF EXISTS centrovisitantesapp_contacto;
DROP TABLE IF EXISTS centrovisitantesapp_area;
DROP TABLE IF EXISTS django_migrations;

-- Mensaje
SELECT 'Tablas antiguas eliminadas. Ahora ejecuta: python manage.py makemigrations y python manage.py migrate' AS Mensaje;
