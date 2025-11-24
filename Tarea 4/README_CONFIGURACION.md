# ⚙️ Configuración Básica - Workflow N8N con Gemini

## 📋 Requisitos Previos

Antes de ejecutar el workflow, necesitas:

1. ✅ **N8N instalado** (local o cloud)
2. ✅ **API Key de Google Gemini** (gratuita)
3. ✅ **Cuenta de Google** (para Sheets)
4. ✅ **Hoja de cálculo de Google Sheets** creada

---

## 🔑 Paso 1: Obtener API Key de Gemini (5 minutos)

### A. Crear API Key

1. Visita: **https://aistudio.google.com/app/apikey**
2. Inicia sesión con tu cuenta de Google
3. Click en **"Create API key"**
4. Selecciona un proyecto existente o crea uno nuevo
5. Copia la API key (empieza con `AIza...`)
6. ⚠️ **Guárdala en un lugar seguro** (no la compartas)

### B. Verificar que funciona

```bash
# Prueba rápida con curl
curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent?key=TU_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"contents":[{"parts":[{"text":"Hello"}]}]}'
```

**Respuesta esperada**: Un JSON con texto generado por Gemini

---

## 📊 Paso 2: Configurar Google Sheets (5 minutos)

### A. Crear la hoja de cálculo

1. Abre **https://sheets.google.com**
2. Click en **"+ Blank"** (hoja en blanco)
3. Nombra la hoja: **"Resúmenes de Comentarios N8N"**

### B. Agregar encabezados

En la **primera fila** (fila 1), agrega estos encabezados:

| A | B | C | D | E | F |
|---|---|---|---|---|---|
| Post ID | Num Comentarios | Resumen | Timestamp | Modelo | Tokens Usados |

### C. Obtener el ID del documento

1. Mira la URL de tu hoja de cálculo
2. Copia el ID (la parte larga entre `/d/` y `/edit`)

```
Ejemplo de URL:
https://docs.google.com/spreadsheets/d/1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms/edit
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                                        ESTE ES TU DOCUMENT ID - Cópialo
```

---

## 🔧 Paso 3: Configurar Credenciales en N8N (10 minutos)

### A. Importar el Workflow

1. Abre N8N en tu navegador
2. Click en el menú **"≡"** (hamburguesa)
3. Selecciona **"Import from File"**
4. Sube el archivo: **`tarea4_flujo_n8n_llm.json`**
5. Click en **"Import"**

### B. Configurar Credencial de Gemini

1. Ve a **Settings** (⚙️) > **Credentials**
2. Click en **"+ New Credential"**
3. Busca y selecciona: **"Http Header Auth"**
4. Configura los campos:

```yaml
Credential Name: Gemini API
Header Name: x-goog-api-key
Header Value: AIzaSy_________________________ (pega tu API key aquí)
```

5. Click en **"Save"**

### C. Configurar Credencial de Google Sheets

1. En **Settings** > **Credentials**
2. Click en **"+ New Credential"**
3. Busca y selecciona: **"Google Sheets OAuth2 API"**
4. Click en **"Connect my account"**
5. Sigue el proceso de autenticación de Google
6. Autoriza los permisos solicitados
7. Click en **"Save"**

---

## 🔗 Paso 4: Conectar Credenciales al Workflow (3 minutos)

### A. Abrir el Workflow

1. En N8N, abre el workflow importado
2. Verás 6 nodos conectados

### B. Configurar Nodo "Resumir con Gemini"

1. Click en el nodo **"Resumir con Gemini"**
2. En la sección **"Authentication"**, selecciona:
   - **Credential Type**: "Predefined Credential Type"
   - **Credential**: Selecciona **"Gemini API"** (la que creaste)
3. ✅ Verifica que el nodo no tenga errores

### C. Configurar Nodo "Guardar en Google Sheets"

1. Click en el nodo **"Guardar en Google Sheets"**
2. Configura los campos:

```yaml
Authentication: OAuth2
Google Account: (selecciona tu cuenta)

Document:
  - Mode: ID
  - Value: (pega aquí tu DOCUMENT ID de Google Sheets)

Sheet:
  - Mode: Name
  - Value: Hoja 1
  
Operation: Append
```

3. ✅ Verifica que pueda acceder a tu hoja

---

## ✅ Paso 5: Probar el Workflow (2 minutos)

### A. Ejecutar Primera Prueba

1. Click en el botón **"Execute Workflow"** (▶️)
2. Observa que cada nodo se ejecute correctamente
3. Deberías ver:
   - ✅ Trigger Manual
   - ✅ Obtener Comentarios API (500 comentarios)
   - ✅ Procesar Comentarios (5 posts agrupados)
   - ✅ Resumir con Gemini (5 resúmenes)
   - ✅ Extraer Resumen (datos formateados)
   - ✅ Guardar en Google Sheets (5 filas nuevas)

### B. Verificar Resultados

1. Abre tu hoja de Google Sheets
2. Deberías ver **5 filas nuevas** con resúmenes
3. Ejemplo de resultado:

