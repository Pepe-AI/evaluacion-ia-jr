"""
Tarea 2: Simulación de Flujo MCP (Model Context Protocol)
=========================================================

Objetivo: Evaluar capacidad de integrar un protocolo de contexto que permita 
a herramientas externas comunicarse con el modelo.

Este script simula un flujo MCP donde:
- Define context providers que obtienen información de sistemas externos
- El modelo recibe ese contexto como parte del prompt estructurado
- El modelo responde usando tanto el input del usuario como el contexto externo

Modelo utilizado: Google Gemini 2.0 Flash
API: Google Generative AI

Autor: Evaluación Desarrollador IA Jr
Fecha: 2024
"""

import os
import json
import requests
from datetime import datetime
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import google.generativeai as genai
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# =============================================================================
# CONFIGURACIÓN Y CLASES BASE
# =============================================================================

@dataclass
class ContextData:
    """
    Clase para almacenar información de contexto obtenida de providers externos.
    
    Attributes:
        source: Nombre del provider que generó el contexto
        data: Datos obtenidos del provider
        timestamp: Momento en que se obtuvo la información
        metadata: Información adicional sobre el contexto
    """
    source: str
    data: Any
    timestamp: datetime
    metadata: Dict[str, Any] = None


class ContextProvider:
    """
    Clase base abstracta para implementar diferentes tipos de context providers.
    
    Un context provider es responsable de obtener información de una fuente
    externa y formatearla para ser usada por el modelo.
    """
    
    def __init__(self, name: str):
        """
        Inicializa el context provider.
        
        Args:
            name: Nombre identificador del provider
        """
        self.name = name
    
    def get_context(self) -> ContextData:
        """
        Método abstracto que debe ser implementado por cada provider.
        Obtiene información del sistema externo.
        
        Returns:
            ContextData con la información obtenida
        """
        raise NotImplementedError("Cada provider debe implementar get_context()")
    
    def format_for_prompt(self, context: ContextData) -> str:
        """
        Formatea el contexto para ser incluido en el prompt del modelo.
        
        Args:
            context: Datos de contexto a formatear
            
        Returns:
            String formateado listo para incluir en el prompt
        """
        return f"[{context.source}]: {json.dumps(context.data, indent=2)}"


# =============================================================================
# IMPLEMENTACIONES DE CONTEXT PROVIDERS
# =============================================================================

class WeatherContextProvider(ContextProvider):
    """
    Provider que obtiene información meteorológica actual.
    Simula obtener temperatura y condiciones climáticas de una ubicación.
    """
    
    def __init__(self, location: str = "Ciudad de México"):
        """
        Inicializa el provider de clima.
        
        Args:
            location: Ubicación para obtener el clima
        """
        super().__init__("WeatherProvider")
        self.location = location
    
    def get_context(self) -> ContextData:
        """
        Obtiene información meteorológica actual.
        
        En un caso real, esto haría una llamada a una API como OpenWeatherMap.
        Para esta simulación, generamos datos de ejemplo.
        
        Returns:
            ContextData con información del clima
        """
        try:
            # SIMULACIÓN: En producción, aquí haría una llamada real a una API
            # Ejemplo con OpenWeatherMap:
            # api_key = os.getenv("OPENWEATHER_API_KEY")
            # url = f"http://api.openweathermap.org/data/2.5/weather?q={self.location}&appid={api_key}"
            # response = requests.get(url)
            # weather_data = response.json()
            
            # Para esta demostración, usamos datos simulados
            weather_data = {
                "location": self.location,
                "temperature": 22.5,
                "conditions": "Parcialmente nublado",
                "humidity": 65,
                "wind_speed": 15,
                "description": "Día agradable con nubes dispersas"
            }
            
            return ContextData(
                source=self.name,
                data=weather_data,
                timestamp=datetime.now(),
                metadata={"api": "simulated", "location": self.location}
            )
            
        except Exception as e:
            # En caso de error, retornamos contexto vacío con información del error
            return ContextData(
                source=self.name,
                data={"error": str(e), "status": "unavailable"},
                timestamp=datetime.now(),
                metadata={"error": True}
            )


