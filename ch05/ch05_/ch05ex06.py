# 월의 날짝수를 저장하는 리스트 준비
days = [31,28,31,30,31,30,31,31,30,31,30,31]
# print(len(days))
# print(days)

# 12달의 요소값을 total에 누적해서 출력
total = 0
# for문 사용
for day in days :
    total += day
    
# print("total:", total)

total = 0
# 4월 ~ 8월까지의 날짜를 for문으로 누적 (힌트: 슬라이싱 기법)
# index는 0~7까지여야 해당 월의 날수를 리스트에서 참조 할 수 있다.
startMonth = 4
endMonth = 8
def method1() :
    total = 0   
    for i in range(startMonth-1, endMonth) :
        total += days[i]
    print(f"{startMonth}부터 {endMonth}까지의 총 날짜는 {total}일입니다.")

def method2() :
    # print(days[startMonth-1: endMonth])
    total = 0
    for day in days[startMonth-1: endMonth] :
        # print(day)
        total += day
    print("total:", total)
    

# 4월 ~ 8월까지의 날짜를 while문을 이용해서 total 누적
total = 0
idx = startMonth - 1
while idx < endMonth :
    # print(days[idx])
    total += days[idx]
    idx += 1

print("total:", total)
