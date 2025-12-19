# 전역변수(global)와 지역변수(local)
# 지역변수는 함수 내부에 선언되고 함수 내부에서만 접근해서 사용하는 변수.
# 전역변수는 함수 외부에 선언 되고 다른 모든 함수에서 접근 가능한 변수.
# 결론. 함수는 자기 지역성이 있다.

# 전역변수 선언
varC = 1000

def funcA():
    # 전역변수 값 변경. global 키워드로 전역 변수임을 알린다.
    global varC
    
    # 지역변수
    varA = 100
    # 함수 내부에서 지역변수 사용
    print("varA의 값:", varA)
    print("funcA에서 varC값:", varC)
    
    # 전역변수 선언후 값 변경
    varC = 3000    
    
def funcB() :
    # funcB의 지역변수
    varB = 10
    print("funcB에서 varB의 값:", varB)
    # 다른 함수의 지역변수는 접근 불가능
    # print("funcB에서 varA의 값:", varA)
    print("funcB에서 varC값:", varC)

funcA()
funcB()