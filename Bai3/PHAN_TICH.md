# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1. Tạo đơn |phone_text (str), items_text (str) |Tạo mã đơn mới DTxxxx |Sai SĐT: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0. |
|2.1 Danh sách đơn |Số điện thoại (str) |In danh sách mã đơn theo thứ tự tạo |Khách <số> chưa có đơn. |
|2.2 Thuốc mua nhiều nhất |Số điện thoại (str) |In thuốc có tổng số lượng mua nhiều nhất |Khách <số> chưa có đơn. |
|3. Hủy đơn |Mã đơn (str) |Xóa đơn khỏi orders, xóa mã đơn khỏi by_phone, trả về số điện thoại khách. |Không có đơn <MÃ>. |
|4. Thoát |Lựa chọn (str) |kết thúc chương trình. |Lỗi: Lựa chọn không hợp lệ. |


## 2. Luồng chương trình

- Chức năng 1 – Tạo đơn:
1. Nhập số điện thoại và danh sách thuốc.
2. Kiểm tra số điện thoại, định dạng thuốc, số lượng và thuốc trùng bằng set.
3. Nếu dữ liệu sai, thông báo lỗi và không tạo mã đơn.
4. Nếu hợp lệ, tạo mã đơn, lưu vào orders và by_phone, tăng next.
- Chức năng 2 – Tra cứu theo khách:
1. Nhập số điện thoại và kiểm tra khách có đơn không.
2. Chọn danh sách đơn hoặc thuốc mua nhiều nhất.
3. Nếu chọn danh sách đơn, lấy mã đơn từ by_phone.
4. Nếu chọn thuốc mua nhiều nhất, cộng số lượng thuốc trong các đơn và tìm thuốc có tổng lớn nhất.
- Chức năng 3 – Hủy đơn:
1. Nhập mã đơn và kiểm tra tồn tại.
2. Nếu không tồn tại, thông báo lỗi.
3. Nếu tồn tại, xóa đơn khỏi orders và xóa mã đơn khỏi by_phone.
4. Nếu khách hết đơn, xóa số điện thoại khỏi by_phone.
- Chức năng 4 – Thoát:
1. In thông báo thoát.
2. Kết thúc vòng lặp chương trình.

## 3. Hai dict sau từng thao tác

| Thao tác | orders | by_phone |
|---|---|---|
|Ban đầu |DT0001, DT0002, DT0003 |0912345678: [DT0001, DT0003]; 0987654321: [DT0002] |
|Tra cứu danh sách đơn của 0912345678 |Không đổi |Không đổi |
|Tra cứu thuốc mua nhiều nhất của 0912345678 |Không đổi |Không đổi |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách
Vì sao tạo mã đơn sau khi kiểm tra dữ liệu?
Mã đơn chỉ được tạo sau khi số điện thoại và danh sách thuốc đã được kiểm tra hợp lệ.

Thứ tự thực hiện:
- Kiểm tra số điện thoại.
- Kiểm tra định dạng dòng thuốc.
- Kiểm tra số lượng thuốc.
- Kiểm tra thuốc trùng bằng set.
- Tạo mã đơn từ next.
- Lưu đơn vào orders và by_phone.
- Tăng next lên 1.
Độ phức tạp

-Duyệt list toàn bộ đơn:	O(n)	Vì phải kiểm tra từng đơn để tìm đơn của khách.
-Tra cứu bằng by_phone:	O(1) Vì	dùng số điện thoại làm khóa Dictionary để lấy danh sách mã đơn.
-Lấy danh sách đơn của khách:	O(n)	Vì trả về danh sách n mã đơn.
-Tìm thuốc mua nhiều nhất:	O(n)	Vì duyệt các dòng thuốc của những đơn thuộc khách.