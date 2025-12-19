# 전화번호부 미니 프로젝트
from typing import List, Dict

p_list: List[Dict] = [
    {"no": 1, "name": "user01", "phone":"010-1111-1111"},
    {"no": 2, "name": "user02", "phone":"010-1111-2222"},
    {"no": 3, "name": "user03", "phone":"010-1111-3333"}
]
nextNo = 4

def menu() :
    print("-"*60)
    print("1)INPUT 2)OUTPUT 3)SEARCH 4)MODIFY 5)DELETE 6)END".center(60))
    print("-"*60)
    no = int(input("메뉴 선택: "))
    # 유효성 검사
    while no<1 or no>6 :
        print("Error: 선택 범위를 초과 했습니다!")
        no = int(input("다시 선택: "))
    return no

# 헝가리언 표기법 ns_input, BJInput 
# (뱀표기법(Python), 낙타봉표기법(Java))
def inputFn() :
    print("INPUT".center(60, '-'))

def outputFn() :
    print("OUTPUT".center(60, '-'))

def searchFn() :
    print("SEARCH".center(60, '-'))

def modifyFn() :
    print("MODIFY".center(60, '-'))

def deleteFn() :
    print("DELETE".center(60, '-'))



def run():
    while True:
        no = menu()
        if no == 1 :
            inputFn() 
        elif no == 2 :
            outputFn()
        elif no == 3 :
            searchFn()   
        elif no == 4 :
            modifyFn()
        elif no == 5 :
            deleteFn()
        elif no == 6 :
            break
        else :
            print("Error: 해당사항 없습니다!")
            

def main() :
    print(":"*60)
    print("Phone Book".center(60))
    print(":"*60)
    run()
    print("프로세스 종료!")
    

if __name__ == "__main__" :
    main()