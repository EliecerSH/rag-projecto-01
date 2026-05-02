from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rag import create_rag

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

db, llm = create_rag()
retriever = db.as_retriever(search_kwargs={"k": 4})

class Question(BaseModel):
    question: str

def clasificar_ticket(texto: str) -> str:
    response = llm.invoke(f"""Actúa como un sistema experto de clasificación de tickets de soporte TI universitario.
Analiza el siguiente ticket y clasifícalo en exactamente una de las categorías: [acceso, plataforma_educativa, conectividad, hardware, otro].
Responde SOLO con la categoría en minúsculas.
Ticket: {texto}""")
    return response.content.strip()

def generar_respuesta(contexto: str, ticket: str) -> str:
    response = llm.invoke(f"""Actúa como agente de soporte TI universitario.
Usa ÚNICAMENTE la información del contexto proporcionado para responder al ticket.
Si la información no es suficiente, indica que se escalará al equipo técnico.
Contexto recuperado: {contexto}
Ticket del usuario: {ticket}
Responde en español, en máximo 3 párrafos, con pasos numerados cuando corresponda.""")
    return response.content

def recomendar_acciones(ticket: str, diagnostico: str) -> str:
    response = llm.invoke(f"""Actúa como experto en soporte TI nivel 2.
Analiza el ticket y el diagnóstico previo, y sugiere hasta 3 acciones técnicas específicas
y ordenadas por prioridad para que el personal TI resuelva el caso.
Ticket: {ticket}
Diagnóstico automático: {diagnostico}""")
    return response.content

@app.post("/ask")
def ask_question(q: Question):
    docs = retriever.invoke(q.question)
    context = "\n".join([doc.page_content for doc in docs])

    categoria = clasificar_ticket(q.question)
    respuesta = generar_respuesta(context, q.question)
    recomendaciones = recomendar_acciones(q.question, respuesta)

    return {
        "categoria": categoria,
        "respuesta": respuesta,
        "recomendaciones_ti": recomendaciones
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)