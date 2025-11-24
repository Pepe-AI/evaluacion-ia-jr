# Sistema de Simulación MCP con Gemini (Tarea 2)

Este proyecto implementa una simulación del **Model Context Protocol (MCP)** utilizando la API de Google Gemini. Permite integrar "Context Providers" (proveedores de contexto) que obtienen información de fuentes externas (clima, sistema, base de datos, APIs) y la inyectan en el prompt del modelo para generar respuestas contextualizadas.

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
    pip install -r requirements_tarea2.txt
    ```

## ⚙️ Configuración

El proyecto utiliza variables de entorno para manejar la seguridad de la API Key.

1.  Crea un archivo llamado `.env` en la carpeta `Tarea 2`.
2.  Agrega tu clave de API de Gemini en ese archivo con el siguiente formato:

    ```env
    GOOGLE_API_KEY="TU_CLAVE_API_AQUI"
    ```
    *(También soporta `GEMINI_API_KEY`)*

## 🚀 Uso

### Simulación Básica
Para ejecutar el flujo principal de simulación MCP:

```bash
python Tarea2_MCP.py
```
Este script iniciará un modo interactivo donde podrás hacer preguntas y ver cómo el sistema utiliza el contexto externo.

### Ejemplos Avanzados
Para ver casos de uso más complejos (múltiples APIs, providers personalizados, análisis de datos):

```bash
python ejemplos_avanzados_tarea2.py
```
Se mostrará un menú con 8 ejemplos diferentes para explorar las capacidades del sistema.

## 📦 Librerías Principales

*   `google-generativeai`: SDK oficial de Google para acceder a los modelos Gemini.
*   `requests`: Para realizar peticiones HTTP a APIs externas.
*   `python-dotenv`: Para cargar variables de entorno desde el archivo `.env`.

## 📄 Estructura del Proyecto

```
.
├── .env                        # Archivo de configuración (NO COMPARTIR)
├── .venv/                      # Entorno virtual
├── requirements_tarea2.txt     # Lista de dependencias
├── Tarea2_MCP.py               # Motor MCP y lógica principal
├── ejemplos_avanzados_tarea2.py # Casos de uso y ejemplos
└── README.md                   # Esta documentación
```
