
**#Cisco-Router-Backup-System-v-i-Docker**


Hệ thống được xây dựng theo mô hình Docker-based hiện đại, kết hợp giữa mô phỏng router Cisco và tự động backup cấu hình mạng, phù hợp cho mục đích học tập, lab thực hành và triển khai nội bộ. 
Giải pháp hỗ trợ backup tự động theo lịch (cron) với thời gian mặc định vào 2 giờ sáng mỗi ngày, giúp đảm bảo cấu hình mạng luôn được sao lưu định kỳ mà không cần thao tác thủ công. 
Hệ thống cho phép backup song song nhiều router cùng lúc, giúp tiết kiệm thời gian và tối ưu hiệu suất. Nội dung backup bao gồm running-config, startup-config và thông tin version của router, đảm bảo đầy đủ dữ liệu cần thiết để phục hồi khi xảy ra sự cố. 
Các bản sao lưu cũ hơn 30 ngày sẽ được tự động xóa, giúp quản lý dung lượng lưu trữ hiệu quả. Toàn bộ quá trình đều được ghi log chi tiết kèm timestamp, hỗ trợ việc theo dõi, kiểm tra và audit hệ thống.

Bên cạnh chức năng backup, hệ thống tích hợp Router Simulator gồm 3 router Cisco mô phỏng theo mô hình Core – Distribution – Access, phản ánh cấu trúc mạng doanh nghiệp cơ bản. Người dùng có thể thao tác cấu hình thực sự thông qua CLI với các lệnh quen thuộc trong chế độ configure terminal. Cấu hình router được lưu trữ persistent, đảm bảo không bị mất dữ liệu khi container khởi động lại. 
Simulator hỗ trợ đầy đủ các lệnh Cisco IOS cơ bản như show running-config, show startup-config, hostname, interface, ip address, description, banner motd, write memory và copy running-config startup-config, đáp ứng tốt nhu cầu học và thực hành mạng.

Toàn bộ hệ thống được triển khai theo kiến trúc multi-container, sử dụng Docker Compose để orchestration, giúp dễ dàng deploy, scale và quản lý. 
Các container hoạt động trong isolated networking, tăng tính bảo mật, hạn chế xung đột và đảm bảo sự ổn định cho hệ thống.

Link video Demo:

https://youtu.be/XbQ0PXjj2PY


File config được lưu ở đường dẫn sau:


<img width="1239" height="578" alt="image" src="https://github.com/user-attachments/assets/2277e9fd-5e45-4586-94c9-d7fc750623c4" />

