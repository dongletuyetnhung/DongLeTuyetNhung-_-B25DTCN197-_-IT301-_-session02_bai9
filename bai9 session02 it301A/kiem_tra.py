from khung_gio import count_by_hour, parse_hour, peak_hour_message


def run_tests():
    
    assert parse_hour(" 09:05 ") == 9
    assert parse_hour("  00:00  ") == 0
    assert parse_hour("23:59\n") == 23

   
    for invalid in ["24:10", "07:60", "9:05", "ab:cd", "", "   ", "12:5", "123:00"]:
        assert parse_hour(invalid) is None

    
    counts, invalid_count = count_by_hour(["20:15", " 09:05 ", "20:47", "24:10", "9:05"])
    assert len(counts) == 24
    assert counts[9] == 1
    assert counts[20] == 2
    assert invalid_count == 2

    
    assert (
        peak_hour_message(["13:10", "08:00", "13:55", "08:30"])
        == "Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi."
    )

    
    assert (
        peak_hour_message(["00:05", "00:59", "12:00", "12:01"])
        == "Giờ cao điểm: 00:00 - 00:59 (2 đơn). Bỏ qua 0 dòng lỗi."
    )

   
    assert (
        peak_hour_message(["24:10", "9:05"])
        == "Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi."
    )
    assert (
        peak_hour_message([])
        == "Chưa có đơn hàng hợp lệ. Bỏ qua 0 dòng lỗi."
    )

    print("Tat ca cac kiem thu deu dat!")


if __name__ == "__main__":
    run_tests()