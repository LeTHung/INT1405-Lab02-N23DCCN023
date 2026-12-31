# Chương 02 · Đăng ký và tra cứu tên bằng RPC

**INT1405 · Điểm danh** · [Mã nguồn](code/) · [Hướng dẫn](code/README.md)

| Thông tin | Nội dung |
| --- | --- |
| Trường | Học viện Công nghệ Bưu chính Viễn thông - Phân viện Thành phố Hồ Chí Minh |
| Khoa | Công nghệ Thông tin 2 |
| Học phần | INT1405 Hệ thống Phân tán |
| Sinh viên | Lê Tiến Hưng |
| Mã sinh viên | N23DCCN023 |
| Email trường | [n23dccn023@student.ptithcm.edu.vn](mailto:n23dccn023@student.ptithcm.edu.vn) |

## Yêu cầu bài tập

Xây dựng dịch vụ ánh xạ tên sang địa chỉ. Cài đặt stub gọi từ xa, đóng gói tham số dưới dạng JSON qua TCP, phân phối lời gọi tại máy chủ và trả kết quả. Ghi lại cả hai chiều khi tra cứu, đăng ký và thay đổi địa chỉ.

## Dữ liệu và kịch bản mẫu

Tra cứu node-A trước khi đăng ký, đăng ký cổng 5101 rồi cập nhật sang 5201.

## Cài đặt và chạy

Python 3.10 trở lên với thư viện chuẩn. Tải hoặc clone kho mã nguồn. Mở PowerShell tại thư mục gốc của repo và chạy các lệnh sau.

```powershell
cd code
python rpc_demo.py
```

## Kết quả thực thi

Lần đầu trả lỗi chưa có tên. Hai lần tra cứu sau trả đúng 5101 và 5201. Nhật ký phân biệt stub với hàm xử lý phía server.

![Kết quả chạy chương 02](minh_chung/ket-qua.png)

[Xem toàn bộ đầu ra của chương trình](minh_chung/ket-qua.txt)

## Đối chiếu tiêu chí và minh chứng

Bài chọn phương án RPC trong hai lựa chọn RPC và DNS. RegistryStub tạo lời gọi RESOLVE hoặc REGISTER. Hàm rpc tuần tự hóa JSON theo dòng qua TCP. Handler gọi hàm xử lý của registry và trả kết quả về stub. Trong nhật ký, đối chiếu từng cặp mũi tên với dòng dispatch để kiểm tra cả hai chiều.
