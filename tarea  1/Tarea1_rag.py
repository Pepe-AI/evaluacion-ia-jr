"""
Tarea 1: Sistema RAG (Retrieval-Augmented Generation) con Gemini
Desarrollador: [Tu Nombre]
Fecha: 2024

Descripción:
Sistema que carga documentos de texto, genera embeddings con Gemini,
busca contexto relevante y genera respuestas usando el modelo LLM de Gemini.
"""

import os
from dotenv import load_dotenv

load_dotenv()  # Carga las variables del archivo .env
import numpy as np
from typing import List, Tuple
import google.generativeai as genai
from pathlib import Path

# ============================================================================
# CONFIGURACIÓN INICIAL
# ============================================================================

# Configurar la API de Gemini con tu clave
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("No se encontró la variable de entorno GEMINI_API_KEY. Por favor configúrala antes de ejecutar.")
genai.configure(api_key=GEMINI_API_KEY)

# Directorio donde están los documentos .txt
DOCS_FOLDER = "./docs"

# Modelos a utilizar
EMBEDDING_MODEL = "models/embedding-001"  # Modelo para embeddings
LLM_MODEL = "gemini-2.5-flash"  # Modelo para generación de respuestas


# ============================================================================
# CLASE PRINCIPAL: Sistema RAG
# ============================================================================

