Ứng dụng xử lý HTTP REQUEST
Truy cập vào trang web tại 127.0.0.1:8080
Nhập METHOD PATH Và BODY sau đó ấn nút gửi
1. Javascript gửi HTTP Request qua TCP đến SocketServer
2. TCP Socket nhận dữ liệu qua accept()
3. Parsed xử lí dữ liệu để hệ thống dễ dàng xử lí rồi gửi qua router
4. Router nhận dữ liệu kiểm tra và chọn Handler xử lí request
5. Handler xử lý request rồi trả về cho Repond
6. Respond tạo response rồi gửi cho Socket sendall()
# HTTPRequestHandler
Ứng dụng xử lý HTTP Request
