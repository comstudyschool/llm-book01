# 팩키지 설치: pip install openai python-dotenv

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
        {"role": "system", "content": "당신은 데이터 분석 전문가입니다. 코드는 주석과 함께 제공해야 합니다."},
        {"role": "user", "content": "리스트의 평균을 계산하는 Python 함수를 작성해줘."}
    ],
)

print(response.choices[0].message.content)