class RAGSystem:
    """
    Sistema RAG completo que maneja:
    - Carga de documentos
    - Generación de embeddings
    - Búsqueda de similitud
    - Generación de respuestas
    """
    
    def __init__(self, docs_folder: str):
        """
        Inicializa el sistema RAG.
        
        Args:
            docs_folder (str): Ruta a la carpeta con documentos .txt
        """
        self.docs_folder = docs_folder
        self.documents = []  # Lista de textos de documentos
        self.doc_names = []  # Nombres de archivos
        self.embeddings = []  # Embeddings de documentos
        
        # Inicializar modelo para generación de respuestas
        self.llm = genai.GenerativeModel(LLM_MODEL)
        
        print(f"✅ Sistema RAG inicializado")
        print(f"📁 Carpeta de documentos: {docs_folder}")
    
    
    def load_documents(self) -> int:
        """
        Carga todos los archivos .txt de la carpeta /docs.
        
        Returns:
            int: Número de documentos cargados
        """
        print(f"\n📂 Cargando documentos desde {self.docs_folder}...")
        
        # Verificar que la carpeta existe
        if not os.path.exists(self.docs_folder):
            raise FileNotFoundError(f"La carpeta {self.docs_folder} no existe")
        
        # Buscar todos los archivos .txt
        txt_files = Path(self.docs_folder).glob("*.txt")
        
        # Leer cada archivo
        for file_path in txt_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    
                    # Solo agregar si el documento tiene contenido
                    if content.strip():
                        self.documents.append(content)
                        self.doc_names.append(file_path.name)
                        print(f"  ✓ {file_path.name} ({len(content)} caracteres)")
            
            except Exception as e:
                print(f"  ✗ Error al leer {file_path.name}: {e}")
        
        print(f"\n✅ Total de documentos cargados: {len(self.documents)}")
        return len(self.documents)
    
    
    def generate_embeddings(self):
        """
        Genera embeddings para todos los documentos usando Gemini.
        Los embeddings se almacenan en memoria (lista).
        """
        print(f"\n🔄 Generando embeddings con {EMBEDDING_MODEL}...")
        
        if not self.documents:
            raise ValueError("No hay documentos cargados. Ejecuta load_documents() primero.")
        
        # Generar embedding para cada documento
        for idx, doc in enumerate(self.documents):
            try:
                # Llamar a la API de Gemini para generar embedding
                result = genai.embed_content(
                    model=EMBEDDING_MODEL,
                    content=doc,
                    task_type="retrieval_document"  # Tipo de tarea: documento
                )
                
                # Extraer el vector de embedding
                embedding = result['embedding']
                self.embeddings.append(embedding)
                
                print(f"  ✓ Embedding {idx+1}/{len(self.documents)}: {self.doc_names[idx]}")
            
            except Exception as e:
                print(f"  ✗ Error generando embedding para {self.doc_names[idx]}: {e}")
                # Agregar embedding vacío para mantener índices sincronizados
                self.embeddings.append(None)
        
        # Filtrar embeddings None
        valid_embeddings = [e for e in self.embeddings if e is not None]
        print(f"\n✅ Embeddings generados: {len(valid_embeddings)}/{len(self.documents)}")
    
    
    def calculate_similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """
        Calcula la similitud coseno entre dos embeddings.
        
        Args:
            embedding1: Primer vector de embedding
            embedding2: Segundo vector de embedding
        
        Returns:
            float: Similitud coseno (0 a 1, donde 1 es más similar)
        """
        # Convertir a arrays de numpy
        vec1 = np.array(embedding1)
        vec2 = np.array(embedding2)
        
        # Calcular similitud coseno: (A·B) / (||A|| * ||B||)
        dot_product = np.dot(vec1, vec2)
        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)
        
        # Evitar división por cero
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        similarity = dot_product / (norm1 * norm2)
        return float(similarity)
    
    
    def find_most_similar(self, query: str, top_k: int = 3) -> List[Tuple[int, float, str]]:
        """
        Busca los documentos más similares a la pregunta del usuario.
        
        Args:
            query (str): Pregunta del usuario
            top_k (int): Número de documentos más relevantes a retornar
        
        Returns:
            List[Tuple[int, float, str]]: Lista de (índice, similitud, nombre_archivo)
        """
        print(f"\n🔍 Buscando documentos similares a: '{query[:50]}...'")
        
        # Generar embedding de la pregunta
        try:
            query_result = genai.embed_content(
                model=EMBEDDING_MODEL,
                content=query,
                task_type="retrieval_query"  # Tipo de tarea: consulta
            )
            query_embedding = query_result['embedding']
        
        except Exception as e:
            print(f"❌ Error generando embedding de la pregunta: {e}")
            return []
        
        # Calcular similitud con cada documento
        similarities = []
        for idx, doc_embedding in enumerate(self.embeddings):
            if doc_embedding is not None:
                similarity = self.calculate_similarity(query_embedding, doc_embedding)
                similarities.append((idx, similarity, self.doc_names[idx]))
        
        # Ordenar por similitud (mayor a menor) y tomar los top_k
        similarities.sort(key=lambda x: x[1], reverse=True)
        top_results = similarities[:top_k]
        
        # Mostrar resultados
        print(f"\n📊 Top {top_k} documentos más relevantes:")
        for idx, (doc_idx, score, doc_name) in enumerate(top_results, 1):
            print(f"  {idx}. {doc_name} (similitud: {score:.4f})")
        
        return top_results
    
    
    def generate_answer(self, query: str, top_k: int = 3) -> str:
        """
        Genera una respuesta a la pregunta usando contexto recuperado.
        
        Args:
            query (str): Pregunta del usuario
            top_k (int): Número de documentos a usar como contexto
        
        Returns:
            str: Respuesta generada por el modelo
        """
        print(f"\n💭 Generando respuesta con {LLM_MODEL}...")
        
        # 1. Encontrar documentos más relevantes
        similar_docs = self.find_most_similar(query, top_k)
        
        if not similar_docs:
            return "❌ No se encontraron documentos relevantes para responder."
        
        # 2. Construir contexto con los documentos recuperados
        context = "\n\n---\n\n".join([
            f"Documento: {self.doc_names[doc_idx]}\n{self.documents[doc_idx]}"
            for doc_idx, _, _ in similar_docs
        ])
        
        # 3. Crear prompt estructurado para el LLM
        prompt = f"""Eres un asistente útil que responde preguntas basándose en documentos proporcionados.

CONTEXTO (documentos relevantes):
{context}

PREGUNTA DEL USUARIO:
{query}

INSTRUCCIONES:
- Responde la pregunta usando ÚNICAMENTE la información del contexto proporcionado
- Si la respuesta no está en el contexto, indica que no tienes esa información
- Sé conciso y preciso
- Cita el documento de referencia si es relevante

RESPUESTA:"""
        
        # 4. Generar respuesta con Gemini
        try:
            response = self.llm.generate_content(prompt)
            answer = response.text
            
            print(f"✅ Respuesta generada exitosamente\n")
            return answer
        
        except Exception as e:
            return f"❌ Error al generar respuesta: {e}"
    
    
    def interactive_mode(self):
        """
        Modo interactivo: permite hacer preguntas en consola.
        """
        print("\n" + "="*70)
        print("🤖 MODO INTERACTIVO - Sistema RAG")
        print("="*70)
        print("Escribe tus preguntas (escribe 'salir' para terminar)\n")
        
        while True:
            # Solicitar pregunta al usuario
            query = input("❓ Tu pregunta: ").strip()
            
            # Salir si el usuario lo solicita
            if query.lower() in ['salir', 'exit', 'quit']:
                print("\n👋 ¡Hasta luego!")
                break
            
            # Ignorar entradas vacías
            if not query:
                continue
            
            # Generar y mostrar respuesta
            print("\n" + "-"*70)
            answer = self.generate_answer(query)
            print(f"\n💡 RESPUESTA:\n{answer}")
            print("-"*70 + "\n")


# ============================================================================
# FUNCIÓN PRINCIPAL
# ============================================================================

def main():
    """
    Función principal que ejecuta el sistema RAG.
    """
    print("="*70)
    print("🚀 SISTEMA RAG CON GEMINI")
    print("="*70)
    
    try:
        # 1. Inicializar el sistema
        rag = RAGSystem(DOCS_FOLDER)
        
        # 2. Cargar documentos
        num_docs = rag.load_documents()
        
        if num_docs == 0:
            print("\n❌ No se encontraron documentos .txt en la carpeta /docs")
            print("   Por favor, agrega archivos .txt a la carpeta y vuelve a ejecutar.")
            return
        
        # 3. Generar embeddings
        rag.generate_embeddings()
        
        # 4. Iniciar modo interactivo
        rag.interactive_mode()
    
    except Exception as e:
        print(f"\n❌ Error fatal: {e}")
        import traceback
        traceback.print_exc()


# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    main()