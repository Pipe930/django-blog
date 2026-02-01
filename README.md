# Django Blog/Foro

## Descripción

Este proyecto es una aplicación web tipo blog/foro construida con Django. Permite a los usuarios crear cuentas, publicar posts, categorizar contenido y gestionar roles de usuario. Está inspirado en plataformas como 4chan, pero adaptado como un blog moderno.

## Características

- **Autenticación de usuarios**: Registro, inicio de sesión, verificación OTP, cambio de contraseña.
- **Gestión de posts**: Crear, editar, eliminar y listar posts con categorías y etiquetas.
- **Sistema de roles**: Diferentes roles para usuarios con permisos variados.
- **Taxonomía**: Categorías y etiquetas para organizar el contenido.
- **Interfaz responsiva**: Usando Bootstrap para un diseño moderno.
- **API REST**: Para futuras integraciones.

## Requisitos

- Python 3.8+
- Django 4.0+
- PostgreSQL o SQLite (configurado en settings.py)
- Otras dependencias listadas en `requirements.txt`

## Instalación

1. Clona el repositorio:
   ```
   git clone https://github.com/tu-usuario/django-blog.git
   cd django-blog
   ```

2. Crea un entorno virtual:
   ```
   python -m venv env
   source env/bin/activate  
   # En Windows: env\Scripts\activate
   ```

3. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```

4. Configura la base de datos:
   - Tienes que crear un archivo `.env` basado en `.env.example`.
   - En el archivo `.env`, configura las credenciales de la base de datos.
   - Ejecuta las migraciones:
     ```
     python manage.py migrate
     ```

5. Ejecuta el servidor:
   ```
   python manage.py runserver
   ```

   Accede a `http://127.0.0.1:8000/` en tu navegador.

## Uso

- **Dashboard**: Gestiona posts, usuarios y categorías desde `/dashboard/`.
- **Posts**: Crea nuevos posts desde `/posts/create/`.
- **Perfil**: Actualiza tu perfil en `/profile/`.
- **Administración**: Usa el panel de admin de Django en `/admin/`.

## Estructura del Proyecto

- `apps/`: Aplicaciones Django (authusers, posts, taxonomy, etc.)
- `core/`: Configuración principal de Django.
- `static/`: Archivos estáticos (CSS, JS, imágenes).
- `templates/`: Plantillas HTML.
- `scripts/`: Scripts de automatización.
- `tests/`: Pruebas unitarias.