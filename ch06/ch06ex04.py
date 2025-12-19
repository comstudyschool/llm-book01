# 파일 생성 및 내용 쓰기
'''
f = open("test_data.txt", "w", encoding="utf-8")
# 생성된 파일에 내용 쓰기
f.write("프롬프트 엔지니어링 실습 중")
# 열었으면 반드시 닫아야 한다. 
# application이 종료 되지 않고 루프 된다면 close 안하면 기록 완료 안됨.
f.close()
'''
# 파일에 내용 쓰기
with open("test_data.txt", "w", encoding="utf-8") as f:
    f.write("1, hong, 010-1111-1111\n")
    f.write("1, hong, 010-1111-2222\n")
    f.write("1, hong, 010-1111-3333\n")
print("파일 내용 쓰기 완료")
'''
# with open 구문을 이용한 자동 종료
with open("test_data.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)
print("파일 내용 읽기 완료")
'''
with open("test_data.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip()) # 라인의 종결자인 \n 특수문자 제거
