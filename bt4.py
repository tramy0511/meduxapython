def sum(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Không thể chia cho 0"
    return a / b

a = float(input("Nhập số thứ nhất (a): "))
b = float(input("Nhập số thứ hai (b): "))

while True:
    print("\nChọn phép tính:")
    print("1. Cộng (sum)")
    print("2. Trừ (subtract)")
    print("3. Nhân (multiply)")
    print("4. Chia (divide)")
    
    n = int(input("Nhập lựa chọn của bạn (1 - 4): "))
    
    if n < 1 or n > 4:
        print("không tồn tại phép tính")
    else:
        if n == 1:
            print(f"Kết quả: {a} + {b} = {sum(a, b)}")
        elif n == 2:
            print(f"Kết quả: {a} - {b} = {subtract(a, b)}")
        elif n == 3:
            print(f"Kết quả: {a} * {b} = {multiply(a, b)}")
        elif n == 4:
            print(f"Kết quả: {a} / {b} = {divide(a, b)}")
        break