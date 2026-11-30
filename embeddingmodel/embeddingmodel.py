from langchain_openai import OpenAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
embeddings = OpenAIEmbeddings(
    model='text-embeddings-3-large',
    dimensions=64
)
text = [
    "hello this is gen ai",
    "hello this is test",
    "hello emebdding do fast"
]
vector = embeddings.embed_query("you are going to learn Gen AI")
print(vector)