class SystemInfoProvider(ContextProvider):
    """
    Provider que obtiene información del sistema y tiempo actual.
    Proporciona contexto temporal y del ambiente de ejecución.
    """
    
    def __init__(self):
        super().__init__("SystemInfoProvider")
    
    def get_context(self) -> ContextData:
        """
        Obtiene información del sistema actual.
        
        Returns:
            ContextData con información del sistema y tiempo
        """
        now = datetime.now()
        
        system_data = {
            "current_time": now.strftime("%Y-%m-%d %H:%M:%S"),
            "day_of_week": now.strftime("%A"),
            "timezone": "America/Mexico_City",
            "system_status": "operational"
        }
        
        return ContextData(
            source=self.name,
            data=system_data,
            timestamp=now,
            metadata={"type": "system"}
        )


class APIDataProvider(ContextProvider):
    """
    Provider genérico que obtiene datos de una API REST externa.
    Puede ser configurado para consultar diferentes endpoints.
    """
    
    def __init__(self, api_url: str, name: str = "APIProvider"):
        """
        Inicializa el provider de API.
        
        Args:
            api_url: URL del endpoint a consultar
            name: Nombre del provider
        """
        super().__init__(name)
        self.api_url = api_url
    
    def get_context(self) -> ContextData:
        """
        Realiza una petición GET a la API y retorna los datos.
        
        Returns:
            ContextData con la respuesta de la API
        """
        try:
            # Realizar petición a la API externa
            response = requests.get(self.api_url, timeout=5)
            response.raise_for_status()
            
            api_data = response.json()
            
            return ContextData(
                source=self.name,
                data=api_data,
                timestamp=datetime.now(),
                metadata={"url": self.api_url, "status_code": response.status_code}
            )
            
        except requests.exceptions.RequestException as e:
            # Manejo de errores en la petición
            return ContextData(
                source=self.name,
                data={"error": f"Error al consultar API: {str(e)}"},
                timestamp=datetime.now(),
                metadata={"error": True, "url": self.api_url}
            )


class DatabaseContextProvider(ContextProvider):
    """
    Provider que simula obtener información de una base de datos.
    En un caso real, se conectaría a una BD y ejecutaría queries.
    """
    
    def __init__(self):
        super().__init__("DatabaseProvider")
    
    def get_context(self) -> ContextData:
        """
        Simula obtener estadísticas de una base de datos.
        
        Returns:
            ContextData con información simulada de BD
        """
        # SIMULACIÓN: En producción, aquí se haría una conexión real a la BD
        # Ejemplo:
        # conn = psycopg2.connect(database="mydb", user="user", password="pass")
        # cursor = conn.cursor()
        # cursor.execute("SELECT COUNT(*) FROM users")
        # count = cursor.fetchone()[0]
        
        db_data = {
            "total_users": 1523,
            "active_sessions": 47,
            "last_backup": "2024-11-20 23:00:00",
            "database_status": "healthy"
        }
        
        return ContextData(
            source=self.name,
            data=db_data,
            timestamp=datetime.now(),
            metadata={"type": "database_stats"}
        )


# =============================================================================
# MOTOR MCP - INTEGRACIÓN CON EL MODELO
# =============================================================================

