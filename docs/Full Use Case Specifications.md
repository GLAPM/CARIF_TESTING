## I. BẢNG TỔNG HỢP DANH MỤC TẤT CẢ USE CASE (USE CASE CATALOG)


| **STT** | **Phân hệ (Package)   image\_9b6c59.png** | **Mã UC** | **Tên Use Case   image\_9b6c59.png**                          | **Tác nhân chính (Actor)   image\_9b6c59.png**     | **Loại quan hệ   image\_9b6c59.png**           |
| ------- | ------------------------------------------- | ---------- | -------------------------------------------------------------- | ----------------------------------------------------- | ------------------------------------------------ |
| 1       | **Tài khoản & Xác thực**^^              | UC-01      | Quản lý hồ sơ cá nhân (Manage Profile)^^                 | Khách hàng VIP^^                                    | Cơ sở                                          |
| 2       |                                             | UC-02      | Đăng nhập hệ thống (Authenticate User)^^                  | Khách vãng lai, VIP, Partner, Sales, Admin^^        | Cơ sở                                          |
| 3       |                                             | UC-03      | Xác thực danh tính 2 lớp (Verify 2FA Token)^^              | Hệ thống (Hỗ trợ xác thực)                      | `<<include>>`từ UC-02^^                         |
| 4       |                                             | UC-04      | Đăng ký tài khoản (Register Account)^^                    | Khách vãng lai^^                                    | Cơ sở                                          |
| 5       | **Đặt lịch & Thanh toán Cọc**^^        | UC-05      | Thanh toán toàn bộ xe 100% (Pay Full Price)^^               | Khách hàng VIP, Đối tác B2B^^                    | Cơ sở                                          |
| 6       |                                             | UC-06      | Thanh toán Napas VietQR (Pay via Napas QR)^^                  | Khách hàng VIP, Đối tác B2B^^                    | Generalization / Kế thừa UC-08^^               |
| 7       |                                             | UC-07      | Thanh toán thẻ quốc tế (Pay via Visa/Mastercard)^^         | Khách hàng VIP, Đối tác B2B^^                    | `<<include>>`vào UC-08^^                        |
| 8       |                                             | UC-08      | Xử lý giao dịch thanh toán (Process Payment Transaction)^^ | Khách hàng VIP, Đối tác B2B, Cổng thanh toán^^ | Cơ sở (Bị include bởi UC-05, UC-07, UC-09)^^ |
| 9       |                                             | UC-09      | Đặt cọc giữ chỗ trực tuyến (Deposit Vehicle Online)^^   | Khách hàng VIP, Đối tác B2B^^                    | Cơ sở                                          |
| 10      |                                             | UC-10      | Áp dụng mã chiết khấu B2B (Apply B2B Voucher)^^           | Đối tác B2B^^                                      | `<<extend>>`từ UC-09^^                          |
| 11      |                                             | UC-11      | Đăng ký lái thử VIP (Book VIP Test Drive)^^               | Khách hàng VIP^^                                    | Cơ sở                                          |
| 12      |                                             | UC-12      | Chọn địa điểm lái thử (Select Drive Location)^^         | Khách hàng VIP^^                                    | `<<include>>`từ UC-11^^                         |
| 13      |                                             | UC-13      | Xuất biên lai cọc điện tử (Issue Electronic Receipt)^^   | Hệ thống SMS/Email^^                                | `<<include>>`từ UC-08^^                         |
| 14      | **Trưng bày & Cấu hình số hóa**^^     | UC-14      | Xem thông số Bento Grid (View Bento Specs)^^                 | Khách vãng lai^^                                    | Cơ sở                                          |
| 15      |                                             | UC-15      | Đổi màu sơn ngoại thất (Customize Car Color)^^           | Khách vãng lai^^                                    | Cơ sở                                          |
| 16      |                                             | UC-16      | Xem thư viện cận cảnh (View Detail Gallery)^^              | Khách vãng lai^^                                    | Cơ sở                                          |
| 17      |                                             | UC-17      | Lọc dòng xe (Filter Cars by Brand)^^                         | Khách vãng lai^^                                    | Cơ sở                                          |
| 18      |                                             | UC-18      | Trải nghiệm hình ảnh (Explore Scrollytelling)^^            | Khách vãng lai^^                                    | Cơ sở                                          |
| 19      |                                             | UC-19      | Tính khấu trừ thuế DN (Calculate Tax Deduction)^^          | Khách vãng lai, Đối tác B2B^^                    | Cơ sở                                          |
| 20      | **Vận hành & Quản trị Sales (CRM)**^^   | UC-20      | Quản lý danh sách khách Leads (Manage Sales Leads)^^       | Chuyên viên Tư vấn (Sales Rep)^^                  | Cơ sở                                          |
| 21      |                                             | UC-21      | Cập nhật tiến độ giao xe (Update Delivery Status)^^       | Chuyên viên Tư vấn (Sales Rep)^^                  | Cơ sở                                          |
| 22      |                                             | UC-22      | Phê duyệt lịch lái thử (Approve Test Drive)^^             | Chuyên viên Tư vấn, Super Admin^^                 | Cơ sở                                          |
| 23      |                                             | UC-23      | Phân bổ xe trưng bày (Allocate Test Car)^^                 | Chuyên viên Tư vấn (Sales Rep)^^                  | `<<include>>`từ UC-22^^                         |
| 24      | **Quản trị Kho & Giám sát SOC**^^       | UC-24      | Điều chỉnh biểu giá niêm yết (Update Listed Price)^^    | Quản trị viên & SOC (Super Admin)^^                | Cơ sở                                          |
| 25      |                                             | UC-25      | Theo dõi báo cáo doanh thu (Monitor Revenue Reports)^^      | Quản trị viên & SOC (Super Admin)^^                | Cơ sở                                          |
| 26      |                                             | UC-26      | Giám sát nhật ký an ninh (Monitor Audit Logs)^^            | Quản trị viên & SOC (Super Admin)^^                | Cơ sở                                          |
| 27      |                                             | UC-27      | Truy vết địa chỉ IP cảnh báo (Trace Security Breach)^^   | Quản trị viên & SOC (Super Admin)^^                | `<<extend>>`từ UC-26^^                          |
| 28      |                                             | UC-28      | Quản lý kho xe theo số VIN (Manage Inventory VIN)^^         | Quản trị viên & SOC (Super Admin)^^                | Cơ sở                                          |

