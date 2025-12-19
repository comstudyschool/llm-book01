'''
try:
    f = open("prompt.txt", "r")
    print(f.read())
except:
    print("파일이 없습니다!")
finally:
    print("예외 발생 유무와 상관 없이 실행됨.")
    if f :
        f.close()
'''

try:
    x = int(input("숫자를 입력하세요: "))
    print(10 / x)
except ValueError as e:
    print("숫자가 아닙니다.", str(e))
except ZeroDivisionError as e:
    print("0으로는 나눌 수 없습니다.", e.args[0])
except TypeError as e:
    print("타입이 맞지 않습니다.", e)
finally:
    print("실행 종료시 마무리 하는 영역")
