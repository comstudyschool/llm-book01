# 난수 발생기
import random

# 리스트의 항목중에 랜덤으로 선택
# num = random.choice([1,3,5])

# 1이상부터 100이하 사이의 난수 발생
min = 1
max = 100
num = random.randint(min, max)

# 높다, 낮다 게임
print("::::: 높다 낮다 게임 ::::::")
print("hint", num)

# 시스템이 발생시킨 난수를 5번 시도 내에 맞추기
count = 5
while count > 0 :
    # 1. 사용자 입력
    user_num = int(input(f"사용자 입력({min}~{max}사이): "))
    while user_num < min or user_num > max :
        print("Error: 입력 범위를 초과 하였습니다!")
        user_num = int(input(f"다시 입력({min}~{max}사이): "))
        
    # 2. 사용자 입력값과 num이 같은지 비교
    # 3. 같다면 빙고, 반복중지
    if user_num == num :
        break
    
    # 4. 다르다면 min, max 범위를 줄이고 다시 입력
    if user_num > num :
        max = user_num - 1
        print(f"{user_num}는 너무 큰수입니다.")
    else :
        min = user_num + 1
        print(f"{user_num}는 너무 작은수입니다.")
    
    count -= 1
    print(f"기회는 {count}번 남았습니다")
    
print("결과 안내", "Bingo!!" if count>0 else "실격!!")


print("재시도 하시렵니까?(y/n): ")
