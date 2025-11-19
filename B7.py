a = int(input("Nhập số a: "))

def handleReverseTheNumber(a):
    return int(str(a)[::-1])
print(f"Số đảo ngược của {a} là {handleReverseTheNumber(a)}")