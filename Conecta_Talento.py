import streamlit as st

st.set_page_config(
    page_title="Conecta Talento",
    page_icon="🤝",
    layout="wide"
)

# ESTILOS
st.markdown("""
<style>

/* FONDO GENERAL */
.stApp {
    background-color: #F4F8FB;
}

/* TITULOS */
h1, h2, h3, h4 {
    color: #153B59 !important;
}

/* TEXTOS GENERALES */
p, label {
    color: #334155 !important;
}

/* MENU LATERAL */
[data-testid="stSidebar"] {
    background-color: #153B59 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: white !important;
}

/* CATEGORIAS E INFORMACION */
[data-testid="stAlert"] {
    background-color: #E0F2F1 !important;
    border: 1px solid #B2DFDB !important;
    border-radius: 12px;
}

[data-testid="stAlert"] p {
    color: #153B59 !important;
}

/* TARJETAS */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: white;
    border-radius: 12px;
    padding: 12px;
}

/* BOTONES */
div.stButton > button {
    background-color: #087F8C !important;
    color: white !important;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #075D68 !important;
    color: white !important;
}

/* CAMPOS DE TEXTO */
.stTextInput input,
.stTextArea textarea {
    background-color: white !important;
    color: #153B59 !important;
}

/* SEPARADORES */
hr {
    border-color: #D5E0E8;
}

</style>
""", unsafe_allow_html=True)

# PROFESIONALES REGISTRADOS

profesionales = [

    {
        "nombre": "Carlos García",
        "servicio": "Electricidad",
        "icono": "⚡",
        "precio": "Desde RD$800",
        "experiencia": "5 años",
        "zona": "Bonao",
        "descripcion": "Instalaciones eléctricas y reparaciones del hogar."
    },

    {
        "nombre": "María González",
        "servicio": "Repostería",
        "icono": "🎂",
        "precio": "Desde RD$500",
        "experiencia": "4 años",
        "zona": "Bonao",
        "descripcion": "Bizcochos personalizados, cupcakes y postres."
    },

    {
        "nombre": "Pedro Martínez",
        "servicio": "Plomería",
        "icono": "🔧",
        "precio": "Desde RD$700",
        "experiencia": "6 años",
        "zona": "Bonao",
        "descripcion": "Reparación de tuberías, grifos y filtraciones."
    },

    {
        "nombre": "Ana Rodríguez",
        "servicio": "Limpieza",
        "icono": "🧹",
        "precio": "Desde RD$600",
        "experiencia": "3 años",
        "zona": "Bonao",
        "descripcion": "Limpieza profunda y organización de hogares."
    },

    {
        "nombre": "José Ramírez",
        "servicio": "Pintura",
        "icono": "🎨",
        "precio": "Desde RD$900",
        "experiencia": "7 años",
        "zona": "Bonao",
        "descripcion": "Pintura de interiores y exteriores."
    },

    {
        "nombre": "Laura Fernández",
        "servicio": "Belleza",
        "icono": "💇",
        "precio": "Desde RD$400",
        "experiencia": "5 años",
        "zona": "Bonao",
        "descripcion": "Peinados, tratamientos y cuidado del cabello."
    },

    {
        "nombre": "Miguel Sánchez",
        "servicio": "Carpintería",
        "icono": "🪚",
        "precio": "Desde RD$1,000",
        "experiencia": "8 años",
        "zona": "Bonao",
        "descripcion": "Fabricación y reparación de muebles."
    },

    {
        "nombre": "Carmen Pérez",
        "servicio": "Costura",
        "icono": "🧵",
        "precio": "Desde RD$300",
        "experiencia": "10 años",
        "zona": "Bonao",
        "descripcion": "Arreglos de ropa y confección de prendas."
    },

    {
        "nombre": "Andrés Castillo",
        "servicio": "Tecnología",
        "icono": "💻",
        "precio": "Desde RD$800",
        "experiencia": "4 años",
        "zona": "Bonao",
        "descripcion": "Mantenimiento y reparación de computadoras."
    },

    {
        "nombre": "Rosa Jiménez",
        "servicio": "Decoración",
        "icono": "🎈",
        "precio": "Desde RD$1,500",
        "experiencia": "6 años",
        "zona": "Bonao",
        "descripcion": "Decoración de cumpleaños y eventos especiales."
    },

    {
        "nombre": "Francisco López",
        "servicio": "Mecánica",
        "icono": "🚗",
        "precio": "Desde RD$1,000",
        "experiencia": "9 años",
        "zona": "Bonao",
        "descripcion": "Mantenimiento y reparación de vehículos."
    },

    {
        "nombre": "Daniela Morales",
        "servicio": "Fotografía",
        "icono": "📸",
        "precio": "Desde RD$1,200",
        "experiencia": "3 años",
        "zona": "Bonao",
        "descripcion": "Fotografías para cumpleaños y eventos."
    },

    {
        "nombre": "Roberto Díaz",
        "servicio": "Jardinería",
        "icono": "🌱",
        "precio": "Desde RD$500",
        "experiencia": "5 años",
        "zona": "Bonao",
        "descripcion": "Mantenimiento de jardines y áreas verdes."
    },

    {
        "nombre": "Patricia Núñez",
        "servicio": "Manicure",
        "icono": "💅",
        "precio": "Desde RD$350",
        "experiencia": "4 años",
        "zona": "Bonao",
        "descripcion": "Manicure, pedicure y decoración de uñas."
    },

    {
        "nombre": "Luis Herrera",
        "servicio": "Albañilería",
        "icono": "🧱",
        "precio": "Desde RD$1,200",
        "experiencia": "10 años",
        "zona": "Bonao",
        "descripcion": "Construcción, reparación y remodelación."
    },

    {
        "nombre": "Sofía Batista",
        "servicio": "Repostería",
        "icono": "🧁",
        "precio": "Desde RD$450",
        "experiencia": "3 años",
        "zona": "Bonao",
        "descripcion": "Preparación de dulces, galletas y postres."
    },

    {
        "nombre": "Manuel Torres",
        "servicio": "Electricidad",
        "icono": "⚡",
        "precio": "Desde RD$900",
        "experiencia": "8 años",
        "zona": "Bonao",
        "descripcion": "Instalaciones y mantenimiento eléctrico."
    },

    {
        "nombre": "Elena Vargas",
        "servicio": "Cuidado de niños",
        "icono": "👶",
        "precio": "Desde RD$500",
        "experiencia": "5 años",
        "zona": "Bonao",
        "descripcion": "Servicio de cuidado infantil."
    },

    {
        "nombre": "Ricardo Medina",
        "servicio": "Refrigeración",
        "icono": "❄️",
        "precio": "Desde RD$1,000",
        "experiencia": "7 años",
        "zona": "Bonao",
        "descripcion": "Reparación y mantenimiento de aires acondicionados."
    },

    {
        "nombre": "Gabriela Santos",
        "servicio": "Diseño gráfico",
        "icono": "🖌️",
        "precio": "Desde RD$600",
        "experiencia": "4 años",
        "zona": "Bonao",
        "descripcion": "Diseño de invitaciones, logotipos y publicidad."
    }

]
# GUARDAR PROFESIONALES EN LA SESIÓN

