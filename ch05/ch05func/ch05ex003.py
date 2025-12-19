# 함수의 매개변수(arguments)와 반환값(return)
# 매개변수 parameter 또는 arguments라고 한다.
# 반환값은 return value라고 한다. 
# 반환이란 말은 호출 한 곳에 결과 값을 돌려준다는 의미
def maximum(x, y) :
    if x>y:
        return x
    else :
        return y

a = 10
b = 3
maxNum = maximum(a,b) # 인자 a, b가 maximum 함수의 매개변수 x, y에 전달(복사)
print(f"{a}와{b} 더 큰값은 {maxNum}이다.")
