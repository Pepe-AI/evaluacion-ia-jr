"""
Ejemplos Avanzados de Uso del Sistema MCP
==========================================

Este script muestra diferentes escenarios de uso del sistema MCP
con múltiples configuraciones y casos de uso.

Autor: Evaluación Desarrollador IA Jr
"""

from Tarea2_MCP import (
    MCPEngine, 
    WeatherContextProvider, 
    SystemInfoProvider,
    APIDataProvider,
    DatabaseContextProvider
)


def ejemplo_1_consulta_simple():
    """
    Ejemplo 1: Consulta simple con contexto básico
    
    Demuestra el uso más básico del sistema con providers predeterminados.
    """
    print("\n" + "="*70)
    print("EJEMPLO 1: Consulta Simple con Contexto Básico")
    print("="*70)
    
    # Inicializar motor
    engine = MCPEngine()
    
    # Registrar providers básicos
    engine.register_provider(SystemInfoProvider())
    engine.register_provider(WeatherContextProvider("Madrid"))
    
    # Consulta simple
    pregunta = "¿Qué hora es y cómo está el clima?"
    resultado = engine.process_query(pregunta)
    
    print(f"\n💡 Respuesta: {resultado['response']}\n")


def ejemplo_2_multiples_apis():
    """
    Ejemplo 2: Integración con múltiples APIs externas
    
    Demuestra cómo agregar varios providers de APIs diferentes.
    """
    print("\n" + "="*70)
    print("EJEMPLO 2: Múltiples APIs Externas")
    print("="*70)
    
    engine = MCPEngine()
    
    # Provider de información de criptomonedas
    engine.register_provider(
        APIDataProvider(
            api_url="https://api.coindesk.com/v1/bpi/currentprice.json",
            name="BitcoinPriceProvider"
        )
    )
    
    # Provider de datos aleatorios (para demostración)
    engine.register_provider(
        APIDataProvider(
            api_url="https://jsonplaceholder.typicode.com/users/1",
            name="UserDataProvider"
        )
    )
    
    # Provider de datos ISS (Estación Espacial Internacional)
    engine.register_provider(
        APIDataProvider(
            api_url="http://api.open-notify.org/iss-now.json",
            name="ISSLocationProvider"
        )
    )
    
    # Consulta que puede usar múltiples fuentes
    pregunta = "Dame un resumen de la información disponible"
    resultado = engine.process_query(pregunta)
    
    print(f"\n💡 Respuesta: {resultado['response']}\n")
    print(f"📊 Se usaron {resultado['contexts_used']} fuentes de datos")


def ejemplo_3_contexto_personalizado():
    """
    Ejemplo 3: Context Provider Personalizado
    
    Muestra cómo crear un provider completamente personalizado
    para casos de uso específicos.
    """
    print("\n" + "="*70)
    print("EJEMPLO 3: Context Provider Personalizado")
    print("="*70)
    
    from Tarea2_MCP import ContextProvider, ContextData
    from datetime import datetime
    
    # Definir un provider personalizado
    class InventarioProvider(ContextProvider):
        """
        Provider personalizado que simula un sistema de inventario.
        """
        def __init__(self):
            super().__init__("InventarioEmpresa")
            self.inventario = {
                "laptops": 45,
                "monitores": 89,
                "teclados": 120,
                "ratones": 150,
                "stock_total": 404
            }
        
        def get_context(self) -> ContextData:
            return ContextData(
                source=self.name,
                data=self.inventario,
                timestamp=datetime.now(),
                metadata={"tipo": "inventario", "unidades": "items"}
            )
    
    # Usar el provider personalizado
    engine = MCPEngine()
    engine.register_provider(InventarioProvider())
    engine.register_provider(SystemInfoProvider())
    
    pregunta = "¿Cuántos laptops tenemos en inventario?"
    resultado = engine.process_query(pregunta)
    
    print(f"\n💡 Respuesta: {resultado['response']}\n")