## II. BẢNG ĐẶC TẢ CHI TIẾT CÁC USE CASE THEO CHUẨN IEEE

### PHÂN HỆ 1: TÀI KHOẢN & XÁC THỰC

^^#### UC-01: Quản lý hồ sơ cá nhân (Manage Profile)

^^* **Tác nhân chính:** Khách hàng VIP^^

* **Mô tả:** Cho phép khách hàng VIP xem và cập nhật thông tin cá nhân, xem hạn mức thành viên và lịch sử các hợp đồng cọc xe^^.
* **Tiền điều kiện:** Người dùng đã đăng nhập tài khoản VIP thành công^^.
* **Hậu điều kiện:** Dữ liệu người dùng trong bảng `users` được cập nhật.
* **Luồng chính (Main Flow):**
  1. Người dùng chọn mục "Hồ sơ cá nhân" trên thanh Header.
  2. Hệ thống gọi `GET /api/user/profile` và hiển thị form thông tin: Họ tên, Email, SĐT, Địa chỉ, Danh sách hợp đồng cọc.
  3. Người dùng cập nhật lại thông tin liên hệ và bấm "Lưu thay đổi".
  4. Hệ thống kiểm tra tính hợp lệ của dữ liệu và ghi nhận vào cơ sở dữ liệu.
  5. Hệ thống hiển thị thông báo "Cập nhật hồ sơ thành công".
* **Luồng ngoại lệ (Exception Flow):** SĐT hoặc Email trùng với tài khoản khác **\$\\rightarrow\$** Hệ thống cảnh báo lỗi và yêu cầu nhập lại.

#### UC-02: Đăng nhập hệ thống (Authenticate User)