if "profesionales" not in st.session_state:
    st.session_state["profesionales"] = profesionales

profesionales = st.session_state["profesionales"]

# VALORACIONES DEMOSTRATIVAS
valoraciones = [
    4.8, 4.9, 4.7, 4.6, 4.9,
    4.8, 4.7, 4.9, 4.6, 4.8,
    4.9, 4.7, 4.8, 4.9, 4.6,
    4.8, 4.7, 4.9, 4.8, 4.7
]

for i, persona in enumerate(profesionales):

    if "valoracion" not in persona:
        persona["valoracion"] = valoraciones[i % 20]
# PERFIL INDIVIDUAL DEL PROFESIONAL

def mostrar_perfil(persona, indice):

    st.divider()

    st.header("Perfil del profesional")

    st.markdown(
        f"# {persona['icono']} {persona['nombre']}"
    )

    st.subheader(persona["servicio"])

    col1, col2 = st.columns(2)

    with col1:
        st.write("📍 **Ubicación:**", persona["zona"])
        st.write("⭐ **Experiencia:**", persona["experiencia"])

    with col2:
        st.write("💰 **Precio aproximado:**", persona["precio"])
        st.write("🛠️ **Especialidad:**", persona["servicio"])

    st.write("### Sobre este profesional")
    st.write(persona["descripcion"])
    st.subheader("⭐ Valoración del profesional")

    valoracion = persona.get("valoracion", 0.0)

    if valoracion > 0:
        st.markdown(f"### ⭐ {valoracion}/5")
    else:
        st.info("Este profesional todavía no tiene valoraciones.")

    st.caption(
        "Valoración demostrativa para el prototipo académico."
    )
    st.info(
        "Este profesional forma parte del directorio "
        "de Conecta Talento."
    )

    st.subheader("Solicitar información")

    with st.form(key=f"formulario_contacto_{indice}"):

        nombre_cliente = st.text_input(
            "Tu nombre"
        )

        telefono_cliente = st.text_input(
            "Tu número de contacto"
        )

        mensaje = st.text_area(
            "¿Qué servicio necesitas?"
        )

        enviar = st.form_submit_button(
            "Enviar solicitud"
        )

        if enviar:

            if nombre_cliente and telefono_cliente and mensaje:

                st.success(
                    f"¡Solicitud preparada para {persona['nombre']}! "
                    "Esta es una demostración del formulario."
                )

            else:

                st.warning(
                    "Por favor, completa todos los campos."
                )

