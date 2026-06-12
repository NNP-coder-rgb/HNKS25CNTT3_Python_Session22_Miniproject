
from MiniPro import calculate_energy


def test_calculate_under_threshold():
    """Ca kiểm thử 1: Tổng sản lượng điện tiêu thụ DƯỚI ngưỡng chiết khấu

    (< 50,000 kWh). Mức áp dụng chiết khấu phải là 0%.
    """
    # M01 tiêu thụ: 4500 - 1200 = 3300 kWh
    # M02 tiêu thụ: 8500 - 2300 = 6200 kWh
    # Tổng tiêu thụ: 9500 kWh < 50000 kWh -> Chiết khấu 0%
    # Tổng tiền: 9500 * 3000 = 28,500,000 VND
    mock_devices = [
        {
            "id": "M01",
            "location": "Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal",
        },
        {
            "id": "M02",
            "location": "Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Normal",
        },
    ]

    total_consumption, discount_rate, final_cost = calculate_energy(
        mock_devices
    )

    assert total_consumption == 9500
    assert discount_rate == 0
    assert final_cost == 28500000


def test_calculate_above_threshold():
    """Ca kiểm thử 2: Tổng sản lượng điện ĐẠT VÀ VƯỢT NGƯỠNG chiết khấu (>= 50,000

    kWh). Mức áp dụng chiết khấu phải là 3%.
    """
    # M01 tiêu thụ: 60000 - 10000 = 50000 kWh -> Đạt ngưỡng >= 50000
    # Tổng tiêu thụ: 50000 kWh -> Chiết khấu 3%
    # Tổng chi phí trước CK: 50000 * 3000 = 150,000,000 VND
    # Số tiền giảm giá 3%: 150,000,000 * 0.03 = 4,500,000 VND
    # Tổng tiền sau CK: 150,000,000 - 4,500,000 = 145,500,000 VND
    mock_devices = [
        {
            "id": "M01",
            "location": "Heavy Workshop",
            "old_index": 10000,
            "new_index": 60000,
            "status": "Normal",
        }
    ]

    total_consumption, discount_rate, final_cost = calculate_energy(
        mock_devices
    )

    assert total_consumption == 50000
    assert discount_rate == 3
    assert final_cost == 145500000


def test_calculate_empty_list():
    """Ca kiểm thử 3: Danh sách thiết bị trống.

    Đảm bảo hàm trả về các giá trị bằng 0 mà không sinh lỗi crash hệ thống.
    """
    mock_devices = []

    total_consumption, discount_rate, final_cost = calculate_energy(
        mock_devices
    )

    assert total_consumption == 0
    assert discount_rate == 0
    assert final_cost == 0