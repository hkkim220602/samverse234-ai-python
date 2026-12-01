
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI()

# HTML 파일 경로
BASE_DIR = Path(__file__).resolve().parent


# HTML 화면 출력
@app.get("/")
def index():
    return FileResponse(BASE_DIR / "index.html")


# 계산 API
@app.post("/calculate")
def calculate(data: dict):

    # 입력값 가져오기
    first = data.get("first")
    second = data.get("second")
    op = data.get("op")

    # 입력값을 숫자로 변환
    try:
        a = float(first)
        b = float(second)

    except (ValueError, TypeError):
        return {
            "error": "숫자를 입력해주세요."
        }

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
            return {
                "error": "0으로 나눌 수 없습니다."
            }

        result = a / b

    # 잘못된 연산자
    else:
        return {
            "error": "잘못된 연산자입니다."
        }

    # 계산 결과 반환
    return {
        "result": result,
        "message": f"{a} {op} {b} = {result}"
    }
