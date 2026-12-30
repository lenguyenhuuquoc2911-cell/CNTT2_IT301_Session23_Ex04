def build_prefix(nightly):
    # Mảng cộng dồn: prefix[k] = tổng giá k đêm đầu.
    # Đã sửa: khởi tạo [0] thay vì [] để len(prefix) = len(nightly) + 1 và prefix[k] đúng là tổng k đêm đầu.
    prefix = [0]
    total = 0
    for price in nightly:
        total += price
        prefix.append(total)
    return prefix


def stay_total(prefix, checkin, checkout):
    # Tổng giá các đêm từ checkin đến trước checkout (đêm trả phòng không tính).
    # Đã kiểm tra: giữ nguyên một phép trừ prefix[checkout] - prefix[checkin] (đúng khi prefix[0] = 0).
    return prefix[checkout] - prefix[checkin]


def report(nightly, checkin, checkout):
    # Dòng báo giá cho khách: số đêm và tổng tiền.
    prefix = build_prefix(nightly)
    # Đã sửa: bỏ "+ 1" vì đêm của ngày trả phòng không tính (số đêm = checkout - checkin).
    nights = checkout - checkin
    return f"Nhận {checkin}, trả {checkout}: {nights} đêm, {stay_total(prefix, checkin, checkout)} nghìn đồng"


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750]
    for checkin, checkout in [(2, 5), (5, 6), (0, 1), (0, 7)]:
        print(report(nightly, checkin, checkout))
