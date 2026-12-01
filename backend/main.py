
print("=======================")
print("=== 사칙연산 계산기 ===")
print("=======================")
print("종료하려면 q를 입력하세요.")

while True:

    first = input("첫 번째 숫자: ")

    # 프로그램 종료
    if first == "q":
        print("계산기를 종료합니다.")
        break

    op = input("연산자 (+, -, *, /): ")
    second = input("두 번째 숫자: ")

    # 입력값을 숫자로 변환
    try:
        a = float(first)
        b = float(second)
    except ValueError:
        print("숫자를 입력해주세요.")
        continue

    # 더하기
    if op == "+":
        result = a + b

    # 빼기
    elif op == "-":
        result = a - b

    # 곱하기
    elif op == "*":
        result = a * b

    # 나누기
    elif op == "/":
        if b == 0:
            print("0으로 나눌 수 없습니다.")
            continue

        result = a / b

    # 잘못된 연산자
    else:
        print("잘못된 연산자입니다.")
        continue

    # 결과 출력
    print(f"결과: {a} {op} {b} = {result}")
    print()
