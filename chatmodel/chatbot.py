# from dotenv import load_dotenv
# load_dotenv()
# from langchain_mistralai import ChatMistralAI
# model = ChatMistralAI(model='mistral-small-2506' , temperature=0.9)
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage , SystemMessage , HumanMessage

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)
messages=[
    SystemMessage(content="you are a funny AI agents")
]
print("-----------welcome type 0 to exit the application----------")
while True:
   
    prompt=input("you : ")
    messages.append(HumanMessage(content=prompt))
    if prompt=="0":
        break
    

    response=model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot:", response.content)
print(messages)