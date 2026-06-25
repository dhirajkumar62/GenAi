from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
import json

# Load Model
model = ChatMistralAI(
    model="mistral-small-2503"
)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are MovieSage AI.

Your task is:

1. Read the movie paragraph carefully.
2. Extract all important information.
3. Generate a short clean summary.
4. Return ONLY valid JSON.

Return JSON in this format:

{{
  "title":"",
  "genre":"",
  "director":"",
  "main_characters":[],
  "release_year":"",
  "language":"",
  "summary":"",
  "sentiment":"",
  "rating":""
}}

If any information is unavailable, write "Unknown".

Return only JSON.
"""
    ),
    (
        "human",
        """
Movie Paragraph:

{movie_para}
"""
    )
])

chain = prompt | model


def analyze_movie(paragraph):
    response = chain.invoke(
        {
            "movie_para": paragraph
        }
    )

    content = response.content.strip()
    if content.startswith("```json"):
        content = content[7:]
    elif content.startswith("```"):
        content = content[3:]
        
    if content.endswith("```"):
        content = content[:-3]
        
    return content.strip()