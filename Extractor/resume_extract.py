from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyMuPDFLoader
from Schemas.schema import ResumeSkills

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)

structured_llm = llm.with_structured_output(ResumeSkills)

def extract_resume(path: str):
    loader = PyMuPDFLoader(path)
    docs = loader.load()

    text = "\n".join(doc.page_content for doc in docs)

    return structured_llm.invoke(text)