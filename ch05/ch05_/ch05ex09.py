# CRUD : 생성, 검색, 갱신, 삭제
# 입력, 출력, 검색, 수정, 삭제
p_list = [
    {"no": 1, "name":"hong", "phone":"010-1111-1111"},
    {"no": 2, "name":"kim", "phone":"010-1111-1112"},
    {"no": 3, "name":"lee", "phone":"010-1111-1113"},
    {"no": 4, "name":"park", "phone":"010-1111-1114"}
]
seq = 5

while True:
    print("1.입력 2.출력 3.검색 4.수정 5삭제 6.종료")
    no = int(input("선택:") )
    if no == 6 : 
        break
    
    if no<1 or no > 6 :
        print("잘못 입력 했습니다.")
    elif no == 1:
        print("----- 입력 기능 -----")
        name = input("성명: ")
        phone = input("전화번호: ")
        person2 = {
            "no": seq,
            "name": name,
            "phone": phone
        }

        p_list.append(person2)
        seq += 1
        
    elif no == 2:
        print("----- 출력 기능 -----")
        print("%5s %10s %20s" % ("번호","성명","전화번호"))
        for p in p_list:
            print("%5s %10s %20s" % (p["no"],p["name"],p["phone"]))
    elif no == 3:
        print("----- 검색 기능 -----")
    elif no == 4:
        print("----- 수정 기능 -----")
    elif no == 5:
        print("----- 삭제 기능 -----")
    else:
        print("선택사항 없습니다!")