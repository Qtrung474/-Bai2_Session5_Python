# Nguyên nhân chính dẫn đến sai sót là do biến total_students = 0 được khai báo bên ngoài vòng lặp của chi nhánh. 
# Do đó, biến này đóng vai trò như một biến cộng dồn toàn cục cho tất cả các chi nhánh mà không bao giờ được thiết lập lại 
# (reset) về 0 khi chuyển sang chi nhánh mới.
# Chúng ta cùng chạy thử (trace code) với dữ liệu mẫu để thấy rõ vấn đề:
# Tại Chi nhánh 1:
# Trước khi nhập: total_students = 0.
# Nhập 3 lớp: 30, 25, 28.
# Tính toán: total_students = 0 + 30 + 25 + 28 = 83.
# Kết quả: Hiển thị đúng 83 học viên. Tuy nhiên, lúc này biến total_students đang giữ giá trị là 83.
# Tại Chi nhánh 2:
# Trước khi nhập: Chương trình không reset biến, nên total_students vẫn đang giữ giá trị của Chi nhánh 1 là 83.
# Nhập 3 lớp: 20, 22, 18.
# Tính toán: total_students = 83 + 20 + 22 + 18 = 143.
# Kết quả: Hệ thống hiển thị 143 học viên (thay vì 60 như thực tế).
# Tại Chi nhánh 3:
# Trước khi nhập: total_students tiếp tục mang theo giá trị cộng dồn từ trước là 143.
# Nhập 3 lớp: 35, 32, 30.
# Tính toán: total_students = 143 + 35 + 32 + 30 = 240.
# Kết quả: Hệ thống hiển thị 240 học viên (thay vì 97 như thực tế).

branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    
   
    total_students = 0 
    
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
        
    print(f"Chi nhánh {branch}: {total_students} học viên")