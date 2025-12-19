from datetime import datetime
import traceback

def main():
    print("#"*5, "프롬프트 로그 기록기 시작(종료는 공백 입력 후 Enter를 치세요)", "#"*5)
    while True:
        user = input("USER> ").strip()
        if user == "":
            print("종료합니다!")
            break
        
        message = "CHAT_LOG>" + user + "라고 하셨군요. 다음 명령을 입력 해 주세요."
        print(message)
        
        with open("chat_log.txt", "a", encoding="utf-8") as f:
            f.write(message + str(datetime.now()) + "\n")

if __name__ == "__main__":
    main()