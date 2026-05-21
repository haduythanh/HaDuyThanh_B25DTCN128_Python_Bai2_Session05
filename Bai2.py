branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    
    # Đặt lại tổng số học viên về 0 cho mỗi chi nhánh mới
    branch_total = 0 
    
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        branch_total += student_count
        
    print(f"Chi nhánh {branch}: {branch_total} học viên")
