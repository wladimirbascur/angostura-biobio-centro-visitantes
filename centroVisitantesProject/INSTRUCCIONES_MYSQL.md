# Configuración de MySQL para Centro de Visitantes

## Pasos para configurar MySQL:

### 1. Instalar MySQL
Si aún no tienes MySQL instalado:
- Descarga MySQL Community Server desde: https://dev.mysql.com/downloads/mysql/
- O instala XAMPP que incluye MySQL: https://www.apachefriends.org/

### 2. Crear la base de datos
Ejecuta el archivo `crear_base_datos.sql` en MySQL:

**Opción A - Desde MySQL Workbench:**
- Abre MySQL Workbench
- Conecta a tu servidor MySQL
- Abre el archivo `crear_base_datos.sql`
- Ejecuta el script (botón de rayo ⚡)

**Opción B - Desde línea de comandos:**
```bash
mysql -u root -p < crear_base_datos.sql
```

### 3. Configurar credenciales en Django
Edita el archivo `centroVisitantesProject/settings.py` y actualiza:
- `USER`: Tu usuario de MySQL (por defecto 'root')
- `PASSWORD`: Tu contraseña de MySQL
- `HOST`: 'localhost' si MySQL está en tu computadora
- `PORT`: '3306' (puerto por defecto)

### 4. Crear las tablas con Django
Ejecuta estos comandos en la terminal:

```bash
# Crear las migraciones
python manage.py makemigrations

# Aplicar las migraciones a MySQL
python manage.py migrate

# Crear un superusuario para el admin
python manage.py createsuperuser
```

### 5. Verificar las tablas creadas
En MySQL ejecuta:
```sql
USE centro_visitantes_db;
SHOW TABLES;
DESCRIBE centroVisitantesApp_area;
```

## Modelos creados:

1. **Area** - Áreas o zonas del centro de visitantes
2. **Visitante** - Información de los visitantes
3. **Reserva** - Reservas de visitas
4. **Horario** - Horarios disponibles por área
5. **Contacto** - Mensajes de contacto

## Comandos útiles de MySQL:

```sql
-- Ver todas las bases de datos
SHOW DATABASES;

-- Usar la base de datos
USE centro_visitantes_db;

-- Ver todas las tablas
SHOW TABLES;

-- Ver estructura de una tabla
DESCRIBE nombre_tabla;

-- Ver datos de una tabla
SELECT * FROM nombre_tabla;
```

## Solución de problemas:

**Error de conexión:**
- Verifica que MySQL esté corriendo
- Verifica usuario y contraseña en settings.py
- Verifica que la base de datos exista

**Error de importación mysqlclient:**
- Ya está instalado en tu entorno virtual
- Si hay problemas, instala: `pip install mysqlclient`
