from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("APIKEY")

client = OpenAI(api_key=api_key)

resposta = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Me explique o que é IA."}
    ]
)

print(resposta.choices[0].message.content)