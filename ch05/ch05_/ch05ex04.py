# 리스트 생성
scores = [85,80,90,100,50] # 전체 길이 5, 마지막 index는 4

# 리스트의 모든 내용 출력
# print(scores) # [85, 80, 90, 100, 50]

# 리스트의 요소(item)을 참조(indexing)하기 - 첨자를 이용한 확인
# print(scores[1]) # 80
## print(scores[-1]) # 50

# 반복문을 이용해서 total 누적
total = 0
idx = 0 # index로 사용할 변수 초기화
while idx < len(scores) :
    #print(scores[idx])
    total += scores[idx]
    idx += 1
    
print("total: ", total)