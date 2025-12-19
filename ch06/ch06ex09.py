# 팩키지 설치: pip install -q openai python-dotenv

from dotenv import load_dotenv
import os
from openai import OpenAI

# .env 파일의 내용을 환경 변수로 로드
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

# 예시: 간단한 모델 호출
response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "user", "content": "안녕하세요, 한 줄로만 인사해 주세요."}
    ],
)

print(response.choices[0].message.content)
