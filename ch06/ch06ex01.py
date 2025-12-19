# OpenAI 모듈 ApiKey 테스트 
# 먼저 가상환경에서 실습 하는것이 좋다. 
# py --3.12 -m venv .vevn
# 또는 python -m venv .vevn
# 가상환경 활성화: .venv\Scrtips\activate
# openai 팩키지 설치 되어야 가능
# pip install openai

# .env 파일에 저장된 키값 사용하기
# 먼저 python-dotenv 패키지 설치: pip install python-dotenv
from dotenv import load_dotenv
import os
from openai import OpenAI

# 매우중요!: 먼저 load_dotenv 실행 - .env파일의 내용 읽기
load_dotenv()
# 환경변수 .evn파일에서 해당 환경변수 읽기
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

response = client.responses.create(
    model="gpt-5-mini",
    input="부동산 투자 전망 좋은 곳 알려줘 (한줄 요약)",
    store=True
)

print(response.output_text)
