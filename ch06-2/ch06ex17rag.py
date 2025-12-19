from openai import OpenAI
from dotenv import load_dotenv
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 문서 로딩
def load_docs(path="docs"):
    files = os.listdir(path)
    docs = []
    for f in files:
        with open(os.path.join(path, f), "r", encoding="utf-8") as fp:
            data = fp.read()
            docs.append(data)
    return docs

def retrieve(query, docs, top_k=1):
    # 문서와 룰을 학습하기 위한 TF-IDF 수치 벡터 객체 준비
    vect = TfidfVectorizer()
    tfidf = vect.fit_transform([query] + docs)
    # 코사인 유사도 계산
    scores = cosine_similarity(tfidf[0:1], tfidf[1:]).flatten()
    idx = scores.argsort()[::-1][:top_k]
    return [docs[i] for i in idx]

def rag_answer(question):
    docs = load_docs()
    retrieved = retrieve(question, docs)[0]

    prompt = f"""
			당신은 RAG 기반 답변 생성기입니다.
			아래 '검색 결과' 내용만 바탕으로 정확한 답변을 작성하시오.
			근거 없는 내용을 임의로 만들어내지 마시오.
			
			검색 결과:
			{retrieved}
			
			질문:
			{question}
		"""

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message.content

if __name__ == "__main__":
    q = "프로젝트 제출 규칙을 알려줘"
    print("\n[RAG 기반 답변]")
    print(rag_answer(q))
