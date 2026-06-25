from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()
model = ChatMistralAI(model="mistral-small-2503", temperature=0.7)

history = [
    HumanMessage(content="Hello"),
    AIMessage(content="Hi there!"),
    HumanMessage(content="How are you?")
]
try:
    resp = model.invoke(history)
    print("SUCCESS", resp.content)
except Exception as e:
    print("ERROR", str(e))
