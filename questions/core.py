from dotenv import load_dotenv

load_dotenv()
from langchain_groq import ChatGroq
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

response=model.invoke("hello")
print(response.content)