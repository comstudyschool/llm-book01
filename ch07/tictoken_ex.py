from tiktoken import encoding_for_model

encoder = encoding_for_model("gpt-4o-mini")
text = "LLM은 자연어를 이해하고 생성하는 모델입니다."

encoded = encoder.encode(text)
print(encoded)
print("토큰 수:", len(encoded))
