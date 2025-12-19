# 직접 해 보기
# 두 정수를 입력받아서 더한 결과를 반환하는 함수  add(x, y)를 구현 하라.

def add(x, y) :
    # s = x + y
    return x, y, x + y

a = 3
b = 5
sum_value = add(a, b)

print(f"{a} + {b} = {sum_value}")