def room_b_escape_game():
    password = "1234"

    print("B 방에 들어왔습니다. 퀴즈를 풀면 비밀번호를 알 수 있습니다.")

    question = """
티라미수에 주로 쓰는 치즈는 무엇일까요?
(1) 체더 (2) 마스카르포네 (3) 모차렐라:
"""
    while input(question).strip() != "1":
        print("틀렸습니다. 다시 시도하세요.")

    print(f"방 비밀번호는 {password}입니다.")

    while input("비밀번호를 입력하세요: ").strip() != password:
        print("틀렸습니다. 다시 시도하세요.")

    print("정답입니다! B 방을 탈출했습니다.")


# room_b_escape_game()

list = [1,2,3,4,5]

for i in list:
    print(i)

