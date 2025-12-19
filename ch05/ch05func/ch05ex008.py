import random

def game() :
    min = 1
    max = 100
    num = random.randint(min, max)
    print("::::: 높다 낮다 게임 ::::::")
    # print("hint", num)
    count = 5
    while count > 0 :
        user_num = int(input(f"사용자 입력({min}~{max}사이): "))
        while user_num < min or user_num > max :
            print("Error: 입력 범위를 초과 하였습니다!")
            user_num = int(input(f"다시 입력({min}~{max}사이): "))
            
        count -= 1
        print(f"기회는 {count}번 남았습니다")
        
        if user_num == num :
            break
        if user_num > num :
            max = user_num - 1
            print(f"{user_num}는 너무 큰수입니다.")
        else :
            min = user_num + 1
            print(f"{user_num}는 너무 작은수입니다.")       
        
    
    print("결과 안내:",f"{6-count}회 시도만에 "+ ("Bingo!!" if count>0 else "실격!!"))

yn = "y"
while yn == 'y':
    game()
    
    yn = input("재시도 하시렵니까?(y/n): ")
    while not (yn == "y" or yn == "n") :
        yn = input("y 또는 n만 입력하세요: ")

print("수고하셨습니다. 다음 기회에 또 만나요^^")
