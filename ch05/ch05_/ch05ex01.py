import pandas as pd

data = [
    ["AI 활용 사례", "김하늘", "2025-11-13", "AI가 미디어 산업 전반에 확산되고 있다."],
    ["생성형 AI와 콘텐츠", "이도윤", "2025-11-12", "텍스트, 이미지, 오디오를 자동으로 생성하는 기술이 주목받고 있다."],
    ["AI 교육 혁신", "박지현", "2025-11-10", "학교 현장에서 맞춤형 학습이 가능해지고 있다."],
    ["AI 활용 사례2", "김하늘", "2025-11-14", "AI가 미디어 산업 전반에 확산되고 있다2."]
]

df = pd.DataFrame(data, columns=["제목", "작성자", "날짜", "본문"])
df.to_csv("content_data.csv", index=False)
df

'''
1. 가상환경 만들기
    dir (현재 위치에 가상환경이 생성 되었나 확인)
    python -V
    python -m venv .venv
2. 가상환경 활성화
    dir
    .venv\Scripts\activate
3. 팩키지 설치
    pip list
    pip install dandas matplotlib
4. 소스코드 파일 작성 및 실행
    python ch05ex01.py
'''