^^* **Tác nhân chính:** Khách vãng lai, VIP, Đối tác, Sales, Admin^^

* **Mô tả:** Xác thực người dùng khi truy cập vào các tính năng bảo mật hoặc trang quản trị^^.
* **Tiền điều kiện:** Người dùng đã có tài khoản trên hệ thống.
* **Hậu điều kiện:** Cấp phát phiên làm việc (JWT Token) kèm thông tin quyền hạn (`Role`).
* **Luồng chính (Main Flow):**
  1. Người dùng mở modal đăng nhập, nhập Email/SĐT và Mật khẩu.
  2. Người dùng nhấn nút "Đăng nhập".
  3. Hệ thống kiểm tra thông tin trong cơ sở dữ liệu (`BCryptPasswordEncoder`).
  4. Hệ thống gọi thực thi Use Case con: **UC-03 (Xác thực danh tính 2 lớp - Verify 2FA Token)**^^.
  5. Khi xác thực 2FA thành công, hệ thống sinh mã JWT Token và lưu vào `localStorage`.
  6. Hệ thống chuyển đổi trạng thái giao diện Header sang thông tin người dùng đã đăng nhập.
* **Luồng ngoại lệ (Exception Flow):** Nhập sai thông tin quá 5 lần **\$\\rightarrow\$** Khóa tài khoản tạm thời 15 phút và ghi nhận log an ninh cảnh báo.

#### UC-03: Xác thực danh tính 2 lớp (Verify 2FA Token)

^^* **Tác nhân:** Hệ thống xác thực (`<<include>>` từ UC-02)^^

* **Mô tả:** Kiểm tra mã OTP bảo mật gửi về thiết bị cá nhân đối với tài khoản VIP, Sales và Admin^^.
* **Luồng chính:**
  1. Hệ thống tự động sinh mã OTP ngẫu nhiên gồm 6 chữ số và gửi qua SMS/Email.
  2. Người dùng nhập mã OTP lên màn hình xác thực trong vòng 120 giây.
  3. Hệ thống đối chiếu mã; nếu trùng khớp, cho phép hoàn tất luồng đăng nhập UC-02.
* **Luồng ngoại lệ:** Mã OTP hết hạn hoặc sai quá 3 lần **\$\\rightarrow\$** Yêu cầu người dùng bấm "Gửi lại mã mới".

#### UC-04: Đăng ký tài khoản (Register Account)

^^* **Tác nhân chính:** Khách vãng lai^^

* **Mô tả:** Cho phép khách chưa có tài khoản đăng ký thành viên VIP hoặc Đối tác doanh nghiệp^^.
* **Luồng chính:**
  1. Khách hàng bấm "Đăng ký" trên Header.
  2. Điền form: Họ tên, Số điện thoại, Email, Mật khẩu, Chọn loại tài khoản (Cá nhân VIP / Doanh nghiệp Đối tác)^^.
  3. Hệ thống kiểm tra trùng lặp thông tin; nếu hợp lệ, tạo bản ghi trong bảng `users` với vai trò tương ứng (`ROLE_VIP_CLIENT` hoặc `ROLE_PARTNER`)^^.
  4. Hệ thống tự động chuyển sang trạng thái đã đăng nhập.

### PHÂN HỆ 2: ĐẶT LỊCH & THANH TOÁN CỌC

^^#### UC-09: Đặt cọc giữ chỗ trực tuyến (Deposit Vehicle Online)

^^* **Tác nhân chính:** Khách hàng VIP, Đối tác B2B^^

