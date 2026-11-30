
from dotenv import load_dotenv
from pathlib import Path
from langchain.chat_models import init_chat_model

# Load environment variables
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

# Initialize Groq model
model = init_chat_model(
    "openai/gpt-oss-120b",
    model_provider="groq",
    temperature=0.7
)

# Send prompt
response = model.invoke("Give me a paragraph on Machine Learning")

# Print response
print(response.content)
