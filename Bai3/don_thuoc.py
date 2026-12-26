"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book
def normalize_phone(phone_text):
    """Chuẩn hóa và kiểm tra số điện thoại."""
    phone = "".join(phone_text.split())

    if len(phone) != 10 or not phone.isdigit() or phone[0] != "0":
        raise ValueError(
            "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
        )

    return phone

def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    import re

    items = []
    seen = set()

    # Tách các dòng thuốc bằng dấu phẩy.
    parts = text.split(",")

    for part in parts:
        part = part.strip()

        # Kiểm tra mã thuốc và số lượng.
        match = re.fullmatch(
            r"([a-zA-Z0-9]{2,8})\s*x\s*(\d+)",
            part,
            re.IGNORECASE
        )

        if match is None:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        medicine = match.group(1).upper()
        quantity = int(match.group(2))

        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        # Kiểm tra thuốc trùng, không phân biệt hoa thường.
        if medicine in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {medicine}")

        seen.add(medicine)
        items.append((medicine, quantity))

    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = normalize_phone(phone_text)
    items = parse_items(items_text)

    # Chỉ tạo mã khi dữ liệu hợp lệ.
    order_id = f"DT{book['next']:04d}"

    # Lưu thông tin đơn thuốc.
    book["orders"][order_id] = {
        "phone": phone,
        "items": items
    }

    # Gom mã đơn theo số điện thoại.
    book["by_phone"].setdefault(phone, []).append(order_id)

    # Tăng mã đơn sau khi tạo thành công.
    book["next"] += 1

    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = normalize_phone(phone_text)

    if phone not in book["by_phone"]:
        raise ValueError(f"Khách {phone} chưa có đơn")

    return book["by_phone"][phone].copy()



def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    phone = normalize_phone(phone_text)

    if phone not in book["by_phone"]:
        raise ValueError(f"Khách {phone} chưa có đơn")

    totals = {}

    # Duyệt các đơn của khách.
    for order_id in book["by_phone"][phone]:
        order = book["orders"][order_id]

        # Cộng số lượng từng loại thuốc.
        for medicine, quantity in order["items"]:
            if medicine not in totals:
                totals[medicine] = 0

            totals[medicine] += quantity

    # Tìm thuốc có tổng số lượng lớn nhất.
    best_medicine = None
    best_quantity = 0

    # Dictionary giữ thứ tự thêm vào.
    # Khi bằng nhau, thuốc xuất hiện trước được giữ lại.
    for medicine, quantity in totals.items():
        if quantity > best_quantity:
            best_medicine = medicine
            best_quantity = quantity

    return best_medicine, best_quantity


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = order_text.strip().upper()

    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")

    # Lấy thông tin đơn trước khi xóa.
    phone = book["orders"][order_id]["phone"]

    # Xóa thông tin đơn trong Dictionary.
    del book["orders"][order_id]

    # Xóa mã đơn khỏi danh sách của khách.
    book["by_phone"][phone].remove(order_id)

    # Nếu khách không còn đơn thì xóa khóa số điện thoại.
    if len(book["by_phone"][phone]) == 0:
        del book["by_phone"][phone]

    return phone