* **Mô tả:** Khách hàng tiến hành đặt cọc trước 10% giá niêm yết để khóa quyền sở hữu xe theo số VIN^^.
* **Tiền điều kiện:** Xe chọn đang ở trạng thái `AVAILABLE` trong kho^^.
* **Luồng chính:**
  1. Khách hàng bấm "ĐẶT CỌC XE NGAY" trên trang `detail.html`^^.
  2. Hệ thống điều hướng sang `checkout.html?carId={id}&action=deposit`^^.
  3. Hệ thống tự động tính mức cọc: **\$\\text{Tiền cọc} = \\text{Giá xe} \\times 10\\%\$**.
  4. Bật điều kiện mở rộng: Hệ thống kiểm tra quyền của Đối tác để kích hoạt **UC-10 (Áp dụng mã chiết khấu B2B)** nếu có^^.
  5. Hệ thống gọi thực thi Use Case bắt buộc: **UC-08 (Xử lý giao dịch thanh toán)**^^.
  6. Sau khi thanh toán thành công, trạng thái xe đổi sang `DEPOSITED`.

#### UC-10: Áp dụng mã chiết khấu B2B (Apply B2B Voucher)

^^* **Tác nhân:** Đối tác B2B (`<<extend>>` từ UC-09)^^

* **Mô tả:** Cho phép đối tác showroom nhập mã hợp đồng doanh nghiệp để khấu trừ thêm từ 2% đến 5% tiền cọc^^.
* **Luồng chính:**
  1. Đối tác nhập mã voucher tại trang checkout và nhấn "Áp dụng".
  2. Hệ thống kiểm tra mã voucher, tính toán lại số tiền thanh toán thực tế và cập nhật lại giao diện đơn hàng.

#### UC-05: Thanh toán toàn bộ xe 100% (Pay Full Price)

^^* **Tác nhân chính:** Khách hàng VIP, Đối tác B2B^^

* **Mô tả:** Khách hàng chọn phương thức trả thẳng 100% giá trị hợp đồng để nhận gói giao xe tận nhà^^.
* **Luồng chính:** Tương tự UC-09 nhưng hệ thống tính số tiền cần thanh toán là 100% giá xe và gọi đến **UC-08 (Xử lý giao dịch thanh toán)**^^.

#### UC-08: Xử lý giao dịch thanh toán (Process Payment Transaction)

^^* **Tác nhân:** Cổng thanh toán, Khách hàng VIP, Đối tác B2B^^

* **Mô tả:** Trung tâm xử lý giao dịch điều hướng sang các cổng thanh toán trung gian^^.
* **Luồng chính:**
  1. Người dùng lựa chọn kênh: **UC-06 (Napas VietQR)** hoặc **UC-07 (Thẻ quốc tế Visa/Mastercard)**^^.
  2. Cổng thanh toán xác nhận giao dịch thành công (qua Webhook/IPN Callback)^^.
  3. Hệ thống tạo mã hóa đơn và bắt buộc gọi thực thi: **UC-13 (Xuất biên lai cọc điện tử)**^^.

#### UC-06: Thanh toán Napas VietQR (Pay via Napas QR)

^^* **Tác nhân:** Khách hàng VIP, Cổng thanh toán^^

* **Luồng chính:** Hệ thống tạo mã VietQR động chứa số tiền cọc và nội dung chuyển khoản định danh; khách hàng dùng ứng dụng Mobile Banking quét mã thanh toán trong 15 phút^^.

#### UC-07: Thanh toán thẻ quốc tế (Pay via Visa/Mastercard)

^^* **Tác nhân:** Khách hàng VIP, Cổng thanh toán^^

* **Luồng chính:** Khách hàng nhập số thẻ, ngày hết hạn, mã CVV; hệ thống gửi yêu cầu xác thực 3D-Secure qua OTP của ngân hàng phát hành thẻ để hoàn tất^^.

#### UC-13: Xuất biên lai cọc điện tử (Issue Electronic Receipt)

^^* **Tác nhân:** Hệ thống SMS/Email (`<<include>>` từ UC-08)^^

* **Luồng chính:** Hệ thống sinh mã hợp đồng (VD: `LP-ORD-2026-8899`) kèm file PDF biên lai cọc có chữ ký số điện tử của LuxPrime và tự động gửi qua Email/SMS của khách hàng^^.

#### UC-11: Đăng ký lái thử VIP (Book VIP Test Drive)

^^* **Tác nhân chính:** Khách hàng VIP^^

