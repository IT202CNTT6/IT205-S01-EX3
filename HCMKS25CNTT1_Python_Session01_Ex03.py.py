# Phân tích và thiết kế giải pháp
# Input

# Người dùng nhập:

# Họ tên bệnh nhân → str
# Mã bệnh án → str
# Khoa/phòng khám → str
# Output

# Hiển thị phiếu khám bệnh điện tử chứa:

# Họ tên bệnh nhân
# Mã bệnh án
# Khoa khám
# Thông báo tiếp nhận thành công
# Giải pháp

# Dùng:

# input() để nhập dữ liệu
# print() để hiển thị kết quả


# Thuật toán (Pseudocode)
# Bắt đầu

# Nhập họ tên bệnh nhân
# Nhập mã bệnh án
# Nhập khoa khám

# In phiếu khám bệnh

# Kết thúc

# Python code 
print("--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---")

full_name = input("Nhập họ tên bệnh nhân: ")
medical_id = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám: ")

print("\n--- PHIẾU KHÁM BỆNH ---")
print("Họ tên bệnh nhân:", full_name)
print("Mã bệnh án:", medical_id)
print("Khoa khám:", department)

print("\nTiếp nhận bệnh nhân thành công.")