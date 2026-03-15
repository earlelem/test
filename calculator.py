def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "오류: 0으로 나눌 수 없습니다"
    return a / b

def calculator():
    print("=== 간단한 계산기 ===")
    print("연산자: + - * /")

    while True:
        expr = input("\n계산식 입력 (예: 3 + 4) 또는 'q' 종료: ").strip()

        if expr.lower() == 'q':
            print("종료합니다.")
            break

        parts = expr.split()
        if len(parts) != 3:
            print("형식이 올바르지 않습니다. 예: 3 + 4")
            continue

        try:
            a, op, b = float(parts[0]), parts[1], float(parts[2])
        except ValueError:
            print("숫자를 올바르게 입력해주세요.")
            continue

        if op == '+':
            result = add(a, b)
        elif op == '-':
            result = subtract(a, b)
        elif op == '*':
            result = multiply(a, b)
        elif op == '/':
            result = divide(a, b)
        else:
            print(f"지원하지 않는 연산자: {op}")
            continue

        print(f"결과: {result}")

if __name__ == "__main__":
    calculator()
