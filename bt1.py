# branch_count = int(input("Nhập số lượng chi nhánh: "))
# month_count = 3

# for month in range(1, month_count + 1):
#     for branch in range(1, branch_count + 1):
#         revenue = int(
#             input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
#         )

# for month in range(1, month_count + 1):
#     for branch in range(1, branch_count + 1):
#         print(f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")

# phân tích: 
#  hiện tại code hcỉ đang ghi đè dữ liệu liên tục mà ko luuw trữ giá trị vào cấu trúc dữ liệu để cho người dùng nhập xong r lại hiện lên
#  vòng lăp ngoài nên theo chi nhánh  để in báo cáo giúp liệu kê các tháng cảu chi nhanh xong rồi mới lại đến chi nhánh
# vòng lặp trong lặp theo tháng cho phép duyệt theo tháng ở trong cho đầy đủ r mới đến chi nhánh 

#  sửa


branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3
money = ""

# Vòng lặp nhập dữ liệu theo tháng trước, chi nhánh sau
for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        # Tích lũy vào chuỗi money
        money += f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"

# In ra kết quả đã lưu
print("\n" + money)