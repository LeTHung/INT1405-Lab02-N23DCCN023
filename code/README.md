# Kiểm chứng RPC qua TCP

Python 3.10 trở lên, thư viện chuẩn. Trong thư mục code, chạy `python rpc_demo.py`.

RegistryStub đóng gói tên thủ tục và tham số, common.rpc tuần tự hóa JSON UTF-8 kết thúc bằng ký tự xuống dòng và truyền qua TCP. Phía server dùng registry.handle_client để giải mã, xử lý rồi trả JSON. Xem ../minh_chung/ket-qua.txt. Trước đăng ký, RESOLVE trả lỗi. Sau REGISTER, cùng tên node-A trả cổng 5101 rồi 5201 sau cập nhật. Kết quả xác nhận cả chiều gọi và chiều trả về.
