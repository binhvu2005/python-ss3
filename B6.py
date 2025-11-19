a = int(input("Nhập số a: "))

def sum_of_digits(a):
    sum = 0
    while a > 0:
        sum += a % 10
        a //= 10
    return sum
print(f"Tổng các chữ số của {a} là {sum_of_digits(a)}")