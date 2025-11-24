# Chatbot Avanzado con Google Gemini (Tarea 3)

Este proyecto implementa un cliente de chat avanzado por línea de comandos que interactúa directamente con la API de Google Gemini. Ofrece una experiencia mejorada con gestión de historial, configuración flexible y múltiples comandos de utilidad.

## 📋 Requisitos Previos

*   Python 3.8 o superior
*   Una API Key de Google Gemini (Google AI Studio)
*   Conexión a Internet

## 🛠️ Instalación

1.  **Clonar o descargar el proyecto** en tu máquina local.

2.  **Crear un entorno virtual** (recomendado):
    ```bash
    python -m venv venv
    ```

3.  **Activar el entorno virtual**:
    *   Windows (PowerShell):
        ```powershell
        .\venv\Scripts\Activate.ps1
        ```
    *   Linux/Mac:
        ```bash
        source venv/bin/activate
        ```

4.  **Instalar las dependencias**:
    ```bash
    pip install -r requirements_tarea3.txt
    ```

## ⚙️ Configuración

El proyecto soporta configuración mediante variables de entorno para mayor seguridad y flexibilidad.

1.  Crea un archivo llamado `.env` en la raíz del proyecto (junto a `tarea3_gemini_advanced.py`).
2.  Agrega tu clave de API de Gemini y otras configuraciones opcionales:

    ```env
    # Obligatorio
    GOOGLE_API_KEY="TU_CLAVE_API_AQUI"

    # Opcional (valores por defecto mostrados)
    GEMINI_MODEL_NAME="gemini-2.5-flash-exp"
    GEMINI_TEMPERATURE=0.7
    GEMINI_MAX_TOKENS=2048
    ```

## 🚀 Uso

1.  **Ejecutar el chatbot**:
    ```bash
    python tarea3_gemini_advanced.py
    ```

2.  **Interactuar**:
    *   Escribe tus preguntas o mensajes cuando veas el prompt `💬 Tu pregunta:`.
    *   El asistente mantendrá el contexto de la conversación.

## 🎮 Comandos Disponibles

Durante la ejecución, puedes usar los siguientes comandos especiales:

*   `salir` / `exit`: Termina la sesión y ofrece guardar el historial.
*   `ayuda`: Muestra la lista de comandos disponibles.
*   `info`: Muestra la configuración actual del modelo y estadísticas de uso.
*   `historial`: Muestra un resumen de los mensajes intercambiados en la sesión.
*   `limpiar`: Reinicia la conversación y el historial (olvida el contexto anterior).
*   `exportar`: Guarda la conversación actual en un archivo de texto (`.txt`).
*   `stream`: Alterna entre modo de respuesta en tiempo real (streaming) y respuesta completa.

## 📦 Librerías Principales

*   `google-generativeai`: SDK oficial de Google para acceder a los modelos Gemini.
*   `python-dotenv`: Para cargar variables de entorno desde el archivo `.env`.

## 📄 Estructura del Proyecto

```
.
├── .env                    # Archivo de configuración (crear manualmente)
├── requirements_tarea3.txt # Lista de dependencias
├── tarea3_gemini_advanced.py # Código principal del chatbot
├── venv/                   # Entorno virtual (generado)
└── README.md               # Esta documentación
```
