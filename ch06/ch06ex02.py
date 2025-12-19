# openai, python-dotenv 패키지를 먼저 설치 해야 한다.
# 오늘의 명언: 공부의 시작은 반복이다(쿵푸 하듯이)
# 질문이 공부 (궁금하지 않은것은 학습 효과도 없다)

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

model = "gpt-4.1-mini"
# message = [{"role":"user", "content":"안녕하세요. 한줄로 인사해 주세요."}]
message = [
    {"role": "system", "content": "당신은 친절한 Python 코딩 튜터입니다."},
    {"role": "user", "content": "리스트 평균을 계산하는 코드를 작성해줘."}
]

response = client.chat.completions.create(model=model, messages=message)
print(response.choices[0].message.content)