import streamlit as st
import psycopg2
from datetime import datetime
import re

# Configuración de la página
st.set_page_config(
    page_title="Registro de Socios - FUNDASOL",
    page_icon="🐧",
    layout="centered"
)

# Estilos personalizados
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #2c3e50, #3498db);
        padding: 2rem;
        border-radius: 10px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #e2e3e5;
        border-left: 5px solid #6c757d;
        padding: 1rem;
        border-radius: 5px;
        margin-bottom: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Título y encabezado
st.markdown("""
    <div class="main-header">
        <h1>🐧 Fundación Dominicana de Software Libre</h1>
        <h3>Formulario de Registro - Nómina de Socios</h3>
        <p>Únete a nuestra comunidad y promueve el Software Libre en RD</p>
    </div>
""", unsafe_allow_html=True)

# Verificar si existe la URL de la base de datos en los secretos
db_url_configured = "DATABASE_URL" in st.secrets

# Función para conectar a PostgreSQL e inicializar la tabla
def conectar_base_datos():
    try:
        db_url = st.secrets["DATABASE_URL"]
        conn = psycopg2.connect(db_url)
        
        # Inicializar tabla si no existe
        with conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS socios (
                    id SERIAL PRIMARY KEY,
                    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    nombres VARCHAR(100),
                    apellidos VARCHAR(100),
                    cedula VARCHAR(20),
                    nacionalidad VARCHAR(50),
                    fecha_nacimiento DATE,
                    edad INTEGER,
                    sexo VARCHAR(20),
                    email VARCHAR(100),
                    telefono VARCHAR(20),
                    provincia VARCHAR(100),
                    municipio VARCHAR(100),
                    tipo_socio VARCHAR(50),
                    perfil_tecnico VARCHAR(50),
                    areas_interes TEXT,
                    como_conocio VARCHAR(100),
                    acepta_terminos VARCHAR(10),
                    observaciones TEXT
                )
            """)
            conn.commit()
        return conn
    except Exception as e:
        st.error(f"❌ Error al conectar a la base de datos: {str(e)}")
        return None

# Función para validar cédula dominicana (formato básico)
def validar_cedula(cedula):
    patron = r'^\d{3}-\d{7}-\d{1}$'
    return re.match(patron, cedula) is not None

# Función para validar teléfono dominicano
def validar_telefono(telefono):
    patron = r'^(809|829|849)-\d{3}-\d{4}$'
    return re.match(patron, telefono) is not None

# Función para guardar datos en PostgreSQL
def guardar_datos(conn, datos):
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO socios (
                    nombres, apellidos, cedula, nacionalidad, fecha_nacimiento, 
                    edad, sexo, email, telefono, provincia, municipio, 
                    tipo_socio, perfil_tecnico, areas_interes, como_conocio, 
                    acepta_terminos, observaciones
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """, (
                datos['nombres'],
                datos['apellidos'],
                datos['cedula'],
                datos['nacionalidad'],
                datos['fecha_nacimiento'],
                datos['edad'],
                datos['sexo'],
                datos['email'],
                datos['telefono'],
                datos['provincia'],
                datos['municipio'],
                datos['tipo_socio'],
                datos['perfil_tecnico'],
                ', '.join(datos['areas_interes']) if isinstance(datos['areas_interes'], list) else datos['areas_interes'],
                datos['como_conocio'],
                datos['acepta_terminos'],
                datos['observaciones']
            ))
            nuevo_id = cursor.fetchone()[0]
            conn.commit()
        return True, nuevo_id
    except Exception as e:
        conn.rollback()
        return False, str(e)