* **Mô tả:** Khách hàng đặt lịch trải nghiệm thực tế xe tại nhà hoặc tại phòng trưng bày^^.
* **Luồng chính:**
  1. Khách hàng bấm "Đặt Lái Thử VIP" tại trang chi tiết xe^^.
  2. Hệ thống gọi thực thi Use Case con: **UC-12 (Chọn địa điểm lái thử)**^^.
  3. Khách hàng chọn ngày, giờ và xác nhận đặt lịch.
  4. Hệ thống lưu trạng thái lịch hẹn là `PENDING` vào bảng `test_drives` và thông báo cho bộ phận Sales.

#### UC-12: Chọn địa điểm lái thử (Select Drive Location)

^^* **Tác nhân:** Khách hàng VIP (`<<include>>` từ UC-11)^^

* **Luồng chính:** Khách hàng chọn một trong hai hình thức: *Trải nghiệm tại Showroom* hoặc *Giao xe trải nghiệm tận nhà* (nhập địa chỉ cụ thể)^^.

### PHÂN HỆ 3: TRƯNG BÀY & CẤU HÌNH SỐ HÓA

^^#### UC-14: Xem thông số Bento Grid (View Bento Specs)

^^* **Tác nhân chính:** Khách vãng lai, VIP, Đối tác^^

* **Mô tả:** Hiển thị toàn diện các thông số kỹ thuật xe dưới dạng thẻ Bento trực quan (Động cơ, Mã lực, Hộp số, Tăng tốc 0-100, Tốc độ tối đa)^^.

#### UC-15: Đổi màu sơn ngoại thất (Customize Car Color)

^^* **Tác nhân chính:** Khách vãng lai, VIP^^

* **Mô tả:** Người dùng bấm vào các chấm tròn màu sơn (Xanh Emerald, Đỏ Crimson, Vàng Kim, Đen Bóng) để đổi ảnh xe ở trung tâm theo màu sơn đã chọn^^.

#### UC-16: Xem thư viện cận cảnh (View Detail Gallery)

^^* **Tác nhân chính:** Khách vãng lai, VIP^^

* **Mô tả:** Hiển thị các hình ảnh chụp macro chất lượng cao: Khoang nội thất/vô lăng, mâm hợp kim thể thao, dải đèn sau^^.

#### UC-17: Lọc dòng xe theo hãng (Filter Cars by Brand)

^^* **Tác nhân chính:** Khách vãng lai, VIP^^

* **Mô tả:** Người dùng chuyển đổi giữa 2 tab thương hiệu độc quyền: `[BMW]` và `[Porsche]` để lọc toàn bộ danh mục xe tương ứng^^.

#### UC-18: Trải nghiệm hình ảnh (Explore Scrollytelling)

^^* **Tác nhân chính:** Khách vãng lai, VIP^^

* **Mô tả:** Khi người dùng lăn chuột, hệ thống tự động "hít" theo trục dọc (`scroll-snap`), hiển thị hiệu ứng trượt mượt mà từng phân đoạn của xe theo câu chuyện thương hiệu^^.

#### UC-19: Tính khấu trừ thuế DN (Calculate Tax Deduction)

^^* **Tác nhân chính:** Khách vãng lai, Đối tác B2B^^

* **Mô tả:** Công cụ tự động tính toán mức khấu trừ chi phí hợp lý vào thuế thu nhập doanh nghiệp hàng tháng khi mua hoặc thuê mua xe sang^^.

### PHÂN HỆ 4: VẬN HÀNH & QUẢN TRỊ SALES (CRM)

^^#### UC-20: Quản lý danh sách khách Leads (Manage Sales Leads)

^^* **Tác nhân chính:** Chuyên viên Tư vấn (Sales Rep)^^

* **Mô tả:** Tiếp nhận thông tin khách hàng tiềm năng vừa đăng ký tư vấn, cập nhật trạng thái (Mới **\$\\rightarrow\$** Đang liên hệ **\$\\rightarrow\$** Đã báo giá **\$\\rightarrow\$** Đã chốt) và ghi chú lịch sử chăm sóc^^.

#### UC-21: Cập nhật tiến độ giao xe (Update Delivery Status)

