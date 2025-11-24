# Sistema RAG con Gemini

Este proyecto implementa un sistema de **Retrieval-Augmented Generation (RAG)** utilizando la API de Google Gemini. Permite cargar documentos de texto, generar embeddings para búsqueda semántica y responder preguntas basadas en el contexto de esos documentos.

## 📋 Requisitos Previos

*   Python 3.10 o superior
*   Una API Key de Google Gemini (Google AI Studio)

## 🛠️ Instalación

1.  **Clonar o descargar el proyecto** en tu máquina local.

2.  **Crear un entorno virtual** (recomendado):
    ```bash
    python -m venv .venv
    ```

3.  **Activar el entorno virtual**:
    *   Windows (PowerShell):
        ```powershell
        .\.venv\Scripts\Activate.ps1
        ```
    *   Linux/Mac:
        ```bash
        source .venv/bin/activate
        ```

4.  **Instalar las dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

## ⚙️ Configuración

El proyecto utiliza variables de entorno para manejar la seguridad de la API Key.

1.  Crea un archivo llamado `.env` en la raíz del proyecto (junto a `Tarea1_rag.py`).
2.  Agrega tu clave de API de Gemini en ese archivo con el siguiente formato:

    ```env
    GEMINI_API_KEY="TU_CLAVE_API_AQUI"
    ```

## 🚀 Uso

1.  **Preparar documentos**:
    Coloca los archivos de texto (`.txt`) que quieres que el sistema lea en la carpeta `docs/`.
    *   Si la carpeta no existe, el script intentará leerla y te avisará. Puedes crearla manualmente.

2.  **Ejecutar el sistema**:
    ```bash
    python Tarea1_rag.py
    ```

3.  **Interactuar**:
    *   El sistema cargará los documentos y generará los embeddings.
    *   Luego entrará en un modo interactivo donde podrás escribir tus preguntas.
    *   Escribe `salir` para terminar la sesión.

## 📦 Librerías Principales

*   `google-generativeai`: SDK oficial de Google para acceder a los modelos Gemini.
*   `numpy`: Para cálculos matemáticos y manejo de vectores (similitud coseno).
*   `python-dotenv`: Para cargar variables de entorno desde el archivo `.env`.

## 📄 Estructura del Proyecto

```
.
├── docs/               # Carpeta para tus documentos .txt
├── .env                # Archivo de configuración (NO COMPARTIR)
├── .venv/              # Entorno virtual
├── requirements.txt    # Lista de dependencias
├── Tarea1_rag.py       # Código principal del sistema RAG
└── README.md           # Esta documentación
```