# ENCABEZADO
st.title("🤝 Conecta Talento")

st.subheader(
    "Conectamos tus habilidades con nuevas oportunidades."
)

st.write(
    "Encuentra profesionales cercanos o promociona "
    "tus servicios en un solo lugar."
)

st.divider()


# MENÚ
opcion = st.sidebar.radio(
    "MENÚ PRINCIPAL",
    [
        "Inicio",
        "Buscar servicios",
        "Profesionales",
        "Registrarme como prestador"
    ]
)


# PANTALLA DE INICIO
if opcion == "Inicio":

    st.header("¿Qué servicio necesitas?")

    busqueda = st.text_input(
        "Escribe el servicio que estás buscando"
    )

    if st.button("Buscar"):

        if busqueda:

            st.session_state["busqueda"] = busqueda

            st.success(
                "Ahora selecciona Buscar servicios "
                "en el menú para consultar los resultados."
            )

        else:
            st.warning("Escribe un servicio para buscar.")

    st.subheader("Categorías de servicios")

    categorias = [
        "⚡ Electricidad",
        "🔧 Plomería",
        "🎂 Repostería",
        "🧹 Limpieza",
        "💇 Belleza",
        "💻 Tecnología"
    ]

    columnas = st.columns(3)

    for i, categoria in enumerate(categorias):

        with columnas[i % 3]:

            st.info(categoria)

    st.divider()

    st.header("Profesionales destacados")

    columnas = st.columns(2)

    for i, persona in enumerate(profesionales[:4]):

     with columnas[i % 2]:

        with st.container(border=True):

            st.markdown(
                f"## {persona['icono']} {persona['nombre']}"
            )

            st.write("🔹", persona["servicio"])
            st.write("📍", persona["zona"])
            st.write("🛠️", persona["experiencia"])

            st.write(
    f"⭐ {persona.get('valoracion', 5.0)}/5"
)
            st.write("🛠️", persona["experiencia"])
            st.write("💰", persona["precio"])


# BUSCAR SERVICIOS
# BUSCADOR DE SERVICIOS

elif opcion == "Buscar servicios":

    st.header("Encuentra el servicio que necesitas")

    st.write(
        "Busca profesionales por nombre, especialidad "
        "o tipo de trabajo."
    )

    busqueda = st.text_input(
        "🔎 ¿Qué servicio estás buscando?",
        placeholder="Ejemplo: electricidad, repostería..."
    )

    categorias = sorted(set(
        p["servicio"] for p in profesionales
    ))

    categoria = st.selectbox(
        "Filtrar por categoría",
        ["Todas las categorías"] + categorias
    )

    resultados = []

    for i, persona in enumerate(profesionales):

        coincide_busqueda = (
            busqueda.lower() in persona["nombre"].lower()
            or busqueda.lower() in persona["servicio"].lower()
            or busqueda.lower() in persona["descripcion"].lower()
        )

        coincide_categoria = (
            categoria == "Todas las categorías"
            or persona["servicio"] == categoria
        )

        if coincide_busqueda and coincide_categoria:

            resultados.append((i, persona))

    st.divider()

    st.subheader(
        f"Profesionales encontrados: {len(resultados)}"
    )

    columnas = st.columns(2)

    for posicion, (indice, persona) in enumerate(resultados):

        with columnas[posicion % 2]:

            with st.container(border=True):

                st.markdown(
                    f"### {persona['icono']} {persona['nombre']}"
                )

                st.write("**Servicio:**", persona["servicio"])

                st.write("📍", persona["zona"])

                st.write("⭐", persona["experiencia"])

                st.write("💰", persona["precio"])

                if st.button(
                    "Consultar servicio",
                    key=f"buscar_{indice}"
                ):

                    st.session_state["perfil_seleccionado"] = indice

    if "perfil_seleccionado" in st.session_state:

        indice = st.session_state["perfil_seleccionado"]

        mostrar_perfil(profesionales[indice], indice)

        if st.button("Cerrar perfil", key="cerrar_busqueda"):

            del st.session_state["perfil_seleccionado"]

            st.rerun()

    if not resultados:

        st.warning(
            "No encontramos profesionales con esos criterios. "
            "Intenta con otra búsqueda."
        )


