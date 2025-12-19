print(":"*25, end=" ")
print("Phone Book ", end="")
print(":"*25)

'''
1. 선택 메뉴 만들기
2. 제어문을 이용해서 선택 번호의 기능 분기
3. 반복 되도록 한다.
'''

# 데이터
p_list = [
    {"no":1, "name":"user1", "phone":"010-0000-0000"},
    {"no":2, "name":"user2", "phone":"010-0000-0001"},
    {"no":3, "name":"user3", "phone":"010-0000-0002"}
]
nextNo = 4

def menuFn(menuItems):
    for i, item in enumerate(menuItems) :
        print(i+1,".",item, sep="", end="  ")
    no = int(input("\nChoice:") )
    # 입력 범위 체크
    while no < 1 or no > len( menuItems) :
        print("메뉴에 없는 번호가 선택되었습니다. ")
        no = int(input("다시 입력:") )
        
    # 함수 실행 후 결과를 돌려준다.
    return no

# 함수 내부의 no 변수 접근 불가능.
# 함수는 선언부, 호출부가 있다. 호출 하지 않으면 함수 실행 안한다.
def run(no):
    global nextNo
    if no == 1:
        print("--- 입력 기능 실행 ---")
        # 이름, 전화번호를 입력 받아서 리스트에 딕셔너리로 담아주기.
        name = input("성명입력: ")
        phone = input("전화번호입력: ")
        p_list.append({
            "no": nextNo,
            "name": name,
            "phone": phone
        })
        # 함수에서 전역변수 수정 하기위해서 먼저 global 선언 필요.
        nextNo += 1
        
    elif no == 2:
        print("--- 출력 기능 실행 ---")
        print("번호 | 이름 | 연락처")
        for p in p_list:
            print("%s | %s | %s" % tuple(p.values()))
    
    elif no == 3:
        print("--- 검색 기능 실행 ---")
    
    elif no == 4:
        print("--- 수정 기능 실행 ---")
    
    elif no == 5:
        print("--- 삭제 기능 실행 ---")


menuItems = ["INPUT","OUTPUT","SEARCH","MODIFY","DELETE","END"]
while True:
    no = menuFn(menuItems)
    if no == 6 : 
        print("감사합니다!")
        break
    # 식행 기능 호출
    run(no)
