from calculator import add, subtract, multiply, divide

# 연산자와 함수를 연결해 둔 표
OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def main():
    print("=======================")
    print("=== 사칙연산 계산기 ===")
    print("=======================")
    print("종료하려면 첫 번째 숫자 자리에 q를 입력하세요.\n")

    while True:
        first = input("첫 번째 숫자: ")
        if first == "q":
            print("계산기를 종료합니다.")
            break

        op = input("연산자 (+, -, *, /): ")
        second = input("두 번째 숫자: ")

        # 입력값 검사
        if op not in OPERATIONS:
            print("지원하지 않는 연산자입니다.\n")
            continue

        try:
            a = float(first)
            b = float(second)
            result = OPERATIONS[op](a, b)
        except ValueError as e:
            # 숫자가 아닌 입력, 0으로 나누기 모두 여기서 처리
            print(f"오류: {e}\n")
            continue

        print(f"결과: {a} {op} {b} = {result}\n")


main()