# PROFESIONALES
# DIRECTORIO DE PROFESIONALES

elif opcion == "Profesionales":

    st.header("Nuestros profesionales")

    st.write(
        "Conoce a las personas que ofrecen sus servicios "
        "a través de Conecta Talento."
    )

    st.info(
        f"Actualmente contamos con {len(profesionales)} "
        "perfiles de demostración."
    )

    columnas = st.columns(2)

    for i, persona in enumerate(profesionales):

        with columnas[i % 2]:

            with st.container(border=True):

                st.markdown(
                    f"## {persona['icono']} {persona['nombre']}"
                )

                st.write("**Especialidad:**", persona["servicio"])

                st.write("📍", persona["zona"])

                st.write("⭐", persona["experiencia"])
                st.write(
    f"⭐ Valoración: {persona.get('valoracion', 0.0)}/5"
)

                st.write("💰", persona["precio"])

                st.write(persona["descripcion"])

                if st.button(
                    "Consultar servicio",
                    key=f"directorio_{i}"
                ):

                    st.session_state["perfil_seleccionado"] = i

    if "perfil_seleccionado" in st.session_state:

        indice = st.session_state["perfil_seleccionado"]

        mostrar_perfil(profesionales[indice], indice)

        if st.button("Cerrar perfil", key="cerrar_directorio"):

            del st.session_state["perfil_seleccionado"]

            st.rerun()

# REGISTRO DE PRESTADORES

elif opcion == "Registrarme como prestador":

    st.header("Únete a Conecta Talento")

    st.write(
        "Registra tus habilidades y permite que "
        "más personas conozcan los servicios que ofreces."
    )

    st.divider()

    with st.form("registro_profesional"):

        nombre = st.text_input("Nombre completo")

        servicio = st.selectbox(
            "Selecciona tu servicio",
            [
                "Electricidad",
                "Plomería",
                "Repostería",
                "Limpieza",
                "Pintura",
                "Belleza",
                "Carpintería",
                "Costura",
                "Tecnología",
                "Decoración",
                "Mecánica",
                "Fotografía",
                "Jardinería",
                "Manicure",
                "Albañilería",
                "Cuidado de niños",
                "Refrigeración",
                "Diseño gráfico",
                "Otro"
            ]
        )

        experiencia = st.text_input(
            "Años de experiencia"
        )

        zona = st.text_input(
            "Ciudad o localidad"
        )

        precio = st.text_input(
            "Precio aproximado de tus servicios"
        )

        telefono = st.text_input(
            "Número de contacto"
        )

        descripcion = st.text_area(
            "Describe los servicios que ofreces"
        )

        registrar = st.form_submit_button(
            "Registrar mis servicios"
        )

        if registrar:

            if nombre and experiencia and zona and precio and telefono and descripcion:

                nuevo_profesional = {
                    "nombre": nombre,
                    "servicio": servicio,
                    "icono": "👤",
                    "precio": precio,
                    "experiencia": experiencia + " años",
                    "zona": zona,
                    "descripcion": descripcion,
                    "telefono": telefono,
                    "valoracion": 0.0
                }

                st.session_state["profesionales"].append(
                    nuevo_profesional
                )

                st.success(
                    f"¡Bienvenido a Conecta Talento, {nombre}!"
                )

                st.info(
                    "Tu perfil ha sido agregado al directorio "
                    "durante esta sesión."
                )

            else:

                st.warning(
                    "Completa todos los campos para registrarte."
                )


# PIE DE PÁGINA
st.divider()

st.caption(
    "Conecta Talento | Conectando personas y oportunidades."
)