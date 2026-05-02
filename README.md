# Mesa de Ayuda TI — Agente Inteligente con LLM y RAG

Solución de soporte TI universitario basada en agentes de IA, implementada con LangChain, FastAPI y GitHub Models.

## Descripción

Sistema que recibe tickets de soporte TI, los clasifica automáticamente, genera una respuesta basada en documentación institucional mediante un pipeline RAG, y entrega recomendaciones técnicas al equipo TI.

## Tecnologías

- Python 3.14
- FastAPI — API REST
- LangChain — orquestación del pipeline RAG
- Chroma DB — base de datos vectorial
- GitHub Models (Azure Inference API) — LLM y embeddings
- GPT-4o-mini — generación de respuestas
- text-embedding-3-small — embeddings semánticos

## Estructura del proyecto
rag-project/
├── main.py              # API FastAPI con los 3 prompts
├── rag.py               # Pipeline RAG con persistencia
├── data/
│   └── info.txt         # Base de conocimiento institucional
├── frontend_mesa_ayuda.html  # Frontend para pruebas
├── chroma_db/           # Base vectorial (se genera automáticamente)
├── .env                 # Variables de entorno (no incluido en repo)
├── .env.example         # Plantilla de variables de entorno
└── README.md

## Requisitos previos

- Python 3.10 o superior
- Token de GitHub con acceso a GitHub Models
- Cuenta en [github.com/marketplace/models](https://github.com/marketplace/models)

## Instalación

**1. Clonar el repositorio**
```bash
git clone https://github.com/tu-usuario/rag-project.git
cd rag-project
```

**2. Crear entorno virtual**
```bash
python -m venv venv
```

**3. Activar entorno virtual**

Windows:
```powershell
venv\Scripts\Activate.ps1
```

Mac/Linux:
```bash
source venv/bin/activate
```

**4. Instalar dependencias**
```bash
pip install fastapi uvicorn langchain langchain-community langchain-openai langchain-text-splitters chromadb python-dotenv openai
```

**5. Configurar variables de entorno**

Copia el archivo de ejemplo y completa tu token:
```bash
cp .env.example .env
```

Edita `.env`:
OPENAI_BASE_URL="https://models.inference.ai.azure.com"
OPENAI_EMBEDDINGS_URL="https://models.github.ai/inference"
GITHUB_TOKEN="tu_token_aqui"

## Ejecución

**Iniciar el servidor:**
```powershell
venv\Scripts\python -m uvicorn main:app --loop asyncio
```

La primera vez creará automáticamente la base vectorial en `chroma_db/`. Las siguientes veces cargará desde disco.

El servidor quedará disponible en: `http://127.0.0.1:8000`

## Pruebas

**Opción 1 — Frontend visual**

Abre `frontend_mesa_ayuda.html` directamente en el navegador con el servidor corriendo.

**Opción 2 — Swagger UI**

Abre en el navegador:
http://127.0.0.1:8000/docs

**Opción 3 — PowerShell**
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8000/ask" -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"question": "No puedo entrar a mi correo institucional"}' | Select-Object -ExpandProperty Content
```

## Ejemplo de respuesta

```json
{
  "categoria": "acceso",
  "respuesta": "Para recuperar el acceso a tu correo institucional...",
  "recomendaciones_ti": "1. Verificar si la cuenta está bloqueada en el directorio activo..."
}
```

## Regenerar base vectorial

Si modificas `data/info.txt`, elimina la carpeta `chroma_db` y reinicia el servidor:

Windows:
```powershell
Remove-Item -Recurse -Force chroma_db
```

## Consideraciones éticas

Este proyecto utiliza herramientas de IA como apoyo en el desarrollo. Todas las decisiones técnicas, análisis y justificaciones son propias del equipo, conforme a las indicaciones de uso ético de IA de Duoc UC.

## Autores

- Eliecer Salgado
- ISY0101 — Ingeniería de Soluciones con IA
- Duoc UC — 2025