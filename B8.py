a = int(input("Nhập số nguyên: "))

def is_number_perfect(a):
    sum = 0
    for i in range(1, a):
        if a % i == 0:
            sum += i
    return sum == a
if is_number_perfect(a):
    print(f"Số {a} là số hoàn hảo")
else:
    print(f"Số {a} không phải là số hoàn hảo")
is_number_perfect(a)
