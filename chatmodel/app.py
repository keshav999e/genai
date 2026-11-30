
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

load_dotenv()

app = Flask(__name__)

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

messages = [
    SystemMessage(content="you are a Gen AI expert") 
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()
    prompt = data.get("message", "")

    messages.append(HumanMessage(content=prompt))

    response = model.invoke(messages)

    messages.append(AIMessage(content=response.content))

    return jsonify({
        "response": response.content
    })


if __name__ == "__main__":
    app.run(debug=True)
