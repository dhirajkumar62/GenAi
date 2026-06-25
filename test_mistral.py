import os
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

load_dotenv()
try:
    model = ChatMistralAI(model="mistral-small-2503", temperature=0.7)
    response = model.invoke("Hi")
    print(response.content)
except Exception as e:
    print("ERROR:", e)
