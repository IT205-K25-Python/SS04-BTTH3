total_bill = int(input("Nhập vào tổng số lượng hóa đơn trong ca: "))

max_bill = None
min_bill = None

for i in range(1, total_bill + 1):

    value_bill = float(input(f"Nhập giá trị hóa đơn {i}: "))

    if (max_bill is None or value_bill > max_bill):
        max_bill = value_bill

    if (min_bill is None or value_bill < min_bill):
        min_bill = value_bill

print(f"Hóa đơn có giá trị cao nhất là: {max_bill}")
print(f"Hóa đơn có giá trị thấp nhất là: {min_bill}")