import os
# 중요: 싸이킷런 패키지 설치 (Python을 아나콘다로 설치하면 포함 됨)
# pip install scikit-learn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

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


# 어플리케이션 진입접(Entry point)
if __name__ == "__main__":
    docs = load_docs()
    q = "프로젝트 제출 규칙을 알려줘"
    retrieved = retrieve(q, docs)
    print("[검색된 문서 조각]")
    print(retrieved[0])