class MCPEngine:
    """
    Motor principal que coordina los context providers y el modelo LLM.
    
    Esta clase es el corazón del flujo MCP, responsable de:
    1. Gestionar múltiples context providers
    2. Recopilar contexto de todas las fuentes
    3. Estructurar el prompt con el contexto
    4. Enviar al modelo y obtener respuesta
    """
    
    def __init__(self, model_name: str = "models/gemini-flash-latest", api_key: Optional[str] = None):
        """
        Inicializa el motor MCP.
        
        Args:
            model_name: Nombre del modelo a usar (gemini-2.0-flash-exp, gemini-1.5-pro, etc.)
            api_key: API key de Google Gemini (si no se proporciona, se busca en variables de entorno)
        """
        self.model_name = model_name
        self.providers: List[ContextProvider] = []
        
        # Configurar Google Gemini API
        if api_key:
            genai.configure(api_key=api_key)
            self.api_key = api_key
        else:
            self.api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
            if self.api_key:
                genai.configure(api_key=self.api_key)
        
        if not self.api_key:
            print("⚠️  ADVERTENCIA: No se encontró GOOGLE_API_KEY ni GEMINI_API_KEY")
            print("   El sistema funcionará en modo SIMULACIÓN")
            self.simulation_mode = True
            self.model = None
        else:
            self.simulation_mode = False
            try:
                # Inicializar el modelo de Gemini
                self.model = genai.GenerativeModel(self.model_name)
                print(f"✓ Modelo Gemini '{self.model_name}' inicializado correctamente")
            except Exception as e:
                print(f"⚠️  Error al inicializar modelo: {e}")
                print("   El sistema funcionará en modo SIMULACIÓN")
                self.simulation_mode = True
                self.model = None
    
    def register_provider(self, provider: ContextProvider):
        """
        Registra un nuevo context provider en el sistema.
        
        Args:
            provider: Instancia de un ContextProvider
        """
        self.providers.append(provider)
        print(f"✓ Provider registrado: {provider.name}")
    
    def gather_context(self) -> List[ContextData]:
        """
        Recopila contexto de todos los providers registrados.
        
        Returns:
            Lista de ContextData de todos los providers
        """
        contexts = []
        
        print("\n📡 Recopilando contexto de los providers...")
        
        for provider in self.providers:
            try:
                context = provider.get_context()
                contexts.append(context)
                print(f"  ✓ {provider.name}: Contexto obtenido")
            except Exception as e:
                print(f"  ✗ {provider.name}: Error - {str(e)}")
        
        return contexts
    
    def build_structured_prompt(self, user_input: str, contexts: List[ContextData]) -> str:
        """
        Construye un prompt estructurado que incluye el input del usuario
        y todo el contexto recopilado.
        
        Args:
            user_input: Pregunta o instrucción del usuario
            contexts: Lista de contextos recopilados
            
        Returns:
            Prompt estructurado listo para enviar al modelo
        """
        # Construir sección de contexto
        context_section = "=== CONTEXTO EXTERNO DISPONIBLE ===\n\n"
        
        for context in contexts:
            if "error" not in context.data:
                context_section += f"{context.source}:\n"
                context_section += json.dumps(context.data, indent=2, ensure_ascii=False)
                context_section += f"\n(Obtenido: {context.timestamp.strftime('%H:%M:%S')})\n\n"
        
        # Construir prompt completo
        structured_prompt = f"""Eres un asistente inteligente con acceso a información contextual en tiempo real.

{context_section}

=== INSTRUCCIONES ===
Usa la información de contexto proporcionada arriba para responder de manera más precisa y relevante.
Cuando uses información del contexto, menciona la fuente.
Si el contexto es relevante para la pregunta, incorpóralo naturalmente en tu respuesta.

=== PREGUNTA DEL USUARIO ===
{user_input}

Por favor, proporciona una respuesta considerando tanto tu conocimiento como el contexto externo disponible."""
        
        return structured_prompt
    
    def query_model(self, prompt: str) -> str:
        """
        Envía el prompt al modelo LLM y obtiene la respuesta.
        
        Args:
            prompt: Prompt estructurado a enviar
            
        Returns:
            Respuesta generada por el modelo
        """
        if self.simulation_mode:
            # Modo simulación para cuando no hay API key
            return self._simulate_model_response(prompt)
        
        try:
            # Usar la API de Google Gemini
            generation_config = {
                "temperature": 0.7,
                "top_p": 0.95,
                "top_k": 40,
                "max_output_tokens": 2048,
            }
            
            # Configurar safety settings (opcional)
            safety_settings = [
                {
                    "category": "HARM_CATEGORY_HARASSMENT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
                {
                    "category": "HARM_CATEGORY_HATE_SPEECH",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
                {
                    "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
                {
                    "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
                },
            ]
            
            # Generar respuesta con Gemini
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config,
                safety_settings=safety_settings
            )
            
            # Extraer texto de la respuesta
            if response.text:
                return response.text.strip()
            else:
                # Si no hay texto, puede ser por safety filters
                return f"No se pudo generar respuesta. Razón: {response.prompt_feedback}"
            
        except Exception as e:
            return f"Error al consultar el modelo Gemini: {str(e)}"
    
    def _simulate_model_response(self, prompt: str) -> str:
        """
        Simula una respuesta del modelo cuando no hay API key disponible.
        Útil para testing y demostración.
        
        Args:
            prompt: Prompt que se habría enviado
            
        Returns:
            Respuesta simulada
        """
        return f"""[MODO SIMULACIÓN - Respuesta generada localmente]

He recibido tu pregunta junto con el siguiente contexto externo:
- Información del sistema y tiempo actual
- Datos meteorológicos
- Información de APIs externas

En un entorno de producción con API key configurada, el modelo Google Gemini 2.0 
procesaría toda esta información contextual junto con tu pregunta y generaría una 
respuesta personalizada que incorporaría los datos relevantes del contexto.

El prompt estructurado tiene {len(prompt)} caracteres y contiene toda la 
información de contexto necesaria para una respuesta precisa.

Para activar el modo real:
1. Obtén una API key de Google AI Studio: https://makersuite.google.com/app/apikey
2. Configura la variable de entorno: export GOOGLE_API_KEY='tu-api-key'
3. O configura: export GEMINI_API_KEY='tu-api-key'
4. O pasa el api_key al inicializar MCPEngine
"""
    
    def process_query(self, user_input: str) -> Dict[str, Any]:
        """
        Método principal que procesa una consulta completa del usuario.
        
        Este método orquesta todo el flujo MCP:
        1. Recopila contexto de todos los providers
        2. Construye prompt estructurado
        3. Consulta el modelo
        4. Retorna respuesta con metadata
        
        Args:
            user_input: Pregunta o instrucción del usuario
            
        Returns:
            Diccionario con la respuesta y metadata del proceso
        """
        print("\n" + "="*70)
        print("🚀 INICIANDO FLUJO MCP")
        print("="*70)
        
        # Paso 1: Recopilar contexto
        contexts = self.gather_context()
        
        # Paso 2: Construir prompt estructurado
        print("\n📝 Construyendo prompt estructurado...")
        structured_prompt = self.build_structured_prompt(user_input, contexts)
        
        # Paso 3: Consultar modelo
        print(f"\n🤖 Consultando modelo {self.model_name}...")
        response = self.query_model(structured_prompt)
        
        # Preparar resultado
        result = {
            "user_query": user_input,
            "contexts_used": len(contexts),
            "model": self.model_name,
            "timestamp": datetime.now().isoformat(),
            "response": response,
            "contexts": [
                {
                    "source": ctx.source,
                    "data": ctx.data,
                    "timestamp": ctx.timestamp.isoformat()
                }
                for ctx in contexts
            ]
        }
        
        return result


# =============================================================================
# FUNCIÓN PRINCIPAL Y EJEMPLO DE USO
# =============================================================================

def main():
    """
    Función principal que demuestra el uso del sistema MCP con Google Gemini.
    """
    print("="*70)
    print("SIMULADOR DE FLUJO MCP (Model Context Protocol)")
    print("Powered by Google Gemini 2.5")
    print("="*70)
    print("\nEste script demuestra cómo integrar context providers externos")
    print("con un modelo de lenguaje para proporcionar respuestas contextualizadas.\n")
    
    # Crear instancia del motor MCP
    print("Inicializando Motor MCP con Google Gemini...")
    engine = MCPEngine(model_name="models/gemini-flash-latest")
    
    # Registrar diferentes context providers
    print("\nRegistrando Context Providers:")
    engine.register_provider(WeatherContextProvider("Ciudad de México"))
    engine.register_provider(SystemInfoProvider())
    engine.register_provider(DatabaseContextProvider())
    
    # Ejemplo opcional: Provider de API pública
    # engine.register_provider(
    #     APIDataProvider(
    #         api_url="https://api.coindesk.com/v1/bpi/currentprice.json",
    #         name="CryptoDataProvider"
    #     )
    # )
    
    # Modo interactivo
    print("\n" + "="*70)
    print("MODO INTERACTIVO")
    print("="*70)
    print("\nEscribe 'salir' para terminar el programa\n")
    
    while True:
        try:
            # Obtener input del usuario
            user_input = input("\n💬 Tu pregunta: ").strip()
            
            # Verificar si el usuario quiere salir
            if user_input.lower() in ['salir', 'exit', 'quit']:
                print("\n👋 ¡Hasta luego!")
                break
            
            if not user_input:
                print("⚠️  Por favor ingresa una pregunta válida")
                continue
            
            # Procesar la consulta con el flujo MCP
            result = engine.process_query(user_input)
            
            # Mostrar respuesta
            print("\n" + "="*70)
            print("💡 RESPUESTA")
            print("="*70)
            print(f"\n{result['response']}\n")
            
            # Mostrar metadata (opcional)
            print("\n📊 Metadata:")
            print(f"   • Contextos utilizados: {result['contexts_used']}")
            print(f"   • Modelo: {result['model']}")
            print(f"   • Timestamp: {result['timestamp']}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrumpido por el usuario")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")


# =============================================================================
# PUNTO DE ENTRADA
# =============================================================================

if __name__ == "__main__":
    """
    Punto de entrada del programa.
    
    Ejemplo de uso:
        python tarea2_mcp_context_provider.py
    
    Variables de entorno opcionales:
        GOOGLE_API_KEY o GEMINI_API_KEY: API key de Google Gemini para usar el modelo real
    
    Sin API key, el programa funcionará en modo simulación.
    """
    main()