# TÀI LIỆU ĐẶC TẢ YÊU CẦU PHẦN MỀM (SRS)

## HỆ THỐNG QUẢN LÝ VÀ PHÂN PHỐI XE SANG TRỰC TUYẾN - LUXPRIME SHOWROOM

* **Tên dự án:** LuxPrime Showroom (BMW & Porsche Official Showcase & Booking)
* **Phiên bản:** 1.0.0
* **Tiêu chuẩn:** IEEE 830-1998 Software Requirements Specification format
* **Trạng thái:** Bản hoàn thiện bàn giao & tích hợp

## MỤC LỤC

1. [GIỚI THIỆU (INTRODUCTION)](https://gemini.google.com/app/b5e65a41e99e2557?hl=vi#1-gi%E1%BB%9Bi-thi%E1%BB%87u-introduction "null")
   * **1.1. Mục đích (Purpose)**
   * **1.2. Phạm vi sản phẩm (Scope)**
   * **1.3. Định nghĩa, Từ viết tắt (Definitions & Acronyms)**
   * **1.4. Tài liệu tham chiếu (References)**
   * **1.5. Tổng quan tài liệu (Overview)**
2. [MÔ TẢ TỔNG QUAN (OVERALL DESCRIPTION)](https://gemini.google.com/app/b5e65a41e99e2557?hl=vi#2-m%C3%B4-t%E1%BA%A3-t%E1%BB%95ng-quan-overall-description "null")
   * **2.1. Phối cảnh sản phẩm (Product Perspective)**
   * **2.2. Chức năng chính của hệ thống (Product Functions)**
   * **2.3. Đặc điểm đối tượng người dùng (User Classes and Characteristics)**
   * **2.4. Môi trường vận hành (Operating Environment)**
   * **2.5. Ràng buộc thiết kế và triển khai (Design & Implementation Constraints)**
   * **2.6. Giả định và phụ thuộc (Assumptions and Dependencies)**
3. [YÊU CẦU GIAO DIỆN HỆ THỐNG (SYSTEM INTERFACE REQUIREMENTS)](https://gemini.google.com/app/b5e65a41e99e2557?hl=vi#3-y%C3%AAu-c%E1%BA%A7u-giao-di%E1%BB%87n-h%E1%BB%87-th%E1%BB%91ng-system-interface-requirements "null")
   * **3.1. Giao diện người dùng (User Interfaces)**
   * **3.2. Giao diện phần cứng (Hardware Interfaces)**
   * **3.3. Giao diện phần mềm (Software Interfaces)**
   * **3.4. Giao diện truyền thông (Communications Interfaces)**
4. [YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)](https://gemini.google.com/app/b5e65a41e99e2557?hl=vi#4-y%C3%AAu-c%E1%BA%A7u-ch%E1%BB%A9c-n%C4%83ng-functional-requirements "null")
   * **4.1. Phân hệ Xác thực & Phân quyền (Authentication & RBAC)**
   * **4.2. Phân hệ Trải nghiệm Showcase & Tương tác sản phẩm (Interactive Showcase)**
   * **4.3. Phân hệ Chi tiết xe & Đặt cấu hình (Configurator & Vehicle Detail)**
   * **4.4. Phân hệ Đặt cọc & Thanh toán (Checkout & Payment Gateway)**
   * **4.5. Phân hệ Quản trị & Vận hành Bán hàng (Admin & SOC Dashboard)**
5. [YÊU CẦU PHI CHỨC NĂNG (NON-FUNCTIONAL REQUIREMENTS)](https://gemini.google.com/app/b5e65a41e99e2557?hl=vi#5-y%C3%AAu-c%E1%BA%A7u-phi-ch%E1%BB%A9c-n%C4%83ng-non-functional-requirements "null")
   * **5.1. Hiệu năng (Performance)**
   * **5.2. Độ tin cậy & Sẵn sàng (Reliability & Availability)**
   * **5.3. Bảo mật (Security)**
   * **5.4. Khả năng bảo trì & Mở rộng (Maintainability)**
6. [MÔ HÌNH DỮ LIỆU & KIẾN TRÚC HỆ THỐNG](https://gemini.google.com/app/b5e65a41e99e2557?hl=vi#6-m%C3%B4-h%C3%ACnh-d%E1%BB%AF-li%E1%BB%87u--ki%E1%BA%BFn-tr%C3%BAc-h%E1%BB%87-th%E1%BB%91ng "null")
   * **6.1. Sơ đồ cơ sở dữ liệu quan hệ (ERD Schema)**
   * **6.2. Luồng thanh toán & Chuyển hướng màn hình (Sequence Flow)**

## 1. GIỚI THIỆU (INTRODUCTION)

### 1.1. Mục đích (Purpose)

**Tài liệu này xác định chi tiết các yêu cầu nghiệp vụ, yêu cầu chức năng, yêu cầu phi chức năng và kiến trúc kỹ thuật của hệ thống ****LuxPrime Luxury Car Showroom****. Mục tiêu của hệ thống là cung cấp một nền tảng bán lẻ và trưng bày trực tuyến ứng dụng công nghệ tương tác Scrollytelling cho hai thương hiệu xe sang hàng đầu: ****BMW** và **Porsche****.**

### 1.2. Phạm vi sản phẩm (Scope)

**Hệ thống phần mềm bao gồm:**

* **Frontend Portal (Client Side):** Chạy trên nền tảng web (Port 5050), áp dụng phong cách thiết kế Minimalist Luxury, Scrollytelling, và Bento Grid specs.
* **Backend API Service:** Nền tảng Spring Boot 3 RESTful Web Service kết nối cơ sở dữ liệu MySQL (`<span class="selected">car_showroom</span>`), chịu trách nhiệm xử lý logic nghiệp vụ, xác thực JWT, điều phối thanh toán đặt cọc và quản lý tài nguyên kho xe.
* **Phạm vi thương hiệu:** Giới hạn chuyên sâu trong hệ sinh thái sản phẩm chính hãng của **BMW** (AMG, Maybach, G-Class) và **Porsche** (F SPORT, Luxury, Takumi Sedan & SUV).

### 1.3. Định nghĩa, Từ viết tắt (Definitions & Acronyms)

* **RBAC:** Role-Based Access Control (Kiểm soát truy cập dựa trên vai trò).
* **Bento Grid:** Phong cách bố cục hiển thị dữ liệu dạng các ô vuông/chữ nhật bất đối xứng lấy cảm hứng từ hộp cơm Bento của Nhật Bản.
* **Scrollytelling:** Kỹ thuật cuộn trang kết hợp chuyển động hình ảnh để truyền tải câu chuyện sản phẩm.
* **VIN:** Vehicle Identification Number (Số khung nhận dạng xe).
* **SOC:** Security Operations Center / System Operations Center (Hệ thống giám sát vận hành và nhật ký bảo mật).
* **CORS:** Cross-Origin Resource Sharing.

### 1.4. Tài liệu tham chiếu (References)

* **IEEE Std 830-1998: Recommended Practice for Software Requirements Specifications.**
* **Spring Boot Framework 3.x Documentation.**
* **BMW & Porsche Official Product Guidelines & Specifications.**

## 2. MÔ TẢ TỔNG QUAN (OVERALL DESCRIPTION)

### 2.1. Phối cảnh sản phẩm (Product Perspective)

**LuxPrime là hệ thống độc lập được xây dựng theo mô hình Client-Server phân tách:**

* **Presentation Layer:** Giao diện HTML5, Tailwind CSS, Vanilla JS thuần tối ưu hiệu năng.
* **Application Layer:** Java Spring Boot (Spring Web, Spring Data JPA, Spring Security).
* **Data Layer:** MySQL 8.0 Server (`<span class="selected">car_showroom</span>`).
* **Integration Layer:** Cổng thanh toán trực tuyến (Mã QR VietQR/NAPAS 24/7, Cổng thẻ quốc tế Visa/Mastercard).

```
[Trình duyệt Khách hàng / Admin (Port 5050)]
                    |
                    | (HTTP/JSON - RESTful API, CORS Allowed)
                    v
[Spring Boot Backend Application (Port 8080)]
                    |
                    | (JDBC Driver / Hibernate ORM)
                    v
       [MySQL Database (Port 3306)]

```

### 2.2. Chức năng chính của hệ thống (Product Functions)

1. **Showroom Showcase:** Trải nghiệm chuyển đổi trực quan giữa BMW và Porsche không giật lag.
2. **Car Visualizer & Color Configurator:** Trưng bày chi tiết xe góc 360°, đổi màu ngoại thất thời gian thực, hiển thị thông số Bento Grid.
3. **VIP Test Drive Booking:** Đăng ký lịch lái thử tại nhà hoặc tại Showroom.
4. **Deposit & Checkout Engine:** Hệ thống đặt cọc giữ chỗ (tính 10% giá niêm yết hoặc mức cố định) kèm cổng thanh toán NAPAS/Visa.
5. **Admin Sales & SOC Audit:** Bảng điều khiển dành cho chuyên viên bán hàng để theo dõi leads, đơn cọc và nhật ký an ninh.

### 2.3. Đặc điểm đối tượng người dùng (User Classes)

* **Guest (Khách vãng lai):** Xem danh mục xe, tra cứu thông số kỹ thuật, xem video/ảnh gallery.
* **VIP Client (Khách hàng thân thiết):** Người dùng có tài khoản, được hưởng giá ưu đãi, tạo đơn đặt cọc, theo dõi trạng thái bàn giao xe.
* **Partner (Đối tác B2B / Đại lý liên kết):** Xem biểu phí chiết khấu số lượng, ký gửi xe và theo dõi hợp đồng đại lý.
* **Admin / Sales Representative:** Tiếp nhận đơn lái thử, xử lý hồ sơ đặt cọc, cập nhật trạng thái kho xe và theo dõi Audit Logs.

### 2.4. Môi trường vận hành (Operating Environment)

* **Trình duyệt: Google Chrome (bản 100+), Mozilla Firefox (bản 100+), Apple Safari, Microsoft Edge.**
* **Server: JRE/JDK 17+, MySQL 8.0+.**
* **Mạng: Kết nối Internet/Intranet hỗ trợ HTTP/HTTPS.**

### 2.5. Ràng buộc thiết kế và triển khai

* **Bắt buộc hỗ trợ cơ chế nạp ảnh Fallback nếu CDN/URL ảnh bị ngắt kết nối để ngăn ngừa lỗi vô tận của Spinner.**
* **Tuân thủ kiến trúc phân trang chuẩn: Trang Catalog (**`<span class="selected">index.html</span>`), Trang chi tiết (`<span class="selected">detail.html</span>`), Trang thanh toán (`<span class="selected">checkout.html</span>`) và Trang quản trị (`<span class="selected">admin.html</span>`).

## 3. YÊU CẦU GIAO DIỆN HỆ THỐNG

### 3.1. Giao diện người dùng (User Interfaces)

* **Phong cách tổng thể:** Minimalist Luxury (Đen/Trắng độ tương phản cao, Typography sang trọng không chân).
* **Màn hình Preloader:** Hiển thị thanh tiến trình kim loại mờ hoặc logo LuxPrime với thời gian tối đa 1.2s trước khi hiển thị nội dung chính.
* **Giao diện Scrollytelling:** Tự động bắt dính khung hình (Scroll Snap) giữa các tầng nội dung (Hero -> Bento Specs -> Gallery).

### 3.2. Giao diện phần mềm (Software Interfaces)

* **Kết nối cơ sở dữ liệu qua Hibernate MySQL Dialect.**
* **API giao tiếp tuân thủ chuẩn JSON payload với các mã phản hồi HTTP chuẩn (**`<span class="selected">200 OK</span>`, `<span class="selected">201 Created</span>`, `<span class="selected">400 Bad Request</span>`, `<span class="selected">401 Unauthorized</span>`, `<span class="selected">403 Forbidden</span>`, `<span class="selected">500 Server Error</span>`).

## 4. YÊU CẦU CHỨC NĂNG (FUNCTIONAL REQUIREMENTS)

### 4.1. Phân hệ Xác thực & Phân quyền (Authentication & RBAC)

* **FR-AUTH-01:** Hệ thống cho phép người dùng đăng ký tài khoản với các trường: Họ và tên, Email, Số điện thoại, Mật khẩu, Phân loại tài khoản (Cá nhân / Doanh nghiệp).
* **FR-AUTH-02:** Hệ thống xác thực đăng nhập qua Email/Mật khẩu và trả về thông tin định danh cùng Token phiên.
* **FR-AUTH-03:** Phân quyền người dùng theo 4 cấp độ: `<span class="selected">GUEST</span>`, `<span class="selected">VIP_CLIENT</span>`, `<span class="selected">PARTNER</span>`, `<span class="selected">ADMIN_SALES</span>`.
* **FR-AUTH-04:** Chặn các truy cập trái phép vào trang `<span class="selected">admin.html</span>` nếu phiên làm việc chưa xác thực quyền `<span class="selected">ADMIN_SALES</span>`.

### 4.2. Phân hệ Trưng bày Showcase (Showroom Showcase)

* **FR-CAT-01:** Hiển thị bộ sưu tập xe độc quyền của hai thương hiệu:
  * **BMW:** C 63 S AMG Coupe, Maybach S 450 4MATIC, BMW M4 Competition.
  * **Porsche:** 911 GT3 RS, Taycan Turbo S, Cayenne Turbo GT.
* **FR-CAT-02:** Cung cấp bộ lọc nhanh thương hiệu (`<span class="selected">[BMW]</span>`, `<span class="selected">[Porsche]</span>`) để chuyển đổi danh sách tức thì không tải lại trang.
* **FR-CAT-03:** Hiển thị thông số tổng quát trên từng mẫu xe: Tên dòng xe, phiên bản, giá bán niêm yết, công suất cực đại (\$\$hp\$\$**), và khả năng bứt tốc (**\$\$0 - 100\\text{ km/h}\$\$**).**
* **FR-CAT-04:** Chuyển hướng người dùng sang trang `<span class="selected">detail.html?id={car_id}</span>` khi người dùng click vào thẻ xe.

### 4.3. Phân hệ Chi tiết xe & Đặt cấu hình (Configurator & Vehicle Detail)

* **FR-DET-01:** Tiếp nhận tham số `<span class="selected">id</span>` từ URL để tải toàn bộ thông tin chi tiết của xe từ API `<span class="selected">/api/cars/{id}</span>`.
* **FR-DET-02:** Vòng xoay trực quan (Visualizer): Hiển thị ảnh xe tách nền trên nền radar. Nếu tải ảnh quá thời gian chờ (\$\$t > 1.5s\$\$**) hoặc lỗi 404, hệ thống tự động gán ảnh Fallback chất lượng cao và ẩn trạng thái loading.**
* **FR-DET-03:** Bộ chọn bảng màu ngoại thất (Color Picker): Cho phép người dùng bấm vào các chấm màu để chuyển đổi góc nhìn/màu sơn của xe tương ứng.
* **FR-DET-04:** Hiển thị cấu trúc Bento Grid chứa các thông số kỹ thuật chuyên sâu:
  * **Số chỗ ngồi thể thao.**
  * **Động cơ & Dung tích xi-lanh.**
  * **Công suất cực đại (**\$\$HP\$\$**) và dải vòng tua (**\$\$\\text{vòng/phút}\$\$**).**
  * **Loại hộp số (Ví dụ: AMG SPEEDSHIFT MCT 9-speed hoặc Direct-Shift 10-speed).**
  * **Tốc độ tối đa giới hạn điện tử (**\$\$km/h\$\$**).**
  * **Giá trị khấu trừ ước tính hàng tháng cho doanh nghiệp.**
* **FR-DET-05:** Bộ sưu tập góc chụp thực tế (Gallery): Hiển thị ảnh khoang nội thất/vô lăng, mâm lốp thể thao và đuôi xe.
* **FR-DET-06:** Khi người dùng bấm nút "ĐẶT CỌC XE NGAY", hệ thống lập tức chuyển tiếp đến trang thanh toán:
  \$\$\$\$\\text{Target URL} = \\text{checkout.html?carId=\\{id\\}\\&action=deposit}\$\$\$\$

### 4.4. Phân hệ Đặt cọc & Thanh toán (Checkout & Payment Gateway)

* **FR-CHK-01:** Tiếp nhận tham số xe từ trang chi tiết và tự động điền thông tin tóm tắt đơn hàng.
* **FR-CHK-02:** Hỗ trợ 2 phương thức giao dịch tài chính:
  1. *Đặt cọc giữ chỗ ưu tiên:* Tự động tính toán số tiền cọc:
     \$\$\$\$\\text{Tiền cọc} = \\text{Giá niêm yết} \\times 10\\%\$\$\$\$** ***(Hoặc áp dụng định mức cọc theo phân hạng: *\$\$200.000.000\\text{ VNĐ}\$\$* / xe)***.**
  2. *Thanh toán toàn bộ (100%):* Dành cho đối tượng khách hàng giao dịch thẳng.
* **FR-CHK-03:** Tích hợp phương thức thanh toán:
  * **Thẻ quốc tế: Visa, Mastercard (Kiểm tra định dạng số thẻ theo thuật toán Luhn, ngày hết hạn, mã bảo mật CVC/CVV).**
  * **Chuyển khoản tức thì NAPAS 24/7: Sinh mã VietQR động chứa số tài khoản thụ hưởng, số tiền cần thanh toán và nội dung chuyển khoản được mã hóa.**
* **FR-CHK-04:** Xác nhận giao dịch thành công và xuất biên lai điện tử cùng mã số phiếu cọc (Booking Reference ID).

### 4.5. Phân hệ Quản trị & Vận hành (Admin & SOC Dashboard)

* **FR-ADM-01 (Tổng quan):** Cung cấp các chỉ số KPI: Tổng số dư đặt cọc trong ngày, Lịch hẹn lái thử VIP mới, Tỷ lệ chuyển đổi khách hàng tiềm năng (Leads).
* **FR-ADM-02 (Quản lý Leads):** Danh sách khách hàng yêu cầu báo giá/tư vấn kèm trạng thái: MỚI, ĐÃ LIÊN HỆ, ĐANG ĐÀM PHÁN, ĐÃ CHỐT HỢP ĐỒNG.
* **FR-ADM-03 (Quản lý Lịch lái thử):** Phê duyệt hoặc điều phối nhân viên lái xe phục vụ tận nhà cho khách VIP.
* **FR-ADM-04 (Quản lý Kho xe SOC):** Kiểm kê xe theo số VIN, chi nhánh trưng bày (Hà Nội, Đà Nẵng, TP.HCM), trạng thái (Sẵn sàng, Đã cọc, Đang vận chuyển).
* **FR-ADM-05 (Audit Logs):** Truy vết các hành vi nhạy cảm: Thời gian, Tài khoản thực hiện, Địa chỉ IP, Hành động (Sửa giá, Xuất file danh sách khách hàng, Đăng nhập sai nhiều lần).

## 5. YÊU CẦU PHI CHỨC NĂNG (NON-FUNCTIONAL REQUIREMENTS)

### 5.1. Hiệu năng (Performance)

* **Thời gian phản hồi của các RESTful API truy vấn xe không được vượt quá **\$\$200\\text{ ms}\$\$** ở điều kiện tải thông thường.**
* **Trang web phải đạt điểm tối ưu hiển thị (LCP - Largest Contentful Paint) dưới **\$\$1.8\\text{ s}\$\$** trên môi trường mạng tiêu chuẩn.**

### 

### 5.2. Độ tin cậy & Sẵn sàng (Reliability & Availability)

* **Tính sẵn sàng của hệ thống đạt **\$99.9\\%\$**.**
* **Cơ chế tự phục hồi lỗi kết nối ảnh (Image Fallback Handler) đảm bảo không có bất kỳ trạng thái treo giao diện nào do lỗi tài nguyên ngoại vi.**

### 5.3. Bảo mật (Security)

* **Mật khẩu người dùng được băm an toàn bằng thuật toán BCrypt trước khi lưu vào cơ sở dữ liệu.**
* **Dữ liệu truyền thông giữa Client và Server được bảo vệ chống tấn công CSRF, XSS và SQL Injection thông qua Spring Security và JPA Parameterized Queries.**
* **Hệ thống cấu hình chính sách CORS chặt chẽ, chỉ cho phép cổng giao diện tin cậy (**`<span class="selected">http://localhost:5050</span>`) thực hiện các thao tác ghi dữ liệu.

### 5.4. Khả năng bảo trì (Maintainability)

* **Mã nguồn Frontend tổ chức theo từng trang chuyên biệt, tách rời các file CSS và JavaScript logic nghiệp vụ.**
* **Kiến trúc Backend tuân thủ mô hình phân lớp chuẩn: **`<span class="selected">Controller -> Service -> Repository -> Entity/DTO</span>`.

## 6. MÔ HÌNH DỮ LIỆU & KIẾN TRÚC HỆ THỐNG

### 6.1. Sơ đồ cơ sở dữ liệu quan hệ (ERD Schema)

```
-- 1. Bảng Người dùng & Phân quyền
CREATE TABLE users (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(150) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    phone VARCHAR(20) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('GUEST', 'VIP_CLIENT', 'PARTNER', 'ADMIN_SALES') DEFAULT 'VIP_CLIENT',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Bảng Danh mục Xe sang (BMW & Porsche)
CREATE TABLE cars (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    brand ENUM('BMW', 'Porsche') NOT NULL,
    model_name VARCHAR(150) NOT NULL,
    model_year INT NOT NULL,
    price_vnd DECIMAL(15, 2) NOT NULL,
    engine_specs VARCHAR(255) NOT NULL,
    horsepower INT NOT NULL,
    acceleration_seconds DECIMAL(3, 1) NOT NULL,
    top_speed_kmh INT NOT NULL,
    transmission VARCHAR(100) NOT NULL,
    seats_capacity INT NOT NULL,
    primary_image_url VARCHAR(500) NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Bảng Màu xe & Ảnh cấu hình
CREATE TABLE car_colors (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    car_id BIGINT NOT NULL,
    color_name VARCHAR(100) NOT NULL,
    color_hex VARCHAR(10) NOT NULL,
    image_url VARCHAR(500) NOT NULL,
    FOREIGN KEY (car_id) REFERENCES cars(id) ON DELETE CASCADE
);

-- 4. Bảng Đơn đặt cọc & Thanh toán
CREATE TABLE bookings (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    booking_code VARCHAR(50) UNIQUE NOT NULL,
    user_id BIGINT,
    car_id BIGINT NOT NULL,
    selected_color VARCHAR(50),
    payment_type ENUM('DEPOSIT', 'FULL_PAYMENT') NOT NULL,
    amount_paid DECIMAL(15, 2) NOT NULL,
    payment_method ENUM('VISA_MASTER', 'NAPAS_QR', 'WALLET') NOT NULL,
    payment_status ENUM('PENDING', 'SUCCESS', 'FAILED') DEFAULT 'PENDING',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (car_id) REFERENCES cars(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 5. Bảng Nhật ký An ninh & Vận hành (SOC Logs)
CREATE TABLE soc_audit_logs (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    actor_email VARCHAR(150),
    action VARCHAR(255) NOT NULL,
    ip_address VARCHAR(50),
    status ENUM('SUCCESS', 'WARNING', 'CRITICAL') DEFAULT 'SUCCESS',
    log_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

```

### 6.2. Luồng thanh toán & Chuyển hướng màn hình (Sequence Flow)

```
[Khách hàng]             [detail.html]             [checkout.html]             [Backend API]
     |                         |                          |                          |
     |-- Chọn màu xe & xem --->|                          |                          |
     |   bento specs           |                          |                          |
     |                         |                          |                          |
     |-- Bấm "ĐẶT CỌC NGAY" -->|                          |                          |
     |                         |-- Redirect sang -------->|                          |
     |                         |   checkout.html?carId=X  |                          |
     |                         |                          |-- Gọi GET /api/cars/X -->|
     |                         |                          |<-- Trả thông tin xe -----|
     |                         |                          |                          |
     |-- Chọn thẻ/NAPAS và ----|------------------------->|                          |
     |   bấm xác nhận          |                          |-- POST /api/payment ---->|
     |                         |                          |<-- Xác nhận thành công --|
     |                         |                          |                          |
     |<-- Nhận mã phiếu cọc ---|--------------------------| (In Biên lai điện tử)   |

```

*Tài liệu được hoàn thiện và sẵn sàng chuyển giao cho đội ngũ phát triển (Frontend, Backend, QA).*
