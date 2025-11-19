a = int(input("Nhập số a: "))

def prime(a):
    if a < 2:
        return False
    for i in range(2, a):
        if a % i == 0:
            return False
    return True
if prime(a):
    print("Số a là số nguyên tố")
else:
    print("Số a không phải là số nguyên tố")