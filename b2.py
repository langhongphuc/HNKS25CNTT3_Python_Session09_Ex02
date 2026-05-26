# (1) Phân tích lỗi
# Hãy trả lời các câu hỏi sau:

# Sau khi chạy dòng lệnh dưới đây, danh sách express_orders thay đổi như thế nào?
# express_orders.insert(0, "GE100-FAST")
#     Chèn "GE100-FAST" vào đầu danh sách
 
# Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
# express_orders[1] = "GE102-UPDATED"
#     Vì sau khi thêm đơn hàng "GE100-FAST" lên đầu thì chỉ số của đơn "GE102-WRONG" là 2
 
# Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index nào?
#     Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index 2

# Vì sao dòng sau không xóa đúng đơn hàng bị hủy?
# express_orders.pop(3)

 
# Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
#     express_orders.remove("GE103-CANCEL")

# Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?
#     Lấy phần tử cuối cùng

# Vì sao dòng sau lấy sai đơn hàng đang giao?
# current_order = express_orders.pop()
#     Vì pop() không có index nên lấy phần tử cuối cùng
 
# Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, cần viết lệnh như thế nào?
#     current_order = express_orders.pop(0)

# Muốn chương trình cho ra kết quả đúng, cần sửa lại những dòng nào?
#     express_orders[1] = "GE102-UPDATED" thành express_orders[2] = "GE102-UPDATED"
#     express_orders.pop(3) thành express_orders.remove("GE103-CANCEL")
#     current_order = express_orders.pop() thành current_order = express_orders.pop(0)


# (2) Sửa lỗi
# Viết lại source code đúng chuẩn.
# Đảm bảo hệ thống chuẩn hóa chính xác theo yêu cầu:

# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới
express_orders.append("GE104")

# Chèn đơn hỏa tốc
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng
express_orders[2] = "GE102-UPDATED"

# Xóa đơn bị hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn đầu tiên để giao
current_order = express_orders.pop(0)

# Hiển thị kết quả
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)