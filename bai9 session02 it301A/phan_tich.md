1. Phân tích Input / Output và các bẫy dữ liệu
parse_hour(text):

Đầu vào: text (chuỗi str, hoặc giá trị không phải chuỗi nếu dữ liệu bẩn).

Trường hợp thường: chuỗi hợp lệ "HH:MM" sau khi strip(), ví dụ "20:15" -> trả về 20 (int).

Bẫy 1 (Thừa khoảng trắng): " 09:05 " -> sau strip() thành "09:05", hợp lệ -> trả về 9 (int).

Bẫy 2 (Sai định dạng / ngoài khoảng): "24:10", "07:60", "9:05", "ab:cd", "" -> trả về None.

Bẫy 3, 4, 5: Không áp dụng trực tiếp cho từng dòng đơn lẻ ở parse_hour; các dòng hợp lệ trả về giờ nguyên 0..23, dòng lỗi trả về None.

count_by_hour(times):

Đầu vào: times (iterable/list các chuỗi thời điểm str).

Trường hợp thường: duyệt qua times, gọi parse_hour, đếm vào list 24 phần tử int và đếm số dòng lỗi int -> trả về tuple (counts, invalid_count) với len(counts) == 24.

Bẫy 1 & 2: " 09:05 " tăng ô 9 lên 1; các chuỗi lỗi tăng invalid_count lên 1 và không làm dừng chương trình.

Bẫy 3 & 4: count_by_hour chỉ thống kê tần suất từng giờ 0..23, chưa chọn khung giờ hiển thị.

Bẫy 5: times = [] -> trả về ([0] * 24, 0); toàn dòng lỗi (ví dụ 2 dòng lỗi) -> trả về ([0] * 24, 2).

peak_hour_message(times):

Đầu vào: times (iterable/list các chuỗi str).

Trường hợp thường: trả về chuỗi thông báo Giờ cao điểm: HH:00 - HH:59 (<số đơn> đơn). Bỏ qua <số dòng lỗi> dòng lỗi..

Bẫy 1 & 2: tính " 09:05 " vào giờ 9, cộng các chuỗi lỗi vào <số dòng lỗi>.

Bẫy 3 (Bằng nhau): khi tìm giờ cao điểm, chỉ cập nhật giờ tốt nhất khi counts[h] > max_count (dùng dấu > nghiêm ngặt), nhờ đó giữ khung giờ nhỏ hơn (sớm hơn) khi bằng nhau.

Bẫy 4 (Giờ 1 chữ số): định dạng giờ bằng f"{best_hour:02d}:00 - {best_hour:02d}:59" để giờ 0 thành 00:00, giờ 8 thành 08:00.

Bẫy 5 (Không có đơn hợp lệ): khi max_count == 0 -> trả về Chưa có đơn hàng hợp lệ. Bỏ qua <invalid_count> dòng lỗi..

2. Thiết kế giải pháp và 24 ô đếm
Mọi đơn trong ngày đều rơi vào đúng một trong 24 khung giờ tròn từ 0 đến 23. Để tìm giờ có số đơn lớn nhất, ta chỉ cần biết tổng số đơn của từng giờ chứ không cần giữ từng bản ghi hay sắp xếp danh sách đơn. Một list gồm 24 ô đếm là đủ.

Các ô khác 0 sau danh sách mẫu đầu bài (["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", ...] — giả sử có thêm 1 đơn lúc 20:xx và 2 dòng lỗi nữa để đạt 3 đơn lúc 20h và 3 dòng lỗi như kịch bản):

Ô 9: 1 (từ " 09:05 ")

Ô 13: 1 (từ "13:30")

Ô 20: 3

Ô 21: 1 (từ "21:02")

Các ô còn lại (0..8, 10..12, 14..19, 22..23) đều bằng 0; số dòng lỗi là 3.

3. Thứ tự kiểm tra trong parse_hour(text) và lý do kiểm tra trước int()
Kiểm tra isinstance(text, str); cắt khoảng trắng hai đầu bằng s = text.strip().

Kiểm tra len(s) == 5.

Kiểm tra s[2] == ":".

Tách hh, mm = s[:2], s[3:] và kiểm tra hh.isdigit() and mm.isdigit().

Chuyển hour = int(hh) và minute = int(mm), kiểm tra 0 <= hour <= 23 và 0 <= minute <= 59.

Trả về hour nếu hợp lệ, ngược lại trả về None.

Vì sao kiểm tra độ dài và dấu : trước int(): Tránh cắt lát sai vị trí, tránh lỗi ValueError khi chuỗi rỗng, chứa chữ ("ab:cd"), dấu âm/dấu cộng ("+1:00"), hoặc định dạng khác như "9:05" (4 ký tự).
4. Mã giả cho peak_hour_message(times)
    hàm peak_hour_message(times):
    counts, invalid_count <- count_by_hour(times)
    best_hour <- -1
    max_count <- 0

    Với h chạy từ 0 đến 23:
        # Dùng '>' nghiêm ngặt để khi số đơn bằng nhau, giữ h nhỏ hơn (khung giờ sớm hơn)
        Nếu counts[h] > max_count:
            max_count <- counts[h]
            best_hour <- h

    Nếu max_count == 0:
        Trả về "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."

    hh <- định dạng best_hour thành 2 chữ số (ví dụ 8 -> "08")
    Trả về "Giờ cao điểm: " + hh + ":00 - " + hh + ":59 (" + max_count + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."
5. Mở rộng khung giờ vắng nhất (trong các giờ có ít nhất 1 đơn)
Chỉ cần duyệt thêm qua các ô h từ 0 đến 23 với điều kiện counts[h] > 0, tìm min_count và worst_hour (dùng < nghiêm ngặt nếu muốn ưu tiên giờ sớm hơn khi bằng nhau).
Độ phức tạp không thay đổi: vòng quét vẫn chạy trên 24 ô cố định nên thời gian vẫn là O(n + 24) = O(n) và bộ nhớ phụ vẫn là $O(1)$.
6. Độ phức tạp và so sánh với cách lưu list rồi sắp xếpparse_hour(text): Thời gian O(1), bộ nhớ phụ O(1) (độ dài chuỗi tối đa cố định).count_by_hour(times): Thời gian O(n), bộ nhớ phụ O(1) (chỉ dùng list 24 phần tử và biến đếm lỗi).peak_hour_message(times): Thời gian O(n) (vòng lặp quét 24 ô là hằng số 24), bộ nhớ phụ O(1).So với lưu tất cả giờ vào list rồi sắp xếp: Lưu list tốn bộ nhớ phụ O(n) (hàng trăm nghìn phần tử cho gian hàng lớn) và sắp xếp tốn thời gian O(n \log n); cách 24 ô đếm chỉ tốn bộ nhớ phụ O(1) và thời gian tuyến tính O(n).