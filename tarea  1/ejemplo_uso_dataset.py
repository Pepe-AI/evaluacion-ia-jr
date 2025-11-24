"""
Script de Ejemplo: Uso del Dataset con Sistema RAG
===================================================

Este script muestra cómo utilizar el dataset de Tecnología y IA
con el sistema RAG desarrollado en la Tarea 1.
"""

# PASO 1: Asegúrate de tener la estructura de carpetas correcta
# proyecto/
# ├── tarea1_rag_gemini.py
# └── docs/
#     ├── 01_que_es_inteligencia_artificial.txt
#     ├── 02_machine_learning_fundamentos.txt
#     ├── 03_redes_neuronales.txt
#     ├── 04_procesamiento_lenguaje_natural.txt
#     └── 05_aplicaciones_ia_industria.txt

# PASO 2: Configura tu API Key de Gemini
# export GEMINI_API_KEY="tu_api_key_aqui"

# PASO 3: Ejecuta el script RAG
# python tarea1_rag_gemini.py

# ============================================================================
# PREGUNTAS DE EJEMPLO PARA PROBAR
# ============================================================================

preguntas_ejemplo = [
    # Preguntas básicas (respuesta en un solo documento)
    "¿Qué es la inteligencia artificial?",
    "¿Cuáles son los tipos de aprendizaje automático?",
    "¿Qué es una red neuronal convolucional?",
    
    # Preguntas intermedias
    "¿Cuál es la diferencia entre IA débil y IA fuerte?",
    "Explica qué es el overfitting y cómo se previene",
    "¿Qué técnicas se usan en procesamiento del lenguaje natural?",
    
    # Preguntas avanzadas (pueden requerir múltiples documentos)
    "¿Cómo se usan las redes neuronales en el procesamiento del lenguaje natural?",
    "¿Qué aplicaciones de machine learning existen en la medicina?",
    "¿Cuáles son los desafíos de implementar IA en la industria?",
    
    # Preguntas específicas
    "¿Qué es BERT y para qué se utiliza?",
    "¿Cómo funciona el mantenimiento predictivo con IA?",
    "¿Qué diferencia hay entre Word2Vec y embeddings contextuales?",
]

# ============================================================================
# MÉTRICAS ESPERADAS
# ============================================================================

print("=" * 70)
print("📊 MÉTRICAS ESPERADAS CON ESTE DATASET")
print("=" * 70)
print()
print("Con el dataset de Tecnología y IA deberías obtener:")
print()
print("✅ Carga de documentos:")
print("   - 5 archivos .txt detectados")
print("   - ~16,300 caracteres totales")
print("   - 0 errores de lectura")
print()
print("✅ Generación de embeddings:")
print("   - 5 embeddings generados exitosamente")
print("   - Dimensión: 768 (Gemini embedding-001)")
print("   - Tiempo estimado: 2-5 segundos")
print()
print("✅ Búsqueda de similitud:")
print("   - Top 3 documentos más relevantes por pregunta")
print("   - Similitud coseno típica: 0.65 - 0.85 para documentos relevantes")
print("   - Tiempo de búsqueda: <100ms")
print()
print("✅ Generación de respuestas:")
print("   - Respuestas contextualizadas y precisas")
print("   - Cita información de los documentos recuperados")
print("   - Tiempo de generación: 1-3 segundos")
print()
print("=" * 70)

# ============================================================================
# EJEMPLO DE FLUJO COMPLETO
# ============================================================================

print("\n" + "=" * 70)
print("🔄 EJEMPLO DE FLUJO COMPLETO")
print("=" * 70)
print()
print("1. Usuario pregunta: '¿Qué es el aprendizaje supervisado?'")
print()
print("2. Sistema genera embedding de la pregunta")
print()
print("3. Busca documentos similares:")
print("   ✓ 02_machine_learning_fundamentos.txt (similitud: 0.82)")
print("   ✓ 01_que_es_inteligencia_artificial.txt (similitud: 0.68)")
print("   ✓ 03_redes_neuronales.txt (similitud: 0.65)")
print()
print("4. Recupera contexto del documento más relevante")
print()
print("5. Envía contexto + pregunta a Gemini LLM")
print()
print("6. Gemini genera respuesta usando el contexto:")
print()
print("   'El aprendizaje supervisado es el tipo más común de Machine")
print("   Learning. El algoritmo aprende de un conjunto de datos etiquetados,")
print("   donde cada ejemplo tiene una entrada y su salida correcta")
print("   correspondiente. Por ejemplo, un sistema que clasifica correos")
print("   como spam o no spam aprende de miles de ejemplos previamente")
print("   clasificados.'")
print()
print("=" * 70)

# ============================================================================
# VALIDACIÓN DEL DATASET
# ============================================================================

import os
from pathlib import Path

def validar_dataset(docs_folder="./docs"):
    """Valida que el dataset esté correctamente instalado"""
    print("\n" + "=" * 70)
    print("🔍 VALIDACIÓN DEL DATASET")
    print("=" * 70)
    
    if not os.path.exists(docs_folder):
        print(f"\n❌ ERROR: La carpeta {docs_folder} no existe")
        print("   Por favor, crea la carpeta y copia los archivos .txt")
        return False
    
    archivos_esperados = [
        "01_que_es_inteligencia_artificial.txt",
        "02_machine_learning_fundamentos.txt",
        "03_redes_neuronales.txt",
        "04_procesamiento_lenguaje_natural.txt",
        "05_aplicaciones_ia_industria.txt"
    ]
    
    print(f"\n📁 Buscando archivos en: {docs_folder}")
    print()
    
    archivos_encontrados = 0
    for archivo in archivos_esperados:
        ruta = os.path.join(docs_folder, archivo)
        if os.path.exists(ruta):
            tamaño = os.path.getsize(ruta)
            print(f"  ✓ {archivo} ({tamaño:,} bytes)")
            archivos_encontrados += 1
        else:
            print(f"  ✗ {archivo} - NO ENCONTRADO")
    
    print()
    print(f"📊 Resultado: {archivos_encontrados}/{len(archivos_esperados)} archivos encontrados")
    
    if archivos_encontrados == len(archivos_esperados):
        print("✅ Dataset completo y listo para usar")
        return True
    else:
        print("⚠️  Dataset incompleto - faltan algunos archivos")
        return False

# Ejecutar validación si se corre el script directamente
if __name__ == "__main__":
    validar_dataset()
    print("\n" + "=" * 70)
    print("🚀 Para ejecutar el sistema RAG:")
    print("   python tarea1_rag_gemini.py")
    print("=" * 70)
