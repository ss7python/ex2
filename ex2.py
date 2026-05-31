transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# Bước 1: Xóa khoảng trắng đầu cuối
transaction = transaction.strip()

# Bước 2: Tách dữ liệu theo dấu |
parts = transaction.split("|")

# Bước 3: Chuẩn hóa từng trường dữ liệu
student_name = parts[0].strip().title()
course_code = parts[1].strip()

amount = int(parts[2].strip())

status = parts[3].strip().upper()

# Bước 4: Hiển thị báo cáo
print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", f"{amount:,}", "VND")
print("Trạng thái:", status)