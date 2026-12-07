# Điều kiện i < len(orders) - 1 với danh sách 4 đơn chỉ cho i chạy 0, 1, 2, nên bỏ sót đơn cuối ở chỉ số 3.
# Chạy tay tìm DH0903 trên danh sách tuần trước: ban đầu i = 0, checked = 0; lượt 1 xét đơn đầu (checked = 1, i tăng thành 1); từ lượt 2 trở đi gặp đơn trạng thái "Đã hủy" nên bị kẹt ở i = 1 và vòng lặp không bao giờ dừng.
# Lệnh continue làm vòng lặp bỏ qua i += 1; thân vòng lặp nên tăng checked, kiểm tra điều kiện khác "Đã hủy" và khớp mã để trả về, rồi luôn tăng i += 1 ở cuối lượt.
# Trong mã cũ, đơn "Đã hủy" không được cộng vào checked do bị continue chặn; theo quy ước đúng thì có cộng.
# Tra mã của đơn "Đã hủy" phải trả về, không trả về vị trí vì đơn đã hủy coi như không có.



# code sau khi đã sửa
def find_order(orders, code):
    i = 0
    checked = 0
    while i < len(orders):
        checked += 1
        if orders[i]["status"] != "Đã hủy" and orders[i]["code"] == code:
            return i, checked
        i += 1
    return None, checked


today = [
    {"code": "DH1001", "status": "Đang giao"},
    {"code": "DH1002", "status": "Đã giao"},
    {"code": "DH1003", "status": "Chờ lấy hàng"},
    {"code": "DH1004", "status": "Đang giao"},
]
print("Tra DH1002:", find_order(today, "DH1002"))
print("Tra DH1004:", find_order(today, "DH1004"))
print("Tra DH9999:", find_order(today, "DH9999"))
print("Danh sách rỗng:", find_order([], "DH1001"))

week = [
    {"code": "DH0901", "status": "Đã giao"},
    {"code": "DH0902", "status": "Đã hủy"},
    {"code": "DH0903", "status": "Đang giao"},
]
print("Tra DH0903:", find_order(week, "DH0903"))
print("Tra DH0902:", find_order(week, "DH0902"))