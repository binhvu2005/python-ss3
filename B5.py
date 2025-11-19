a = int(input("Nhập số a: "))

def is_leap_year(a):
    if a % 4 == 0:
        return True
    else:
        return False
if is_leap_year(a):
    print(f"Số {a} là năm nhuận")
else:
    print(f"Số {a} không phải là năm nhuận")

is_leap_year(a)