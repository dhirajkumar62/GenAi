from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI






# model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
# res= model.invoke("Hi Chatgpt How are you!")
# print(res.content)

# model=ChatGroq(model='openai/gpt-oss-120b')
# res=model.invoke('tell me about genAi')
# print(res.content)

# model = init_chat_model(
#     "openai/gpt-oss-120b",
#     model_provider="groq"
# )
# res=model.invoke('tell me about LPU')
# print(res.content)

model=ChatMistralAI(model="mistral-small-2603",  temperature=0.1,max_tokens=1000)
res=model.invoke("write a poem Sonnet 18 by William Shakespeare")
print(res.content)




