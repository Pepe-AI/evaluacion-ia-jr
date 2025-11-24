# ⚙️ Configuración Básica del Workflow

## 📋 Requisitos Previos

Antes de comenzar, asegúrate de tener:

- ✅ N8N instalado y corriendo
- ✅ Cuenta de Google (para Google Sheets)
- ✅ Cuenta de email con acceso SMTP (Gmail recomendado)
- ✅ Acceso a la API que deseas monitorear

---

## 🚀 Instalación en 5 Pasos

### **Paso 1: Importar el Workflow**

1. Abre N8N en tu navegador
2. Ve a **Workflows** → **Import from File**
3. Selecciona el archivo `tarea5_workflow.json`
4. Click en **Import**

✅ El workflow aparecerá en tu lista de workflows

---

### **Paso 2: Configurar Google Sheets**

#### 2.1 Crear la Hoja de Cálculo

1. Ve a [Google Sheets](https://sheets.google.com)
2. Crea una nueva hoja de cálculo
3. Nómbrala: **"API Health Monitor Logs"**
4. Crea una pestaña llamada: **"Logs"**
5. En la primera fila, agrega estos encabezados:

```
timestamp | status | api_url | status_code | error_code | error_message | response_time_ms | response_size
```

#### 2.2 seleccionar el nombre de la hoja

1. En el nodo Google Sheets elegir la hoja de cálculo que creaste:


#### 2.3 Conectar Google Sheets a N8N

**En el nodo "Log Error to Google Sheets":**

1. Click en el nodo
2. Click en **Credentials** → **Create New**
3. Selecciona **Google Sheets OAuth2 API**
4. Click en **Connect my account**
5. Autoriza el acceso a Google Sheets
6. Una vez conectado, verás un ✓ verde

**En el campo "Document":**
1. Click en el selector
2. Elige tu spreadsheet de la lista, O
3. Pega el ID manualmente

**En el campo "Sheet":**
1. Selecciona **"Logs"**

**Repite el proceso** para el nodo "Log Success to Google Sheets"

---

### **Paso 3: Configurar Email (SMTP)**

#### Opción A: Usar Gmail (Recomendado)

**3.1 Generar App Password en Google**

1. Ve a: https://myaccount.google.com/apppasswords
2. Inicia sesión con tu cuenta de Gmail
3. En "Select app" → Elige **"Mail"**
4. En "Select device" → Elige **"Other"** y escribe "N8N"
5. Click en **Generate**
6. Copia la contraseña de 16 caracteres (ejemplo: `abcd efgh ijkl mnop`)

**3.2 Configurar en N8N**

En el nodo "Send Alert Email":

1. Click en el nodo
2. Click en **Credentials** → **Create New**
3. Selecciona **SMTP**
4. Configura:
   ```
   Host: smtp.gmail.com
   Port: 587
   Security: TLS
   User: tu_email@gmail.com
   Password: [pega aquí la App Password]
   ```
5. Click en **Save**

**3.3 Actualizar Emails**

En el nodo "Send Alert Email", actualiza:
- **From Email**: `tu_email@gmail.com` (el que configuraste)
- **To Email**: `admin@empresa.com` (email donde recibirás alertas)

#### Opción B: Otro Proveedor SMTP

Si usas otro proveedor (Office 365, SendGrid, etc.):

```
Host: smtp.tu-proveedor.com
Port: 587 (TLS) o 465 (SSL)
User: tu_usuario
Password: tu_contraseña
```

Consulta la documentación de tu proveedor para estos datos.

---

### **Paso 4: Configurar la API a Monitorear**

En el nodo "Check API Health":

1. Click en el nodo
2. En el campo **URL**, cambia:
   ```
   De: https://jsonplaceholder.typicode.com/posts/1
   A:  https://api.tuempresa.com/health
   ```


### **Paso 5: Probar el Workflow**

#### 5.1 Prueba Manual

1. Click en **Execute Workflow** (botón superior derecho)
2. Observa la ejecución:
   - ✅ Verde = Éxito
   - ❌ Rojo = Error
3. Verifica:
   - Que se registre en Google Sheets
   - Que los datos sean correctos

#### 5.2 Probar Escenario de Error

Para verificar que las alertas funcionan:

1. Cambia temporalmente la URL a una inválida:
   ```
   https://api-no-existente-12345.com/test
   ```
2. Ejecuta el workflow
3. Deberías:
   - ✅ Recibir un email de alerta
   - ✅ Ver el error registrado en Google Sheets
4. Restaura la URL correcta

---

## 🎯 Activar el Workflow

Una vez que todo esté configurado y probado:

1. Click en el botón **Active** (esquina superior derecha)
2. El botón se pondrá verde ✓
3. El workflow se ejecutará automáticamente cada hora

---

## 📊 Verificar que Funciona

### Ver Ejecuciones

1. En N8N, ve a **Settings** → **Executions**
2. Verás un historial de todas las ejecuciones
3. Click en cualquiera para ver detalles

### Ver Logs en Google Sheets

1. Abre tu hoja "API Health Monitor Logs"
2. Pestaña "Logs"
3. Verás una nueva fila cada hora con el estado de la API

**Ejemplo de log exitoso:**
```
2025-11-23T10:00:00.000Z | OK | https://api.ejemplo.com | 200 | | | 234 | 1456
```

**Ejemplo de log de error:**
```
2025-11-23T11:00:00.000Z | ERROR | https://api.ejemplo.com | | 500 | Internal Server Error | N/A |
```

---

## 🔧 Configuración Avanzada (Opcional)

### Cambiar la Frecuencia de Ejecución

Por defecto, el workflow se ejecuta cada **1 hora**.

Para cambiar la frecuencia:

1. Click en el nodo **"Schedule Trigger"**
2. Modifica el intervalo:

**Cada 30 minutos:**
```json
{
  "field": "minutes",
  "minutesInterval": 30
}
```

**Cada 6 horas:**
```json
{
  "field": "hours",
  "hoursInterval": 6
}
```

**Cada día a las 8:00 AM:**
```json
{
  "field": "hours",
  "hoursInterval": 1,
  "triggerAtHour": 8,
  "triggerAtMinute": 0
}
```

### Personalizar el Email de Alerta

En el nodo "Send Alert Email", puedes modificar:

- **Subject**: El asunto del correo
- **Message**: El contenido del email

El template actual usa expresiones de N8N para incluir datos dinámicos:
```javascript
{{ $now.toISO() }}                  // Timestamp actual
{{ $json.error?.httpCode }}         // Código de error
{{ $json.error?.message }}          // Mensaje de error
```

---

## ❓ Solución de Problemas Comunes

### ❌ "Error al conectar con Google Sheets"

**Solución:**
1. Ve al nodo de Google Sheets
2. Click en **Credentials**
3. Click en **Reconnect** o **Test**
4. Si falla, elimina la credencial y créala de nuevo

### ❌ "No se envían los emails"

**Solución:**
1. Verifica que usaste una **App Password** (no tu contraseña normal)
2. Confirma que el Host y Puerto son correctos
3. Prueba con `smtp.gmail.com` y puerto `587`
4. Revisa que no haya firewall bloqueando el puerto 587

### ❌ "El workflow no se ejecuta automáticamente"

**Solución:**
1. Verifica que el botón **Active** esté en verde
2. Confirma que N8N esté corriendo (no cerrado)
3. Revisa en **Settings** → **Executions** si hay ejecuciones programadas

### ❌ "Siempre marca como error"

**Solución:**
1. Verifica que la URL de la API sea correcta
2. Confirma que la API no requiera autenticación especial
3. Aumenta el timeout si la API es lenta
4. Verifica que tu servidor N8N tenga acceso a Internet

---

## 📝 Resumen de Credenciales Necesarias

| Servicio | Credencial | Dónde Obtenerla |
|----------|-----------|-----------------|
| **Google Sheets** | OAuth2 | Google Cloud Console (automático en N8N) |
| **Gmail SMTP** | App Password | myaccount.google.com/apppasswords |
| **API a Monitorear** | API Key/Token | Proveedor de la API (si requiere auth) |

---

## 🎯 Checklist de Configuración

Antes de activar el workflow, verifica:

- [ ] Workflow importado en N8N
- [ ] Google Sheets creado con estructura correcta
- [ ] OAuth2 de Google Sheets configurado
- [ ] Spreadsheet ID actualizado en ambos nodos de Sheets
- [ ] Credenciales SMTP configuradas
- [ ] App Password de Gmail generada (si usas Gmail)
- [ ] Emails from/to actualizados en el nodo de email
- [ ] URL de la API objetivo actualizada
- [ ] Prueba manual ejecutada exitosamente
- [ ] Prueba de escenario de error completada
- [ ] Workflow activado (botón verde)

---

## 📞 Soporte Adicional

Si necesitas más información:

- **Manual Completo**: Ver `README_TAREA5.md`
- **Guía Rápida**: Ver `GUIA_RAPIDA_TAREA5.md`
- **Ejemplos Avanzados**: Ver `EJEMPLOS_CONFIGURACION_TAREA5.md`
- **Documentación Técnica**: Ver `DOCUMENTACION_TECNICA_TAREA5.md`

---

## 🚀 ¡Listo para Producción!

Una vez completada esta configuración básica, tu sistema de monitoreo estará:

✅ Verificando tu API cada hora
✅ Enviando alertas cuando haya problemas
✅ Registrando todo en Google Sheets
✅ Funcionando de forma autónoma

---

**Última actualización**: 2025-11-23
**Versión del Workflow**: 1.0.1 (Con fix aplicado)
**Tiempo estimado de configuración**: 10-15 minutos

---

*¡Tu sistema de monitoreo está listo para proteger tu API 24/7!* 🛡️
