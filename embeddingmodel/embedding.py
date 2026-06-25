from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAIEmbeddings

embeddings=ChatOpenAIEmbeddings(model_name="text-embedding-3-$mail",dimensions=64)


# vector=embeddings.embed_query("You are learning Gen Ai")
# print(vector)


texts=["You are learing genai","python is programming"]
vector=embeddings.embed_documents(texts)
print(vector)

