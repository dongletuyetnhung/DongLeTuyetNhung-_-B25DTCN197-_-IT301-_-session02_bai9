def parse_hour(text):
   
    if not isinstance(text, str):
        return None

    cleaned = text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        return None

    hh_str, mm_str = cleaned[:2], cleaned[3:]
    if not (hh_str.isdigit() and mm_str.isdigit()):
        return None

    hour = int(hh_str)
    minute = int(mm_str)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None

    return hour


def count_by_hour(times):
    
    counts = [0] * 24
    invalid_count = 0

    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)

    best_hour = -1
    max_count = 0
    
    for hour in range(24):
        if counts[hour] > max_count:
            max_count = counts[hour]
            best_hour = hour

    if max_count == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    slot = f"{best_hour:02d}:00 - {best_hour:02d}:59"
    return f"Giờ cao điểm: {slot} ({max_count} đơn). Bỏ qua {invalid_count} dòng lỗi."


if __name__ == "__main__":
    sample_times = [
        "20:15",
        " 09:05 ",
        "20:47",
        "13:30",
        "24:10",
        "21:02",
        "20:10",
        "07:60",
        "ab:cd",
    ]
    print(
        f'parse_hour(" 09:05 "): {parse_hour(" 09:05 ")} | '
        f'parse_hour("24:10"): {parse_hour("24:10")}'
    )
    sample_counts, sample_invalid = count_by_hour(sample_times)
    print(f"Số đơn lúc 20 giờ: {sample_counts[20]} | số dòng lỗi: {sample_invalid}")
    print(peak_hour_message(sample_times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "00:59", "12:00", "12:01"]))
    print(peak_hour_message(["24:10", "9:05"]))
    print(peak_hour_message([]))