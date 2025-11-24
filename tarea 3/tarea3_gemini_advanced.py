"""
Tarea 3: Integración Directa con Modelo de Lenguaje (Google Gemini)
Versión Mejorada con soporte .env

Este script permite la interacción con Google Gemini a través de su API,
con soporte para configuración mediante archivo .env y funcionalidades mejoradas.

Autor: Candidato Desarrollador IA Jr
Fecha: Noviembre 2024
"""

import os
import sys
from typing import Optional, Dict, List
from datetime import datetime
from pathlib import Path

try:
    import google.generativeai as genai
except ImportError:
    print("❌ Error: El módulo 'google-generativeai' no está instalado.")
    print("Por favor ejecuta: pip install google-generativeai")
    sys.exit(1)

try:
    from dotenv import load_dotenv
    DOTENV_AVAILABLE = True
except ImportError:
    DOTENV_AVAILABLE = False
    print("⚠ Advertencia: python-dotenv no está instalado. No se podrá cargar archivo .env")
    print("Para instalarlo: pip install python-dotenv\n")


class ConversationHistory:
    """
    Clase para gestionar el historial de conversaciones.
    Permite guardar y cargar conversaciones de sesiones anteriores.
    """
    
    def __init__(self, max_history: int = 50):
        """
        Inicializa el gestor de historial.
        
        Args:
            max_history (int): Número máximo de mensajes a mantener en historial
        """
        self.messages: List[Dict[str, str]] = []
        self.max_history = max_history
    
    def add_message(self, role: str, content: str):
        """
        Añade un mensaje al historial.
        
        Args:
            role (str): 'user' o 'assistant'
            content (str): Contenido del mensaje
        """
        self.messages.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        
        # Mantener solo los últimos max_history mensajes
        if len(self.messages) > self.max_history:
            self.messages = self.messages[-self.max_history:]
    
    def get_summary(self) -> str:
        """
        Obtiene un resumen del historial.
        
        Returns:
            str: Resumen formateado del historial
        """
        total = len(self.messages)
        user_msgs = sum(1 for m in self.messages if m["role"] == "user")
        assistant_msgs = sum(1 for m in self.messages if m["role"] == "assistant")
        
        return (
            f"Total de mensajes: {total}\n"
            f"Mensajes del usuario: {user_msgs}\n"
            f"Respuestas del asistente: {assistant_msgs}"
        )
    
    def clear(self):
        """Limpia todo el historial."""
        self.messages.clear()
    
    def export_to_file(self, filename: str):
        """
        Exporta el historial a un archivo de texto.
        
        Args:
            filename (str): Nombre del archivo de salida
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("HISTORIAL DE CONVERSACIÓN\n")
                f.write("=" * 80 + "\n\n")
                
                for msg in self.messages:
                    role_label = "👤 USUARIO" if msg["role"] == "user" else "🤖 ASISTENTE"
                    f.write(f"{role_label} [{msg['timestamp']}]:\n")
                    f.write(f"{msg['content']}\n")
                    f.write("-" * 80 + "\n\n")
            
            print(f"✓ Historial exportado a: {filename}")
        except Exception as e:
            print(f"❌ Error al exportar historial: {e}")


class GeminiChatbotAdvanced:
    """
    Clase mejorada para gestionar la interacción con Google Gemini.
    Incluye soporte para configuración desde .env y gestión de historial.
    
    Attributes:
        api_key (str): Clave de API de Google
        model_name (str): Nombre del modelo a utilizar
        model: Instancia del modelo generativo
        chat: Sesión de chat activa
        history: Gestor de historial de conversaciones
    """
    
    def __init__(
        self, 
        api_key: Optional[str] = None, 
        model_name: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None
    ):
        """
        Inicializa el chatbot con Gemini.
        
        Args:
            api_key (str, optional): API key de Google
            model_name (str, optional): Nombre del modelo Gemini
            temperature (float, optional): Temperatura de generación
            max_tokens (int, optional): Máximo de tokens en la respuesta
        """
        # Cargar variables de entorno desde .env si está disponible
        if DOTENV_AVAILABLE:
            env_path = Path('.env')
            if env_path.exists():
                load_dotenv()
                print("✓ Archivo .env cargado correctamente")
        
        # Obtener configuración desde parámetros, .env o valores por defecto
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY')
        self.model_name = model_name or os.getenv('GEMINI_MODEL_NAME', 'gemini-2.5-flash-exp')
        
        # Parámetros de configuración con valores por defecto
        config_temperature = temperature or float(os.getenv('GEMINI_TEMPERATURE', '0.7'))
        config_max_tokens = max_tokens or int(os.getenv('GEMINI_MAX_TOKENS', '2048'))
        
        # Validar API key
        if not self.api_key:
            raise ValueError(
                "❌ No se encontró la API key. Por favor:\n"
                "1. Crea un archivo .env con GOOGLE_API_KEY=tu_api_key, o\n"
                "2. Establece la variable de entorno GOOGLE_API_KEY, o\n"
                "3. Pasa la API key como parámetro al constructor\n\n"
                "Obtén tu API key en: https://makersuite.google.com/app/apikey"
            )
        
        # Configurar la API de Google Generative AI
        genai.configure(api_key=self.api_key)
        
        # Configuración de generación
        self.generation_config = {
            "temperature": config_temperature,
            "top_p": 0.95,
            "top_k": 40,
            "max_output_tokens": config_max_tokens,
        }
        
        # Configuración de seguridad
        self.safety_settings = [
            {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
            {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
            {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
            {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
        ]
        
        # Inicializar el modelo
        try:
            self.model = genai.GenerativeModel(
                model_name=self.model_name,
                generation_config=self.generation_config,
                safety_settings=self.safety_settings
            )
            print(f"✓ Modelo {self.model_name} inicializado correctamente")
        except Exception as e:
            raise Exception(f"❌ Error al inicializar el modelo: {str(e)}")
        
        # Iniciar sesión de chat
        self.chat = self.model.start_chat(history=[])
        
        # Inicializar gestor de historial
        self.history = ConversationHistory()
        
        # Contador de tokens usados (aproximado)
        self.total_tokens_used = 0
    
    def send_message(self, user_input: str, stream: bool = False) -> str:
        """
        Envía un mensaje al modelo y obtiene la respuesta.
        
        Args:
            user_input (str): Pregunta o mensaje del usuario
            stream (bool): Si True, muestra la respuesta en streaming
            
        Returns:
            str: Respuesta generada por el modelo
        """
        try:
            # Registrar mensaje del usuario en historial
            self.history.add_message("user", user_input)
            
            # Enviar mensaje y obtener respuesta
            if stream:
                # Modo streaming (muestra respuesta progresivamente)
                response = self.chat.send_message(user_input, stream=True)
                full_response = ""
                
                print("\n🤖 Respuesta: ", end="", flush=True)
                for chunk in response:
                    if chunk.text:
                        print(chunk.text, end="", flush=True)
                        full_response += chunk.text
                print()  # Nueva línea al final
                
                response_text = full_response
            else:
                # Modo normal (respuesta completa)
                response = self.chat.send_message(user_input)
                response_text = response.text
            
            # Registrar respuesta en historial
            self.history.add_message("assistant", response_text)
            
            # Estimar tokens usados (aproximación: 1 token ≈ 4 caracteres)
            self.total_tokens_used += len(user_input + response_text) // 4
            
            return response_text
            
        except Exception as e:
            error_msg = f"❌ Error al procesar el mensaje: {str(e)}"
            print(error_msg)
            raise Exception(error_msg)
    
    def format_response(self, question: str, answer: str, show_stats: bool = False) -> str:
        """
        Formatea la respuesta para presentación al usuario.
        
        Args:
            question (str): Pregunta original del usuario
            answer (str): Respuesta del modelo
            show_stats (bool): Si True, muestra estadísticas adicionales
            
        Returns:
            str: Respuesta formateada
        """
        separator = "=" * 80
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        formatted = f"\n{separator}\n"
        formatted += f"📝 PREGUNTA [{timestamp}]:\n"
        formatted += f"{separator}\n"
        formatted += f"{question}\n\n"
        formatted += f"{separator}\n"
        formatted += f"🤖 RESPUESTA DE GEMINI:\n"
        formatted += f"{separator}\n"
        formatted += f"{answer}\n"
        formatted += f"{separator}\n"
        
        if show_stats:
            word_count = len(answer.split())
            char_count = len(answer)
            formatted += f"\n📊 Estadísticas:\n"
            formatted += f"   Palabras: {word_count} | Caracteres: {char_count}\n"
            formatted += f"   Tokens estimados: ~{char_count // 4}\n"
            formatted += f"{separator}\n"
        
        return formatted
    
    def get_model_info(self) -> Dict[str, any]:
        """
        Obtiene información completa del modelo y configuración.
        
        Returns:
            dict: Información detallada del modelo
        """
        return {
            "modelo": self.model_name,
            "temperatura": self.generation_config["temperature"],
            "max_tokens": self.generation_config["max_output_tokens"],
            "top_p": self.generation_config["top_p"],
            "top_k": self.generation_config["top_k"],
            "tokens_usados_sesion": self.total_tokens_used,
            "mensajes_en_historial": len(self.history.messages)
        }
    
    def reset_chat(self):
        """Reinicia la sesión de chat y el historial."""
        self.chat = self.model.start_chat(history=[])
        self.history.clear()
        print("✓ Sesión de chat y historial reiniciados")


def print_welcome_message():
    """Muestra mensaje de bienvenida mejorado."""
    print("\n" + "=" * 80)
    print("🚀 CHATBOT CON GOOGLE GEMINI - Versión Mejorada")
    print("=" * 80)
    print("Bienvenido al asistente de IA con Google Gemini")
    print("\n📋 Comandos disponibles:")
    print("  • 'salir' / 'exit'  - Terminar el programa")
    print("  • 'info'            - Ver información del modelo")
    print("  • 'limpiar'         - Limpiar historial de conversación")
    print("  • 'historial'       - Ver resumen del historial")
    print("  • 'exportar'        - Guardar conversación en archivo")
    print("  • 'stream'          - Activar/desactivar modo streaming")
    print("  • 'ayuda'           - Mostrar esta lista de comandos")
    print("=" * 80 + "\n")


def print_help():
    """Muestra ayuda detallada de comandos."""
    print("\n" + "=" * 80)
    print("📖 AYUDA - COMANDOS DISPONIBLES")
    print("=" * 80)
    print("\n🔹 Comandos básicos:")
    print("   salir / exit    : Termina el programa")
    print("   ayuda / help    : Muestra esta ayuda")
    print("\n🔹 Información:")
    print("   info            : Muestra configuración del modelo")
    print("   historial       : Resumen de mensajes de la sesión")
    print("\n🔹 Gestión:")
    print("   limpiar         : Reinicia la conversación")
    print("   exportar        : Guarda el historial en archivo .txt")
    print("   stream          : Activa/desactiva respuestas en tiempo real")
    print("\n🔹 Uso:")
    print("   - Escribe tu pregunta normalmente")
    print("   - El modelo mantiene contexto de la conversación")
    print("   - Usa preguntas claras para mejores resultados")
    print("=" * 80 + "\n")


def main():
    """Función principal con interfaz mejorada."""
    
    print_welcome_message()
    
    # Inicializar chatbot
    try:
        chatbot = GeminiChatbotAdvanced()
        
        # Mostrar configuración inicial
        info = chatbot.get_model_info()
        print("📊 Configuración actual:")
        print(f"   Modelo: {info['modelo']}")
        print(f"   Temperatura: {info['temperatura']}")
        print(f"   Max tokens: {info['max_tokens']}\n")
        
    except ValueError as ve:
        print(f"\n{ve}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error al inicializar: {e}\n")
        sys.exit(1)
    
    # Variables de control
    conversation_count = 0
    stream_mode = False
    
    # Loop principal
    while True:
        try:
            # Solicitar entrada
            user_input = input("\n💬 Tu pregunta: ").strip()
            
            # Comando: Salir
            if user_input.lower() in ['salir', 'exit', 'quit']:
                print("\n👋 ¡Gracias por usar el chatbot con Gemini!")
                
                # Ofrecer guardar historial antes de salir
                if conversation_count > 0:
                    save = input("\n¿Deseas guardar el historial antes de salir? (s/n): ").lower()
                    if save == 's':
                        filename = f"historial_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                        chatbot.history.export_to_file(filename)
                
                print("=" * 80 + "\n")
                break
            
            # Comando: Ayuda
            if user_input.lower() in ['ayuda', 'help']:
                print_help()
                continue
            
            # Comando: Info
            if user_input.lower() == 'info':
                info = chatbot.get_model_info()
                print("\n📊 Información del modelo:")
                for key, value in info.items():
                    print(f"   {key}: {value}")
                continue
            
            # Comando: Historial
            if user_input.lower() == 'historial':
                print("\n📜 Resumen del historial:")
                print(chatbot.history.get_summary())
                continue
            
            # Comando: Limpiar
            if user_input.lower() == 'limpiar':
                chatbot.reset_chat()
                conversation_count = 0
                continue
            
            # Comando: Exportar
            if user_input.lower() == 'exportar':
                if conversation_count > 0:
                    filename = f"historial_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    chatbot.history.export_to_file(filename)
                else:
                    print("⚠ No hay conversación para exportar")
                continue
            
            # Comando: Stream
            if user_input.lower() == 'stream':
                stream_mode = not stream_mode
                estado = "activado" if stream_mode else "desactivado"
                print(f"✓ Modo streaming {estado}")
                continue
            
            # Validar entrada
            if not user_input:
                print("⚠ Por favor ingresa una pregunta válida")
                continue
            
            # Procesar pregunta
            if not stream_mode:
                print("\n⏳ Procesando tu pregunta...")
                response = chatbot.send_message(user_input, stream=False)
                formatted_output = chatbot.format_response(user_input, response, show_stats=True)
                print(formatted_output)
            else:
                # En modo streaming, la respuesta se muestra progresivamente
                response = chatbot.send_message(user_input, stream=True)
                print()  # Espacio adicional
            
            conversation_count += 1
            print(f"💬 Mensajes en esta sesión: {conversation_count}")
            
        except KeyboardInterrupt:
            print("\n\n⚠ Interrupción detectada")
            print("\n👋 ¡Hasta pronto!")
            print("=" * 80 + "\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Intenta de nuevo o escribe 'salir' para terminar")


if __name__ == "__main__":
    """
    Punto de entrada del script mejorado.
    
    Requisitos:
        - Python 3.8+
        - google-generativeai (pip install google-generativeai)
        - python-dotenv (opcional, pip install python-dotenv)
        - Archivo .env con GOOGLE_API_KEY o variable de entorno configurada
    
    Uso:
        python tarea3_gemini_advanced.py
    """
    main()
