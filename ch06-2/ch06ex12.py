from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
# 디폴트 값으로 api_key 사용 가능.
# .env의 환경변수를 읽어와서 사용 한다.
client = OpenAI()

messages = [
    {"role": "system", "content": "당신은 친절한 Python 코딩 튜터입니다."},
    {"role": "user", "content": "리스트 평균을 계산하는 코드를 작성해줘."}
]

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)

print(response.choices[0].message.content)