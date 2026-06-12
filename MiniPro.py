import logging

# Cấu hình logging hệ thống hiển thị đầy đủ mốc thời gian và level theo yêu cầu
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


def show_devices(devices: list) -> None:
    """Hàm xử lý hiển thị danh sách thiết bị dưới dạng bảng căn lề bằng f-string."""
    if not devices:
        print("\nMời chọn chức năng (1-5): 1")
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print("\nMời chọn chức năng (1-5): 1")
    print("————— DANH SÁCH THIẾT BỊ GIÁM SÁT —————")
    header = (
        f"{'MÃ TB':<6} | {'VỊ TRÍ PHÂN XƯỞNG':<20} | "
        f"{'CHỈ SỐ CŨ':<10} | {'CHỈ SỐ MỚI':<10} | {'TRẠNG THÁI':<10}"
    )
    print(header)
    print("-" * len(header))

    for dev in devices:
        print(
            f"{dev['id']:<6} | {dev['location']:<20} | "
            f"{dev['old_index']:<10} | {dev['new_index']:<10} | {dev['status']:<10}"
        )
    print("-" * len(header))


def update_indices(devices: list) -> None:
    """Hàm xử lý cập nhật chỉ số điện trực tiếp vào danh sách gốc."""
    print("\nMời chọn chức năng (1-5): 2")
    print("————— CẬP NHẬT CHỈ SỐ ĐIỆN —————")

    device_id = input("Nhập mã thiết bị: ").strip()

    target_device = None
    for dev in devices:
        if dev["id"] == device_id:
            target_device = dev
            break

    if not target_device:
        print(
            f"[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống"
        )
        return

    while True:
        try:
            old_idx = int(input("Nhập chỉ số cũ: "))
            new_idx = int(input("Nhập chỉ số mới: "))

            if old_idx < 0 or new_idx < 0:
                print("[Lỗi]: Các chỉ số phải lớn hơn hoặc bằng 0. Vui lòng nhập lại!")
                continue

            if new_idx < old_idx:
                print(
                    "[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ. Vui lòng nhập lại!"
                )
                continue

            target_device["old_index"] = old_idx
            target_device["new_index"] = new_idx
            print(
                f"[Thành công]: Thiết bị {device_id} đã được cập nhật số liệu mới"
            )
            break
        except ValueError:
            print("[Lỗi ngoại lệ]: Chỉ số phải là số nguyên hợp lệ. Vui lòng nhập lại!")


def activate_overload_warning(devices: list) -> None:
    """Hàm xử lý tìm kiếm và kích hoạt trạng thái cảnh báo Overload."""
    print("\nMời chọn chức năng (1-5): 3")
    print("————— KÍCH HOẠT TRẠNG THÁI CẢNH BÁO —————")

    device_id = input("Nhập mã thiết bị cần duyệt: ").strip()

    target_device = None
    for dev in devices:
        if dev["id"] == device_id:
            target_device = dev
            break

    if not target_device:
        print(
            f"[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống"
        )
        return

    if target_device["status"] == "Overload":
        print(
            f"[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!"
        )
        return

    consumption = target_device["new_index"] - target_device["old_index"]
    print(
        f"Tìm thấy thiết bị tại: {target_device['location']} (Lượng tiêu thụ: {consumption} kWh)"
    )

    if consumption > 5000:
        logging.warning(
            f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!"
        )
        target_device["status"] = "Overload"
        print(
            f"[Thành công]: Thiết bị {device_id} đã được kích hoạt trạng thái OVERLOAD!"
        )
    else:
        print(
            f"[Thông báo]: Thiết bị {device_id} có mức tiêu thụ an toàn ({consumption} kWh). Không kích hoạt Overload."
        )


def calculate_energy(devices: list) -> tuple:
    """Hàm tính toán tài chính năng lượng.

    Chỉ xử lý tính toán logic và TRẢ VỀ tuple gồm 3 giá trị: (tổng lượng điện,
    phần trăm chiết khấu, tổng tiền sau chiết khấu)
    """
    total_consumption = 0
    base_price = 3000  

    for dev in devices:
        consumption = dev["new_index"] - dev["old_index"]
        if consumption > 0:
            total_consumption += consumption

    if total_consumption >= 50000:
        discount_rate = 0.03  
    else:
        discount_rate = 0.0

    total_cost_before_discount = total_consumption * base_price
    total_cost_after_discount = total_cost_before_discount * (1 - discount_rate)

    discount_percentage = int(discount_rate * 100)

    return (
        total_consumption,
        discount_percentage,
        int(total_cost_after_discount),
    )


def main() -> None:
    """Hàm điều phối chính (Hàm main) chứa vòng lặp menu điều hướng.

    Sử dụng cấu trúc match-case chuẩn Python hiện đại.
    """
    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal",
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload",
        },
    ]

    while True:
        print("\n" + "=" * 45)
        print("     SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN")
        print("=" * 45)
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        print("=" * 45)

        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
        except ValueError:
            print("[Lỗi ngoại lệ]: Vui lòng chỉ nhập số nguyên từ 1 đến 5!")
            continue

        match choice:
            case 1:
                show_devices(devices)

            case 2:
                update_indices(devices)

            case 3:
                activate_overload_warning(devices)

            case 4:
                total_consumption, discount, final_cost = (
                    calculate_energy(devices)
                )
                print("\nMời chọn chức năng (1-5): 4")
                print("————— BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG —————")
                print(
                    f"+ Tổng lượng điện tiêu thụ thực tế: {total_consumption:,} kWh"
                )
                print(f"+ Tỷ lệ chiết khấu áp dụng từ nhà nước: {discount}%")
                print(
                    f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {final_cost:,} VND"
                )

            case 5:
                print("\nMời chọn chức năng (1-5): 5")
                print(
                    "Cảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor!"
                )
                print("[Chương trình kết thúc]")
                break

            case _:
                print(
                    "[Cảnh báo]: Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 5!"
                )


if __name__ == "__main__":
    main()