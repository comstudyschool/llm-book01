# 간단 로또번호 생성기
# 욕심을 버려야 성취한다.

'''
로또번호 생성기 (의사코드)
1. 6번 반복
2. 1~45사이의 랜덤한 숫자를 만든다
3. lotto에 저장한다
4. 결과 출력
'''

import random

lotto = []
for i in range(6):
    num = random.randint(1,45)
    lotto.append(num)
    
print(lotto)

# set 구조를 이용하면 자동으로 중복 제거 됩니다. 
# set 구조를 이용해서 로또번호 생성기를 구현하세요.

lotto = []
while True:
    num = random.randint(1,45)
    lotto.append(num)
    if len(set(lotto)) == 6:
        break

lotto = list(set(lotto))
print(lotto)
