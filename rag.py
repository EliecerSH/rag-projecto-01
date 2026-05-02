from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
import os

load_dotenv()

CHROMA_PATH = "chroma_db"

def create_rag():
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        openai_api_key=os.getenv("GITHUB_TOKEN"),
        openai_api_base=os.getenv("OPENAI_EMBEDDINGS_URL"),
    )

    if os.path.exists(CHROMA_PATH):
        print("Cargando base vectorial existente...")
        db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
    else:
        print("Creando base vectorial por primera vez...")
        loader = TextLoader("data/info.txt", encoding="utf-8")
        documents = loader.load()
        splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        docs = splitter.split_documents(documents)
        db = Chroma.from_documents(docs, embeddings, persist_directory=CHROMA_PATH)
        db.persist()
        print("Base vectorial guardada.")

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        openai_api_key=os.getenv("GITHUB_TOKEN"),
        openai_api_base=os.getenv("OPENAI_BASE_URL"),
    )

    return db, llm