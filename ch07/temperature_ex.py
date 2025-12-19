'''
from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client = OpenAI()

question = "AI가 사회를 어떻게 변화시킬까요?"

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[{"role": "user", "content": question}],
    temperature=0.7,
)

print(response.choices[0].message.content)
'''

from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client = OpenAI()

question = "AI가 사회를 어떻게 변화시킬까요? (3줄로 요약 해줘)"

for temp in [0.0, 0.7, 1.2]:
    print(f"\n=== temperature = {temp} ===\n")

    reply = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": question}],
        temperature=temp,
    )

    print(reply.choices[0].message.content)

