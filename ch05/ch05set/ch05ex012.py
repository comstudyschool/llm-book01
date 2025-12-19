# 딕셔너리를 활용한 장르별 평균 평점 계산

movies = [
    {"title": "Inception", "genre": "SF", "rating": 9.0},
    {"title": "Soul", "genre": "Animation", "rating": 8.8},
    {"title": "Dune", "genre": "SF", "rating": 8.4}
]

# print("len: ",  len([m for m in movies if m["genre"] == "SF"]))
sf_len = len([m for m in movies if m["genre"] == "SF"]) # 2
sf_avg = sum(m["rating"] for m in movies if m["genre"] == "SF") / sf_len
# print(f"SF 영화 평균 평점: {sf_avg:.2f}")

genre_scores = {}
for m in movies:
    genre = m["genre"]
    genre_scores.setdefault(genre, []).append(m["rating"])

for g, ratings in genre_scores.items():
    print(f"{g} 평균 평점: {sum(ratings)/len(ratings):.2f}")
    