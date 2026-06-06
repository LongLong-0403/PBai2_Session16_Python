# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    old_prescription[0] = old_prescription[0].replace("Panadol", "Paracetamol")
    # Thêm thuốc mới cho ngày hôm nay
    old_prescription.append("Oresol")
    return old_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
print("Đơn thuốc hôm qua:", yesterday_prescription)
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm nay:", today_prescription)
'''
Tại sao dòng lệnh new_prescription.append("Oresol") lại làm thay đổi cả biến yesterday_prescription nằm tít ở ngoài hàm? 
lý do là phạm vi hoạt động của mảng trong python : 
-> trong python mảng có thể bị sửa đổi ở bất kỳ nơi nào > có nghĩ là ngay cả khi chúng ta thay 
đổi trong hàm mà không cần gọi nó là biến global 

Giải thích bản chất của phép gán new_prescription = old_prescription. bản chất của phép gán là lấy lại các 
giá trị của mảng gốc nếu không có cũng không sao  -> bản chất là lưu địa chỉ của ô nhớ và chỏ đến mảng gốc ban đầu 
-> đồng nghĩa với việc sau này ta thay đổi new_proscription thì thay đổi luôn cả mảng gốc 

Để thực sự tạo ra một "bản sao" (copy) độc lập của List mà không ảnh hưởng đến List gốc, ta có thể dùng những cách nào trong Python? (Kể tên ít nhất 2 cách).
1. dùng phương thức copy chỉ copy giá trị chứ không copy địa chỉ 
2.sử dụng hàm list để khởi tạo lại mảng mới 
3.dùng các cắt toàn bộ mảng sang một danh sách mới [:]

'''