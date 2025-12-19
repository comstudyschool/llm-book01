# 함수 기초 다지기
def hello(word) :
    # print((word + "\n") * 10, end="")
    for i in range(10):
        print(word)


# # 선언된 함수를 호출한다.
# hello("Hello")
# # 다른 기능에 재활용한다.
# hello("world")
# print("Hi")

# 리스트를 활용 한다.
items = ["오징어","꼴뚜기","대구","명태","거북이"]
for i in items :
    hello(i)
