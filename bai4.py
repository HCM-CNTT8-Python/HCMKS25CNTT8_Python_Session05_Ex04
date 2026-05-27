#thuat toan
# Nhập số lượng chi nhánh
# Cho i từ 1 đến số lượng chi nhánh:
#     In "Chi nhánh i:"
#     Cho j từ 1 đến 2 (mỗi chi nhánh có 2 lớp):
#         Lặp lại:
#             Nhập số học viên
#             Nếu số học viên < 0:
#                 In "Số học viên không hợp lệ. Vui lòng nhập lại."
#             Ngược lại:
#                 Thoát vòng lặp nhập lại
#         Nếu số học viên == 0:
#             In "Chi nhánh i - Lớp j: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
#         Nếu số học viên >= 20:
#             In "Chi nhánh i - Lớp j: Lớp học ổn định"
#         Nếu số học viên từ 1 đến 19:
#             In "Chi nhánh i - Lớp j: Lớp cần được nhắc nhở theo dõi"

#code dung
num_branches = int(input("Nhập số lượng chi nhánh: "))

for branch_index in range(1, num_branches + 1):
    print(f"\nChi nhánh {branch_index}:")
    
    for class_index in range(1, 3):
        while True:
            students = int(input(f"  Nhập số học viên đi học của lớp {class_index}: "))
            if students < 0:
                print("  Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue
            else:
                break
        if students == 0:
            print(f"  Chi nhánh {branch_index} - Lớp {class_index}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        elif students >= 20:
            print(f"  Chi nhánh {branch_index} - Lớp {class_index}: Lớp học ổn định")
        else:
            print(f"  Chi nhánh {branch_index} - Lớp {class_index}: Lớp cần được nhắc nhở theo dõi")
