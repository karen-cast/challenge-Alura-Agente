# 🎓 Agente Inteligente - Plataforma Educativa EducaTech

Este proyecto es una solución desarrollada como parte del **Challenge Alura Agente**. Consiste en un Agente Inteligente capaz de responder dudas frecuentes de estudiantes sobre reglamentos, políticas de reembolso, certificados y becas de la plataforma educativa **EducaTech**.


## 🛠️ Tecnologías Utilizadas
- Python 3.10+
- Streamlit
- Google Generative AI (Gemini API)
- GitHub (Control de versiones)
- Streamlit para el despliegue.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini%20AI-8E75B2?style=for-the-badge&logo=google&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)
---

## 🚀 Demostración y Despliegue en Vivo

Puedes probar la aplicación interactiva directamente en la nube:

🌐 **Aplicación Deployada:** [challenge-alura-agente-educatech.streamlit.app](https://challenge-alura-agente-educatech.streamlit.app/)

### 📱 Vista previa de la aplicación:
![Vista Previa de la Aplicación](Imagen/app_screenshot.png)
![Vista Chat de la Aplicación](Imagen/app_screenshot_2.png)

---

## 📐 Arquitectura de la Solución

1. **Base de Conocimiento:** Archivo estructurado (`.pdf` / `.csv`) con las políticas y reglamentos de la plataforma.
2. **Procesamiento LLM:** Utiliza la API de Gemini (`gemini-3-flash-preview`) para interpretar las preguntas y limitar las respuestas exclusivamente a la información oficial proporcionada.
3. **Interfaz de Usuario:** Desarrollada en Python utilizando **Streamlit** para ofrecer una experiencia interactiva en tiempo real.

---

## 💬 Ejemplos de Preguntas y Respuestas

**Pregunta 1:** ¿Cuál es el plazo para solicitar un reembolso?  
> **Respuesta del Agente:** El plazo para solicitar la devolución del 100% de tu matrícula es dentro de los primeros 7 días naturales posteriores a la compra, siempre y cuando no hayas completado más del 30% del contenido del curso.

**Pregunta 2:** ¿Cómo puedo obtener un descuento o beca?  
> **Respuesta del Agente:** EducaTech ofrece Becas de Inclusión con un 50% de descuento para estudiantes de escasos recursos o comunidades subrepresentadas. Puedes mepostular mediante el formulario web oficial.

---

## ⚙️ Instrucciones para Ejecución Local

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/karen-cast/challenge-Alura-Agente.git](https://github.com/karen-cast/challenge-Alura-Agente.git)
   cd challenge-Alura-Agente

2. **Instalar dependencias:**

   ```bash
   pip install -r requirements.txt

3. **Ejecutar la aplicación:**

   ```bash
   streamlit run app.py
   
