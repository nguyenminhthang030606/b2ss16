# 1. Lỗi aliasing (tham chiếu bộ nhớ):
# new_prescription = old_prescription
# → KHÔNG tạo list mới
# → chỉ tạo 2 biến cùng trỏ tới 1 vùng nhớ
# → nên khi append() vào new_prescription
# → yesterday_prescription cũng bị thay đổi theo
# 2. Cách copy list đúng:
# - copy()
# - slicing [:]
# - list()
# → giúp tạo vùng nhớ độc lập
# 3. Lỗi replace không hoạt động:
# new_prescription[0].replace(...)
# → string là immutable (bất biến)
# → replace() tạo chuỗi mới nhưng KHÔNG gán lại nên bị mất kết quả
# 4. Lỗi cú pháp cập nhật list:
# phải gán lại vào index:
# new_prescription[0] = new_prescription[0].replace(...)

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]
def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)