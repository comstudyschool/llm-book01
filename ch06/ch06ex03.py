from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

with open("prompt.txt", "r", encoding="utf-8") as f:
    prompt = f.read()
    
messages = [
    {"role": "system", "content": "당신은 데이터 분석을 가르치는 교수입니다."},
    {"role": "user", "content": prompt}
]
    
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)

output = response.choices[0].message.content
print(output)

with open("response.txt", "w", encoding="utf-8") as f:
    f.write(output)
