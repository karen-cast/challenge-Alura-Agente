import streamlit as st
import google.generativeai as genai
import csv 
import pypdf

# Configuración de la interfaz
st.set_page_config(page_title="Agente Educativo - EducaTech", page_icon="🎓")
st.title("🎓 Agente Inteligente - EducaTech")
st.subheader(
    "Asistente virtual para estudiantes sobre políticas, cursos y certificados."
)

# Configura tu API Key de Gemini
api_key = st.sidebar.text_input("Ingresa tu Gemini API Key:", type="password")


# Cargar el documento de conocimiento
@st.cache_data
def cargar_base_conocimiento():
  # 1. FUENTE PRINCIPAL: Archivo PDF (.pdf)
  try:
    if pypdf is not None:
      reader = pypdf.PdfReader("conocimiento_educatech.pdf")
      texto_pdf = []
      for page in reader.pages:
        texto = page.extract_text()
        if texto:
          texto_pdf.append(texto)
      if texto_pdf:
        return "\n".join(texto_pdf)
  except FileNotFoundError:
    pass
  except Exception as e:
    st.warning(f"No se pudo leer el archivo PDF: {e}")

  # 2. ALTERNATIVA: Archivo CSV (.csv)
  codificaciones = ["utf-8", "utf-8-sig", "latin-1", "cp1252"]
  for enc in codificaciones:
    try:
      contenido = []
      with open("conocimiento_educatech.csv", mode="r", encoding=enc) as file:
        reader = csv.reader(file)
        for row in reader:
          if row:
            contenido.append(" - ".join(row))
      if contenido:
        return "\n".join(contenido)
    except FileNotFoundError:
      break
    except Exception:
      continue

  # Si ningún archivo se encuentra
  return "No se pudo cargar la base de conocimiento."


base_conocimiento = cargar_base_conocimiento()

if api_key:
  try:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-3-flash-preview')

    # Historial de conversación
    if "messages" not in st.session_state:
      st.session_state.messages = []

    # Mostrar mensajes anteriores
    for message in st.session_state.messages:
      with st.chat_message(message["role"]):
        st.markdown(message["content"])

    # Entrada de pregunta por parte del usuario
    if prompt := st.chat_input(
        "Escribe tu pregunta sobre la plataforma educativa..."
    ):
      st.session_state.messages.append({"role": "user", "content": prompt})
      with st.chat_message("user"):
        st.markdown(prompt)

      # Construcción del prompt del agente
      contexto_agente = f"""
            Eres el asistente virtual de la plataforma educativa 'EducaTech'.
            Responde a la pregunta del usuario utilizando ÚNICAMENTE la siguiente información oficial:
            
            {base_conocimiento}
            
            Si la respuesta no se encuentra en el documento, responde de manera amable diciendo que no dispones de esa información y sugiere contactar a soporte a soporte@educatech.com.
            
            Pregunta del usuario: {prompt}
            """

      with st.chat_message("assistant"):
        response = model.generate_content(contexto_agente)
        st.markdown(response.text)
        st.session_state.messages.append(
            {"role": "assistant", "content": response.text}
        )

  except Exception as e:
    st.error(
      f"Error al conectar con Gemini API. Verifica que tu API Key sea correcta: {e}"
    )

else:
  st.info(
    "👈 Por favor, ingresa tu API Key en la barra lateral y presiona ENTER para"
    " interactuar con el agente."
  )