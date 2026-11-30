
from dotenv import load_dotenv
from pathlib import Path
import os

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# Load .env
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

# Get API token
api_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

if not api_token:
    raise ValueError("Hugging Face API token not found!")

# Initialize LLM
llm = HuggingFaceEndpoint(
   repo_id="openai/gpt-oss-120b",
    task="text-generation",
    max_new_tokens=100,
    temperature=0.7,
    huggingfacehub_api_token=api_token
)

# Initialize Chat Model
model = ChatHuggingFace(llm=llm)

# Get response
response = model.invoke("Who are you?")

# Print response
print(response.content)
