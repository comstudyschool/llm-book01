# 도전 문제
# menu()함수에서 no변수에 새 값을 입력받고 run() 함수에서 입력 받은 값을 확인하기

no = 0

def menu():
    global no
    # 전역 변수 no에 새 값 입력
    no = int(input("선택: "))

def run():
    # no 변수의 값 출력
    print("입력된 no값:", no)


while no != 6 :
    menu()
    run()
