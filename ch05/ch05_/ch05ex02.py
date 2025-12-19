import pandas as pd

# pandas로 csv를 읽으면 DataFrame 타입으로 읽어 온다.
df = pd.read_csv('content_data.csv')
# print(df.head)
# print(df['작성자'].value_counts())

# print(df[df['날짜'] >= "2025-11-12"]["작성자"])
# recept = df[df['날짜'] >= "2025-11-12"]
# print(recept)