| Post ID | Num Comentarios | Resumen | Timestamp | Modelo | Tokens Usados |
|---------|-----------------|---------|-----------|--------|---------------|
| 1 | 5 | Los comentarios discuten principalmente... | 2024-11-23... | gemini-2.0-flash-exp | 420 |
| 2 | 5 | Los usuarios expresan satisfacción... | 2024-11-23... | gemini-2.0-flash-exp | 385 |

---

## 🎯 Resumen de Configuración

### Credenciales Necesarias

| Servicio | Tipo | Dónde Obtenerla | Costo |
|----------|------|-----------------|-------|
| **Google Gemini** | API Key | https://aistudio.google.com/app/apikey | **Gratis** (1500 req/día) |
| **Google Sheets** | OAuth2 | Autenticación en N8N | Gratis |

### IDs Necesarios

| Campo | Dónde Encontrarlo | Formato |
|-------|-------------------|---------|
| **Gemini API Key** | Google AI Studio | `AIzaSy...` |
| **Google Sheet ID** | URL de la hoja | `1BxiMVs0...` |

### Nodos a Configurar

1. ✅ **"Resumir con Gemini"** → Credencial de Gemini
2. ✅ **"Guardar en Google Sheets"** → Credencial de Google + Document ID

---

## 🚨 Troubleshooting Rápido

### ❌ Error: "Invalid API key"

**Problema**: La API key de Gemini no es válida

**Solución**:
1. Verifica que copiaste la clave completa
2. Asegúrate de que empiece con `AIza`
3. Verifica que no tenga espacios al inicio/final
4. Genera una nueva clave si es necesario

### ❌ Error: "Permission denied" (Google Sheets)

**Problema**: N8N no puede acceder a tu hoja

**Solución**:
1. Re-autentica tu cuenta de Google en N8N
2. Verifica que el Document ID sea correcto
3. Asegúrate de que la hoja se llame "Hoja 1" (o actualiza el nombre en el nodo)

### ❌ Error: "Quota exceeded"

**Problema**: Superaste el límite de requests

**Solución**:
- **Gemini**: Espera 1 minuto (límite: 15 req/min)
- **Google Sheets**: Espera 100 segundos (límite: 100 req/100s)

### ❌ Error: "Model not found"

**Problema**: El modelo de Gemini no está disponible

**Solución**:
1. Verifica que usas: `gemini-2.0-flash-exp`
2. Si no funciona, prueba con: `gemini-1.5-flash`

---

## 💡 Tips Importantes

### 🔒 Seguridad

- ❌ **NUNCA** compartas tu API key de Gemini
- ❌ **NUNCA** subas las credenciales a Git/GitHub
- ✅ Usa variables de entorno en producción
- ✅ Rota las API keys cada 90 días

### 💰 Costos

- ✅ **Gemini 2.0 Flash**: Completamente GRATIS
- ✅ Límites: 1500 requests/día, 15 requests/minuto
- ✅ Sin necesidad de tarjeta de crédito
- ✅ Suficiente para desarrollo y pruebas

### 📊 Límites

| Servicio | Límite Gratuito | Límite por Minuto |
|----------|-----------------|-------------------|
| Gemini 2.0 Flash | 1500/día | 15/min |
| Google Sheets API | Ilimitado | 100 req/100s |

---

## 📚 Próximos Pasos

### Una vez configurado:

1. ✅ **Ejecuta el workflow** varias veces para probar
2. 📖 **Lee el README.md** para entender el flujo completo
3. 🔧 **Personaliza el workflow** según tus necesidades
4. 📊 **Monitorea el uso** en Google AI Studio

### Para producción:

1. Considera usar **Schedule Trigger** en lugar de Manual
2. Implementa **manejo de errores** adicional
3. Agrega **notificaciones** por email o Slack
4. Configura **monitoreo** de ejecuciones

---

## 🆘 ¿Necesitas Ayuda?

### Documentación Completa

- 📖 **README.md** - Guía completa del proyecto
- 🔐 **CONFIGURACION_CREDENCIALES.md** - Detalles avanzados de seguridad
- 🚀 **INICIO_RAPIDO.md** - Setup en 10 minutos
- 💡 **EJEMPLOS_USO.md** - Casos de uso y tests

### Recursos Externos

- [Documentación de Gemini](https://ai.google.dev/docs)
- [Documentación de N8N](https://docs.n8n.io/)
- [API de Google Sheets](https://developers.google.com/sheets/api)

---

## ✨ ¡Listo!

Si completaste todos los pasos, tu workflow debería estar funcionando correctamente.

**Tiempo total de configuración**: ~25 minutos  
**Costo**: $0 (completamente gratis)  
**Dificultad**: Fácil

### Verificación Final

- [ ] API key de Gemini obtenida y configurada
- [ ] Google Sheets creada con encabezados
- [ ] Credenciales configuradas en N8N
- [ ] Workflow importado y nodos conectados
- [ ] Prueba ejecutada exitosamente
- [ ] Resultados visibles en Google Sheets

**¡Felicidades! 🎉 Tu workflow está listo para usar.**

---

**Última actualización**: 2024-11-23  
**Versión**: 1.1.0 (Gemini 2.0 Flash)  
**Dificultad**: ⭐⭐ (Fácil)  
**Tiempo**: ~25 minutos
