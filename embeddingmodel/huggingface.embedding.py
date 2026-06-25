from dotenv import load_dotenv
load_dotenv()

from langchain_huggingface import HuggingFaceEmbeddings

embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
texts=["You said: What are some of the most iconic football fan celebrations around the world?The Poznań is one of football's most visually striking fan celebrations, where entire stadium sections turn their backs to the pitch, link shoulders, and jump in unison."]

vector=embeddings.embed_documents(texts)
print(vector)
print(len(vector))