def ejemplo_4_analisis_datos():
    """
    Ejemplo 4: Análisis de datos con contexto
    
    Usa el modelo para analizar datos recopilados de múltiples fuentes.
    """
    print("\n" + "="*70)
    print("EJEMPLO 4: Análisis de Datos Multi-Fuente")
    print("="*70)
    
    engine = MCPEngine()
    
    # Registrar múltiples fuentes de datos
    engine.register_provider(DatabaseContextProvider())
    engine.register_provider(WeatherContextProvider("Barcelona"))
    engine.register_provider(SystemInfoProvider())
    
    # Solicitar un análisis
    pregunta = """
    Analiza toda la información disponible y dame:
    1. Un resumen ejecutivo
    2. Métricas clave
    3. Recomendaciones si aplican
    """
    
    resultado = engine.process_query(pregunta)
    print(f"\n💡 Análisis Completo:\n{resultado['response']}\n")


def ejemplo_5_conversacion_contextual():
    """
    Ejemplo 5: Conversación contextual continua
    
    Demuestra cómo el contexto se mantiene fresco en cada consulta.
    """
    print("\n" + "="*70)
    print("EJEMPLO 5: Conversación Contextual Continua")
    print("="*70)
    
    engine = MCPEngine()
    engine.register_provider(SystemInfoProvider())
    engine.register_provider(WeatherContextProvider())
    
    # Serie de preguntas relacionadas
    preguntas = [
        "¿Qué hora es?",
        "¿Qué día de la semana es?",
        "¿Cómo está el clima?",
        "Basándote en el clima, ¿debería salir a correr?"
    ]
    
    for i, pregunta in enumerate(preguntas, 1):
        print(f"\n📝 Pregunta {i}: {pregunta}")
        resultado = engine.process_query(pregunta)
        print(f"💡 Respuesta: {resultado['response'][:200]}...")
        print("-" * 70)


def ejemplo_6_manejo_errores():
    """
    Ejemplo 6: Manejo de errores en providers
    
    Demuestra cómo el sistema maneja providers que fallan.
    """
    print("\n" + "="*70)
    print("EJEMPLO 6: Resiliencia ante Errores")
    print("="*70)
    
    engine = MCPEngine()
    
    # Provider que funcionará
    engine.register_provider(SystemInfoProvider())
    
    # Provider que fallará (URL inválida)
    engine.register_provider(
        APIDataProvider(
            api_url="https://api-que-no-existe.com/data",
            name="ProviderConError"
        )
    )
    
    # Provider que funcionará
    engine.register_provider(WeatherContextProvider())
    
    # Hacer consulta a pesar del provider fallido
    pregunta = "Dame toda la información disponible"
    resultado = engine.process_query(pregunta)
    
    print(f"\n💡 El sistema funcionó correctamente a pesar del error")
    print(f"   Contextos exitosos: {resultado['contexts_used']}")


def ejemplo_7_comparacion_modelos():
    """
    Ejemplo 7: Comparación entre diferentes modelos de Gemini
    
    Muestra cómo usar diferentes versiones de Gemini con el mismo contexto.
    """
    print("\n" + "="*70)
    print("EJEMPLO 7: Comparación de Modelos Gemini")
    print("="*70)
    
    pregunta = "Explica qué es el cambio climático en 2 párrafos"
    
    # Probar con Gemini 2.0 Flash
    print("\n🤖 Usando Gemini 2.0 Flash:")
    engine_flash = MCPEngine(model_name="gemini-2.0-flash-exp")
    engine_flash.register_provider(SystemInfoProvider())
    resultado_flash = engine_flash.process_query(pregunta)
    print(f"Respuesta: {resultado_flash['response'][:200]}...")
    
    # Probar con Gemini 1.5 Pro
    print("\n🤖 Usando Gemini 1.5 Pro:")
    engine_pro = MCPEngine(model_name="gemini-1.5-pro")
    engine_pro.register_provider(SystemInfoProvider())
    resultado_pro = engine_pro.process_query(pregunta)
    print(f"Respuesta: {resultado_pro['response'][:200]}...")


