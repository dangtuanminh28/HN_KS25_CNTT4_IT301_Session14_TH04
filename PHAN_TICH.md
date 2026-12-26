# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output


| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                                                                                                                                                                                          | Thông báo trong các bẫy                                                                                                |
| ----------- | ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| 1           | code_text(str)          | "Mời vào, ghế"                                                                                                                                                                                                     | - Vé lạ: "Vé không thuộc suất chiếu này: (mã)"<br />- Vé đã quét: "Vé (mã vé) đã quét, ghế (mã ghế)" |
| 2           | code_text(str)          | "Đã hoàn vé, ghế (mã ghế) được mở bán lại."                                                                                                                                                              | - Vé lạ: "Vé không thuộc suất chiếu này: (mã)"<br />- Vé đã quét: "Vé đã quét, không hoàn được"      |
| 3           | choice_mini(str)        | Menu phụ:<br />- Chức năng 1: "Đã vào k/n khách"<br />- Chức năng 2: <br /> - Có khách chờ: "Chưa vào: (mã_khách)(mã ghế)" theo thứ tự bán<br /> - Hết khách chờ:"Chưa vào: không có" | Nhập sai chức năng phụ:"Lựa chọn không hợp lệ."                                                                   |
| 4           | Không có              | "Đã vào k/n khách. Đóng cửa phòng chiếu!"                                                                                                                                                                    | Nhập sai chức năng:"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."                                     |

## 2. Luồng chương trình

- Tạo tickets bằng make_show() và scanned là set rỗng, rồi lặp: in menu, đọc lựa chọn 1 đến 4

  - Chức năng 1: hỏi mã vé, gọi scan
  - Chức năng 2: hỏi mã vé, gọi refund
  - Chức năng 3: hiện menu phụ, gọi arrived_line hoặc not_arrived.
  - Chức năng 4: in số khách đã vào rồi dừng
- Còn lại in: "Lỗi: <thông báo>", chương trình không dừng

## 3. Sau từng thao tác


| Thao tác                 | scanned    | Số vé của suất | Kết quả                                         |
| ------------------------- | ---------- | ------------------ | ------------------------------------------------- |
| Quét lt1001              | {"LT1001"} | 8                  | Mời vào, ghế F07.                              |
| Quét lại LT1001         | {"LT1001"} | 8                  | Lỗi: Vé LT1001 đã quét, ghế F07             |
| Hoàn LT1002              | {"LT1001"} | 7                  | Đã hoàn vé, ghế F08 được mở bán lại    |
| Hoàn LT1001 (đã quét) | {"LT1001"} | 7                  | Lỗi: Vé đã quét, không hoàn được        |
| Quét LT9999 (vé lạ)    | {"LT1001"} | 7                  | Lỗi: Vé không thuộc suất chiếu này: LT9999 |
| Thống kê 1 (Đã vào)  | {"LT1001"} | 7                  | Đã vào 1/7 khách                              |
| Thoát                    | {"LT1001"} | 7                  | Đã vào 1/7 khách. Đóng cửa phòng chiếu!  |

## 4. Dict, set và Big-O

Vì:

- tickets là dict: cần ánh xạ mã vé đến ghế, xóa vé khi hoàn và giữ thứ tự bán cho not_arrived
- scanned là set: chỉ cần kiểm tra đã vào chưa, chống trùng và thêm/xóa nhanh

Big-O:
- scan: O(1)
- refund: O(1)
- not_arrived: O(n)