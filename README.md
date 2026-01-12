Hệ thống được xây dựng theo mô hình Docker-based hiện đại, kết hợp giữa mô phỏng router Cisco và tự động backup cấu hình mạng, phù hợp cho mục đích học tập, lab thực hành và triển khai nội bộ. 
Giải pháp hỗ trợ backup tự động theo lịch (cron) với thời gian mặc định vào 2 giờ sáng mỗi ngày, giúp đảm bảo cấu hình mạng luôn được sao lưu định kỳ mà không cần thao tác thủ công. 
Hệ thống cho phép backup song song nhiều router cùng lúc, giúp tiết kiệm thời gian và tối ưu hiệu suất. Nội dung backup bao gồm running-config, startup-config và thông tin version của router, đảm bảo đầy đủ dữ liệu cần thiết để phục hồi khi xảy ra sự cố. 
Các bản sao lưu cũ hơn 30 ngày sẽ được tự động xóa, giúp quản lý dung lượng lưu trữ hiệu quả. Toàn bộ quá trình đều được ghi log chi tiết kèm timestamp, hỗ trợ việc theo dõi, kiểm tra và audit hệ thống.

Bên cạnh chức năng backup, hệ thống tích hợp Router Simulator gồm 3 router Cisco mô phỏng theo mô hình Core – Distribution – Access, phản ánh cấu trúc mạng doanh nghiệp cơ bản. Người dùng có thể thao tác cấu hình thực sự thông qua CLI với các lệnh quen thuộc trong chế độ configure terminal. Cấu hình router được lưu trữ persistent, đảm bảo không bị mất dữ liệu khi container khởi động lại. 
Simulator hỗ trợ đầy đủ các lệnh Cisco IOS cơ bản như show running-config, show startup-config, hostname, interface, ip address, description, banner motd, write memory và copy running-config startup-config, đáp ứng tốt nhu cầu học và thực hành mạng.

Toàn bộ hệ thống được triển khai theo kiến trúc multi-container, sử dụng Docker Compose để orchestration, giúp dễ dàng deploy, scale và quản lý. 
Các container hoạt động trong isolated networking, tăng tính bảo mật, hạn chế xung đột và đảm bảo sự ổn định cho hệ thống.

<img width="1472" height="754" alt="image" src="https://github.com/user-attachments/assets/2ce778cf-4b88-4bba-9f9b-7847abb21679" />


<img width="1462" height="286" alt="image" src="https://github.com/user-attachments/assets/2daea272-5ae1-48f1-a205-f181b590b97e" />


<img width="1473" height="293" alt="image" src="https://github.com/user-attachments/assets/0ec24946-99bb-4cc0-acc2-7b93a7ad82c1" />


<img width="1883" height="901" alt="image" src="https://github.com/user-attachments/assets/d324d7ae-d758-43f4-b829-e740f906fe29" />


<img width="1906" height="314" alt="image" src="https://github.com/user-attachments/assets/23a0b680-2999-47d7-82b0-15b39ccc5fa6" />