^^* **Tác nhân chính:** Chuyên viên Tư vấn (Sales Rep)^^

* **Mô tả:** Cập nhật trạng thái chuẩn bị xe, ngày giờ điều xe chuyên dụng chở đến tận nhà bàn giao cho khách hàng sau khi đã cọc đủ^^.

#### UC-22: Phê duyệt lịch lái thử (Approve Test Drive)

^^* **Tác nhân chính:** Chuyên viên Tư vấn, Super Admin^^

* **Mô tả:** Kiểm tra các yêu cầu đăng ký lái thử mới, liên hệ xác thực và duyệt lịch hẹn^^.
* **Luồng chính:**
  1. Sales xem danh sách lịch hẹn đang ở trạng thái `PENDING`^^.
  2. Bấm "Duyệt lịch", hệ thống bắt buộc gọi: **UC-23 (Phân bổ xe trưng bày)**^^.
  3. Chuyển trạng thái lịch hẹn sang `CONFIRMED` và gửi tin nhắn xác nhận cho khách.

#### UC-23: Phân bổ xe trưng bày (Allocate Test Car)

^^* **Tác nhân:** Chuyên viên Tư vấn (`<<include>>` từ UC-22)^^

* **Mô tả:** Gán một chiếc xe thực tế cụ thể trong kho có trạng thái `SHOWROOM_ONLY` hoặc `AVAILABLE` vào khung giờ hẹn của khách để tránh xung đột lịch xe^^.

### PHÂN HỆ 5: QUẢN TRỊ KHO & GIÁM SÁT SOC

^^#### UC-24: Điều chỉnh biểu giá niêm yết (Update Listed Price)

^^* **Tác nhân chính:** Quản trị viên & SOC (Super Admin)^^

* **Mô tả:** Thay đổi giá niêm yết xe hoặc mức khấu trừ thuế; hệ thống tự động lưu vết sự kiện vào `audit_logs`^^.

#### UC-25: Theo dõi báo cáo doanh thu (Monitor Revenue Reports)

^^* **Tác nhân chính:** Quản trị viên & SOC (Super Admin)^^

* **Mô tả:** Hiển thị 4 thẻ KPI tổng quan: Doanh thu tiền cọc, số lịch hẹn trong ngày, lượng khách Leads mới và số lượng xe còn trống trong kho^^.

#### UC-28: Quản lý kho xe theo số VIN (Manage Inventory VIN)

^^* **Tác nhân chính:** Quản trị viên & SOC (Super Admin)^^

* **Mô tả:** Thêm mới, xóa, cập nhật thông tin vật lý của từng xe theo số định danh VIN, vị trí kho (Đà Nẵng, Hà Nội, TP.HCM) và tình trạng kiểm định^^.

#### UC-26: Giám sát nhật ký an ninh (Monitor Audit Logs)

^^* **Tác nhân chính:** Quản trị viên & SOC (Super Admin)^^

* **Mô tả:** Theo dõi toàn bộ lịch sử truy cập, thay đổi dữ liệu, các hành động của tài khoản quản trị theo thời gian thực^^.
* **Luồng chính:**
  1. Admin mở Tab "Nhật ký An ninh & Vận hành"^^.
  2. Hệ thống tải 50 bản ghi log mới nhất kèm địa chỉ IP và mức độ cảnh báo (`INFO`, `WARN`, `CRITICAL`)^^.
  3. Bật điều kiện mở rộng: Nếu phát hiện dấu hiệu xâm nhập, hệ thống kích hoạt **UC-27 (Truy vết địa chỉ IP cảnh báo)**^^.

#### UC-27: Truy vết địa chỉ IP cảnh báo (Trace Security Breach)

^^* **Tác nhân:** Quản trị viên & SOC (`<<extend>>` từ UC-26)^^

* **Mô tả:** Tự động lọc và truy vết nguồn gốc các cuộc tấn công Brute-force hoặc các yêu cầu API trái phép, cho phép Admin thực hiện chặn IP tạm thời trên hệ thống tường lửa^^.
