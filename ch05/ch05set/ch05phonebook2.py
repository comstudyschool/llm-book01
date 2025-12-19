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
    global nextNo
    print("INPUT".center(60, '-'))
    # 성명, 전화번호 받아서 p_list에 append하기
    p_list.append({
        "no": nextNo,
        "name": input("성명입력:"),
        "phone": input("전화번호입력:")
    })
    nextNo += 1
    print("새 친구 추가 완료!")

def outputFn(title, p_list) :
    print(title.center(60, '-'))
    # 반복을 이용해서 내용을 출력하기
    print("번호 | 성명 | 전화")
    if not p_list :
        print("Error: 출력 할 데이터가 없습니다!")
        return
    for p_dict in p_list:
        print(f"{p_dict['no']} | {p_dict['name']} | {p_dict['phone']}")

def search_names() :
    # 이름으로 검색 해서 해당 행만 저장
    name = input("검색 할 이름:")
    new_list: List[Dict] = []
    if not p_list : 
        print("Error: 출력 할 데이터가 없습니다!")
        return
    for p_dict in p_list:
        if p_dict["name"] == name :
            new_list.append(p_dict)
    return new_list

def searchFn() :
    print("SEARCH".center(60, '-'))
    outputFn("SEARCH RESULT", search_names())

def modifyFn() :
    print("MODIFY".center(60, '-'))
    # 이름으로 검색 후 수정
    # index번호로 수정
    new_list = search_names()
    outputFn("SEARCH RESULT", new_list)
    # 수정 할 no 선택
    # 새 정보 입력
    if not new_list:
        print("검색 내용이 없습니다!")
        return
    
    no = int(input("수정 행 no 입력: "))
    person = None
    for p in new_list:
        if p["no"] == no:
            person = p
    if not person:
        print("선택 한 내용이 없습니다.")
        return
    
    idx = -1
    for index, p_dict in enumerate(p_list):
        if p_dict["no"] == no :
            idx = index
            break
    
    new_name = input("새 이름: ")
    new_phone = input("새 전화번호: ")
    if new_name :
        p_list[idx]["name"] = new_name
    if new_phone :
        p_list[idx]["phone"] = new_phone
    print(f"{p_list[idx]['name']} 내용 수정 완료 되었습니다.")
    outputFn("OUTPUT", p_list)
    

def deleteFn() :
    print("DELETE".center(60, '-'))
    # 이름으로 검색 후 삭제
    # 또는 그냥 index 번호로 삭제
    new_list = search_names()
    outputFn("SEARCH RESULT", new_list)
    # 수정 할 no 선택
    # 새 정보 입력
    if not new_list:
        print("검색 내용이 없습니다!")
        return
    
    no = int(input("삭제 행 no 입력: "))
    person = None
    for p in new_list:
        if p["no"] == no:
            person = p
    if not person:
        print("선택 한 내용이 없습니다.")
        return
    

    for index, p_dict in enumerate(p_list):
        if p_dict["no"] == no :
            del p_list[index]
            break
        
    print(f"삭제 완료 되었습니다.")
    outputFn("OUTPUT", p_list)


def run():
    while True:
        no = menu()
        if no == 1 :
            inputFn() 
        elif no == 2 :
            outputFn("OUTPUT", p_list)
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