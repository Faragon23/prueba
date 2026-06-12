# 🐧 Registro de Socios - FUNDASOL

Este es un sistema moderno y simplificado para el **Registro de Socios de la Fundación Dominicana de Software Libre (FUNDASOL)**. Consiste en una aplicación web interactiva desarrollada en **Streamlit** (Python) que guarda los datos directamente en una base de datos **PostgreSQL en la nube** (Neon.tech).

Tanto el almacenamiento de los datos como la publicación de la web son **100% gratuitos** y listos en pocos pasos.

---

## 📋 Pasos para la Implementación (Paso a Paso)

### 📊 Paso 1: Crear la Base de Datos en la Nube
1. Entra en **[Neon.tech](https://neon.tech/)** y regístrate con tu cuenta de GitHub.
2. Crea un nuevo proyecto (puedes llamarlo `fundasol`).
3. Al finalizar, copia la cadena de conexión (**Connection String**) que te proporciona la interfaz. Se verá así:
   `postgresql://neondb_owner:contraseña@servidor.neon.tech/neondb?sslmode=require`

*(La aplicación de Python creará automáticamente la tabla `socios` la primera vez que se conecte, por lo que no tienes que configurar nada en la base de datos).*

---

### 💻 Paso 2: Configuración Local (Opcional)
Si deseas ejecutar la aplicación en tu ordenador:
1. Abre tu terminal en la carpeta de este proyecto y activa tu entorno virtual o instálalo en tu sistema:
   ```bash
   pip install -r requirements.txt
   ```
2. Crea un archivo en la ruta `.streamlit/secrets.toml` y pega tu cadena de conexión dentro:
   ```toml
   DATABASE_URL = "tu_cadena_de_conexion_de_neon_aqui?sslmode=require"
   ```
3. Lanza la aplicación localmente:
   ```bash
   streamlit run app.py
   ```

---

### 🚀 Paso 3: Despliegue en Internet (Streamlit Cloud)
Para que el formulario esté en línea y cualquier usuario pueda registrarse:
1. Sube este proyecto a un repositorio de **GitHub** (ej. `fundasol-registro`).
   * *Asegúrate de no subir el archivo `.streamlit/secrets.toml` para mantener segura tu contraseña.*
2. Inicia sesión con GitHub en **[Streamlit Community Cloud](https://share.streamlit.io/)**.
3. Haz clic en **"New App"** y selecciona:
   * **Repository:** Tu repositorio de GitHub recién creado.
   * **Branch:** `main` (o la rama correspondiente).
   * **Main file path:** `app.py`.
4. Haz clic en **"Advanced Settings"** (Ajustes avanzados).
5. En el cuadro de texto **Secrets**, pega tu enlace a la base de datos:
   ```toml
   DATABASE_URL = "tu_cadena_de_conexion_de_neon_aqui?sslmode=require"
   ```
6. Haz clic en **Save** y luego en **Deploy**.

¡Felicidades! Tu aplicación web estará activa en un enlace público gratuito en menos de 2 minutos.

---

## 📁 Estructura del Proyecto Limpio

El proyecto se compone de los siguientes archivos esenciales:
*   [app.py](file:///home/asce/work/FORMULARIO-PYTHON/app.py) — Código principal del formulario web.
*   [requirements.txt](file:///home/asce/work/FORMULARIO-PYTHON/requirements.txt) — Dependencias necesarias de Python.
*   [.gitignore](file:///home/asce/work/FORMULARIO-PYTHON/.gitignore) — Evita subir claves secretas y el entorno virtual a GitHub.
*   [README.md](file:///home/asce/work/FORMULARIO-PYTHON/README.md) — Esta guía paso a paso.
