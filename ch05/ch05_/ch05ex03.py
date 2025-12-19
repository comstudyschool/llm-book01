import pandas as pd
import matplotlib.pyplot as plt

from matplotlib import font_manager, rc

font_path = "C:/Windows/Fonts/malgun.ttf"
font = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family=font)
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv("content_data.csv")
df['글자수'] = df["본문"].apply(len)
# print(df[['제목','글자수']])
# print("평균 글자 수: ", df["글자수"].mean())

plt.bar(df["제목"], df["글자수"])
plt.xlabel("콘첸츠 제목")
plt.ylabel("글자수")
plt.title("콘첸츠별 본문 길이 비교")
plt.show()