# Mostrar guía de configuración si falta la variable de base de datos
if not db_url_configured:
    st.markdown("""
        <div class="info-box">
            <h4>⚙️ ¡Falta configurar la Base de Datos!</h4>
            <p>Para usar una base de datos <strong>gratuita en la nube</strong> en segundos, sigue estos pasos:</p>
            <ol>
                <li>Regístrate gratis en <a href="https://neon.tech" target="_blank">Neon.tech</a> con tu cuenta de GitHub (toma 10 segundos).</li>
                <li>Crea un proyecto y copia tu <strong>Connection String</strong> (empieza por <code>postgresql://...</code>).</li>
                <li>Si estás corriendo localmente, crea el archivo <code>.streamlit/secrets.toml</code> en este proyecto y agrega:
                    <pre><code>DATABASE_URL = "tu_connection_string_aqui?sslmode=require"</code></pre>
                </li>
                <li>Si despliegas en <strong>Streamlit Cloud</strong>, añade esa misma variable en la sección de <strong>Secrets</strong> de la configuración de la app.</li>
            </ol>
        </div>
    """, unsafe_allow_html=True)
else:
    # Inicializar session state para el envío
    if 'enviado' not in st.session_state:
        st.session_state.enviado = False

    # Mostrar formulario solo si no se ha enviado
    if not st.session_state.enviado:
        with st.form("registro_socios", clear_on_submit=False):
            st.markdown("### 📋 Datos Personales")
            
            col1, col2 = st.columns(2)
            with col1:
                nombres = st.text_input("Nombres completos *", placeholder="María José")
            with col2:
                apellidos = st.text_input("Apellidos completos *", placeholder="Rodríguez Pérez")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                cedula = st.text_input("Cédula / Pasaporte *", placeholder="001-1234567-8")
                if cedula and not validar_cedula(cedula):
                    st.warning("Formato sugerido: 001-1234567-8")
            
            with col2:
                nacionalidad = st.selectbox("Nacionalidad *", 
                                          ["Seleccione...", "Dominicana", "Haitiana", 
                                           "Estadounidense", "Española", "Otra"])
            
            with col3:
                fecha_nacimiento = st.date_input("Fecha de nacimiento *", 
                                               min_value=datetime(1900, 1, 1), 
                                               max_value=datetime.now())
            
            sexo = st.selectbox("Sexo *", ["Seleccione...", "Masculino", "Femenino", 
                                         "No binario", "Prefiero no decir"])
            
            st.markdown("### 📞 Información de Contacto")
            
            col1, col2 = st.columns(2)
            with col1:
                email = st.text_input("Correo electrónico *", placeholder="usuario@ejemplo.com")
            with col2:
                telefono = st.text_input("Teléfono / Celular *", placeholder="809-555-1234")
                if telefono and not validar_telefono(telefono):
                    st.warning("Formato sugerido: 809-555-1234")
            
            col1, col2 = st.columns(2)
            with col1:
                provincia = st.selectbox("Provincia *", 
                                       ["Seleccione...", "Distrito Nacional", "Santo Domingo", 
                                        "Santiago", "La Altagracia", "Puerto Plata", 
                                        "Duarte", "La Vega", "San Cristóbal"])
            with col2:
                municipio = st.text_input("Municipio", placeholder="Santo Domingo Este")
            
            st.markdown("### 🐧 Información del Socio")
            
            col1, col2 = st.columns(2)
            with col1:
                tipo_socio = st.selectbox("Tipo de socio *", 
                                        ["Seleccione...", "Activo", "Colaborador", 
                                         "Estudiante", "Honorario", "Institucional"])
            with col2:
                perfil_tecnico = st.selectbox("Perfil técnico", 
                                            ["Seleccione...", "Sí (Desarrollador/a)", 
                                             "Sí (Sysadmin)", "Sí (Documentación técnica)", 
                                             "No técnico"])
            
            areas_interes = st.multiselect("Áreas de interés (Software Libre)", 
                                         ["Desktop", "Servidores", "Educación", 
                                          "Gobierno abierto", "Ciberseguridad", 
                                          "Multimedia", "Desarrollo móvil", 
                                          "IA / Datos", "Comunidad"])
            
            como_conocio = st.selectbox("¿Cómo conoció FUNDASOL?", 
                                      ["Seleccione...", "Redes sociales", "Evento (FLISoL, OpenExpo)", 
                                       "Amigo/a o conocido", "Universidad", "Empresa", 
                                       "Internet / Búsqueda", "Otro"])
            
            st.markdown("### ⚖️ Confirmación")
            
            acepta_terminos = st.checkbox("Acepto los términos y condiciones y la política de protección de datos personales (Ley 172-13) *")
            
            observaciones = st.text_area("Observaciones adicionales", 
                                       placeholder="Comentarios, habilidades, proyectos, etc.")
            
            st.markdown("---")
            
            # Botón de envío
            enviar = st.form_submit_button("✅ Registrarse como socio", use_container_width=True)
            
            if enviar:
                # Validaciones
                errores = []
                if not nombres: errores.append("Nombres completos")
                if not apellidos: errores.append("Apellidos completos")
                if not cedula: errores.append("Cédula")
                if not email: errores.append("Correo electrónico")
                if not telefono: errores.append("Teléfono")
                if not provincia or provincia == "Seleccione...": errores.append("Provincia")
                if not tipo_socio or tipo_socio == "Seleccione...": errores.append("Tipo de socio")
                if not acepta_terminos: errores.append("Aceptar términos")
                
                if errores:
                    st.error(f"❌ Por favor completa los siguientes campos obligatorios: {', '.join(errores)}")
                else:
                    # Calcular edad
                    hoy = datetime.now()
                    edad = hoy.year - fecha_nacimiento.year - ((hoy.month, hoy.day) < (fecha_nacimiento.month, fecha_nacimiento.day))
                    
                    # Preparar datos
                    datos = {
                        'nombres': nombres,
                        'apellidos': apellidos,
                        'cedula': cedula,
                        'nacionalidad': nacionalidad if nacionalidad != "Seleccione..." else "",
                        'fecha_nacimiento': fecha_nacimiento.strftime("%Y-%m-%d"),
                        'edad': edad,
                        'sexo': sexo if sexo != "Seleccione..." else "",
                        'email': email,
                        'telefono': telefono,
                        'provincia': provincia if provincia != "Seleccione..." else "",
                        'municipio': municipio,
                        'tipo_socio': tipo_socio if tipo_socio != "Seleccione..." else "",
                        'perfil_tecnico': perfil_tecnico if perfil_tecnico != "Seleccione..." else "",
                        'areas_interes': areas_interes if areas_interes else [],
                        'como_conocio': como_conocio if como_conocio != "Seleccione..." else "",
                        'acepta_terminos': "Sí" if acepta_terminos else "No",
                        'observaciones': observaciones
                    }
                    
                    # Conectar y guardar
                    with st.spinner("Registrando socio..."):
                        conn = conectar_base_datos()
                        if conn:
                            exito, resultado = guardar_datos(conn, datos)
                            conn.close()
                            if exito:
                                st.session_state.enviado = True
                                st.session_state.id_socio = resultado
                                st.rerun()
                            else:
                                st.error(f"❌ Error al guardar en la base de datos: {resultado}")
                        else:
                            st.error("❌ No se pudo establecer la conexión a la base de datos.")

    # Mostrar mensaje de éxito
    else:
        st.markdown(f"""
            <div class="success-message">
                <h3>✅ ¡Registro exitoso!</h3>
                <p>Bienvenido/a a la <strong>Fundación Dominicana de Software Libre</strong></p>
                <p>Tu <strong>ID de socio es: {st.session_state.id_socio}</strong></p>
                <p>Pronto recibirás información sobre actividades y beneficios.</p>
                <hr>
                <p style="text-align: center;">🐧 ¡Gracias por apoyar el Software Libre en República Dominicana! 🐧</p>
            </div>
        """, unsafe_allow_html=True)
        
        if st.button("Registrar otro socio"):
            st.session_state.enviado = False
            st.rerun()