def ejemplo_8_datos_estructurados():
    """
    Ejemplo 8: Solicitar respuestas en formato estructurado
    
    Demuestra cómo pedir al modelo que responda en JSON u otros formatos.
    """
    print("\n" + "="*70)
    print("EJEMPLO 8: Respuestas Estructuradas")
    print("="*70)
    
    engine = MCPEngine()
    engine.register_provider(SystemInfoProvider())
    engine.register_provider(WeatherContextProvider())
    engine.register_provider(DatabaseContextProvider())
    
    # Solicitar respuesta en formato JSON
    pregunta = """
    Con toda la información contextual disponible, genera un reporte
    en formato JSON con la siguiente estructura:
    {
        "timestamp": "...",
        "sistema": {...},
        "clima": {...},
        "base_datos": {...},
        "status_general": "..."
    }
    """
    
    resultado = engine.process_query(pregunta)
    print(f"\n💡 Respuesta Estructurada:\n{resultado['response']}\n")


# =============================================================================
# MENÚ PRINCIPAL
# =============================================================================

def mostrar_menu():
    """
    Muestra un menú interactivo con todos los ejemplos disponibles.
    """
    print("\n" + "="*70)
    print("EJEMPLOS AVANZADOS - SISTEMA MCP")
    print("="*70)
    print("\nSelecciona un ejemplo para ejecutar:\n")
    print("1. Consulta Simple con Contexto Básico")
    print("2. Integración con Múltiples APIs")
    print("3. Context Provider Personalizado")
    print("4. Análisis de Datos Multi-Fuente")
    print("5. Conversación Contextual Continua")
    print("6. Manejo de Errores y Resiliencia")
    print("7. Comparación de Modelos")
    print("8. Respuestas Estructuradas (JSON)")
    print("9. Ejecutar TODOS los ejemplos")
    print("0. Salir")
    print("\n" + "="*70)


def main():
    """
    Función principal que ejecuta el menú de ejemplos.
    """
    ejemplos = {
        '1': ejemplo_1_consulta_simple,
        '2': ejemplo_2_multiples_apis,
        '3': ejemplo_3_contexto_personalizado,
        '4': ejemplo_4_analisis_datos,
        '5': ejemplo_5_conversacion_contextual,
        '6': ejemplo_6_manejo_errores,
        '7': ejemplo_7_comparacion_modelos,
        '8': ejemplo_8_datos_estructurados
    }
    
    while True:
        mostrar_menu()
        opcion = input("\n👉 Tu elección: ").strip()
        
        if opcion == '0':
            print("\n👋 ¡Hasta luego!")
            break
        
        elif opcion == '9':
            print("\n🚀 Ejecutando TODOS los ejemplos...\n")
            for num, ejemplo_func in ejemplos.items():
                input(f"\nPresiona Enter para ejecutar ejemplo {num}...")
                ejemplo_func()
        
        elif opcion in ejemplos:
            ejemplos[opcion]()
            input("\nPresiona Enter para continuar...")
        
        else:
            print("❌ Opción inválida. Intenta de nuevo.")


if __name__ == "__main__":
    """
    Punto de entrada para los ejemplos avanzados.
    
    Uso:
        python ejemplos_avanzados_tarea2.py
    """
    print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║         EJEMPLOS AVANZADOS - SISTEMA MCP                         ║
    ║                                                                  ║
    ║  Este script demuestra múltiples casos de uso avanzados         ║
    ║  del sistema de Model Context Protocol implementado.            ║
    ║                                                                  ║
    ║  Cada ejemplo muestra diferentes aspectos y capacidades         ║
    ║  del sistema de integración de contexto externo con LLMs.       ║
    ╚══════════════════════════════════════════════════════════════════╝
    """)
    
    main()
