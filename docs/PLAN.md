# KẾ HOẠCH TRIỂN KHAI TOÀN DIỆN DỰ ÁN (PROJECT IMPLEMENTATION PLAN)
## HỆ THỐNG PHÂN PHỐI & QUẢN TRỊ SIÊU XE LUXPRIME (MERCEDES-BENZ & PORSCHE)
*Dành cho Đồ án Tốt nghiệp / Enterprise Web Application Architecture*

---

## 1. ĐÁNH GIÁ ĐỘ ĐẦY ĐỦ (READINESS ASSESSMENT)
> **Đủ làm web chưa?** $\rightarrow$ **100% ĐÃ HOÀN TOÀN ĐỦ ĐIỀU KIỆN ĐỂ BẮT TAY VÀO XÂY DỰNG!**
- **Nghiệp vụ (Business Logic):** 5 phân hệ đã phân rã đầy đủ mọi User Story của 4 nhóm tác nhân.
- **Tài liệu đặc tả (SRS):** Đã có 8 Use Case đặc tả chi tiết tại `SRS_USE_CASE_SPECIFICATIONS.md`.
- **Chiến lược sản phẩm:** Danh mục chuẩn hóa chỉ tập trung vào 2 thương hiệu đỉnh cao: **Mercedes-Benz** (AMG C 63 S, Maybach S 450, AMG G 63) và **Porsche** (LC 500, LX 600 VIP, ES 300h).

---

## 2. KIẾN TRÚC HỆ THỐNG TỔNG THỂ (SYSTEM ARCHITECTURE)

```
[ Client / Browser ] 
  ├── Khách Vãng Lai & VIP: Landing Page, 3D Configurator, Checkout, Tra cứu đơn
  └── Quản Trị & Sales: CRM Dashboard, Kho xe VIN, Biểu đồ Doanh thu, SOC Logs
        │
        ▼ (HTTPS / JSON REST API)
[ API Gateway & Security Layer ]
  ├── Spring Security 6.x + JWT Authentication
  ├── Xác thực 2FA Token (Google Authenticator / OTP)
  ├── Rate Limiting Filter (Chống Brute-force & DDoS)
  └── XSS / SQL Injection Sanitizer (Chuẩn OWASP Top 10)
        │
        ▼
[ Application Services Layer (Spring Boot 3) ]
  ├── AuthService (Đăng ký, Đăng nhập, Quản lý Roles)
  ├── CarCatalogService (Mẫu xe, Màu sơn, Bento Specs, Media)
  ├── BookingService (Lái thử VIP, Phân bổ xe tại chi nhánh)
  ├── PaymentDepositService (Tạo đơn cọc, Tích hợp Napas QR / Visa, Xuất biên lai)
  ├── SalesCrmService (Tiếp nhận Leads, Quản lý trạng thái giao xe)
  └── SocAuditService (Ghi nhận log bất đồng bộ @Async, Phát hiện bất thường IP)
        │
        ▼ (Spring Data JPA / Hibernate)
[ Database Layer: MySQL 8.0 Enterprise ]
  ├── Phân hệ Users & RBAC: `users`, `roles`, `user_roles`
  ├── Phân hệ Sản phẩm & Kho: `brands`, `cars`, `car_colors`, `car_hotspots`, `car_gallery`, `car_inventory`
  ├── Phân hệ Đặt cọc & Lái thử: `orders_deposits`, `test_drive_bookings`, `leads_consultation`
  └── Phân hệ An ninh & Audit: `audit_logs`, `ip_blacklists`
```

---

## 3. LỘ TRÌNH 5 GIAI ĐOẠN TRIỂN KHAI (ROADMAP)

### Giai đoạn 1: Thiết kế & Khởi tạo Cơ sở dữ liệu (Database Schema & Seed Data)
* **Thời gian dự kiến:** Bước 1 (Nền móng)
* **Nhiệm vụ chính:**
  1. Viết script `schema.sql`: Định nghĩa toàn bộ các bảng chuẩn hóa (3NF), khóa ngoại (`Foreign Keys`), ràng buộc toàn vẹn (`Constraints`) và chỉ mục (`Indexes`) tối ưu hóa tốc độ truy vấn.
  2. Viết script `data.sql`: Nạp dữ liệu mẫu thực tế chuẩn xác 100% cho 6 dòng xe thuộc 2 thương hiệu (Mercedes-Benz & Porsche), bao gồm thông số Bento Grid, hình ảnh, mã màu hex và tài khoản quản trị Admin.
  3. Kiểm tra tính toàn vẹn dữ liệu: Chạy test trên MySQL.

### Giai đoạn 2: Xây dựng Backend REST API (Java Spring Boot 3)
* **Nhiệm vụ chính:**
  1. Cấu hình Maven `pom.xml`: Spring Web, Spring Security, Spring Data JPA, MySQL Connector, Lombok, JJWT.
  2. Xây dựng tầng Entity, Repository, DTO và Service cho từng phân hệ.
  3. Xây dựng các REST Controllers chính:
     - `AuthController`: `/api/auth/login`, `/api/auth/register`, `/api/auth/verify-2fa`, `/api/auth/forgot-password`.
     - `CarController`: `/api/cars/catalog`, `/api/cars/{id}`, `/api/cars/filter`.
     - `BookingController`: `/api/bookings/test-drive`, `/api/bookings/my-bookings`.
     - `PaymentController`: `/api/checkout/create-deposit`, `/api/checkout/napas-qr`, `/api/checkout/verify`.
     - `AdminCrmController`: `/api/admin/leads`, `/api/admin/inventory`, `/api/admin/orders`.
     - `SocAuditController`: `/api/admin/soc/logs`, `/api/admin/soc/block-ip`.

### Giai đoạn 3: Phát triển Giao diện Khách hàng (Frontend Client Luxury)
* **Nhiệm vụ chính:**
  1. **Trang chủ (`index.html`):** Hero banner sang trọng, Bộ lọc 2 thương hiệu chính (Mercedes-Benz & Porsche), Giới thiệu các trụ cột dịch vụ đẳng cấp.
  2. **Trang Kho Siêu Xe (`inventory.html`):** Lưới thẻ xe Luxury Bento, tìm kiếm thời gian thực, lọc theo phân khúc/mức giá.
  3. **Trang Chi Tiết & Configurator (`detail.html`):**
     - Vòng tròn radar 3D geometry + Ảnh xe góc nghiêng sắc nét.
     - 5 Tab dọc thay đổi thông tin: Hiệu năng, Thiết kế, An toàn, Sang trọng, Tiện nghi.
     - Bảng thông số Bento Grid 7 thẻ (Số chỗ, Động cơ, Công suất, Hộp số, 0-100, Tốc độ max, Khấu trừ thuế DN).
     - Bộ đổi màu sơn xe trực quan.
     - Thanh chuyển đổi nhanh mẫu xe trưng bày (Quick Switcher).
  4. **Trang Thanh toán & Đặt cọc (`checkout.html`):** Form thông tin cọc, thanh toán Napas QR động, thẻ Visa, biên lai điện tử.

### Giai đoạn 4: Phát triển Giao diện Quản trị & SOC Dashboard (`admin.html`)
* **Nhiệm vụ chính:**
  1. Phân hệ CRM Sales: Xem và xử lý danh sách Leads, phê duyệt lịch lái thử, phân bổ xe trưng bày.
  2. Phân hệ Quản trị Kho xe VIN: Xem trạng thái từng số khung (`IN_STOCK`, `RESERVED`, `DELIVERED`).
  3. Phân hệ SOC Security: Bảng nhật ký kiểm toán (Audit Logs) thời gian thực, xem IP truy cập, cảnh báo vi phạm, nút chặn Blacklist IP.

### Giai đoạn 5: Tích hợp, Tối ưu & Đóng gói Kiểm thử
* **Nhiệm vụ chính:**
  1. Kiểm thử luồng end-to-end: Khách xem xe $\rightarrow$ Đổi màu $\rightarrow$ Đặt cọc chuyển khoản $\rightarrow$ Hệ thống khóa VIN $\rightarrow$ Admin nhận thông báo và ghi Audit Log.
  2. Kiểm tra chuẩn Responsive trên Mobile, Tablet và Desktop 4K.
  3. Đóng gói tài liệu báo cáo nghiệm thu.

---

## 4. MÃ NGUỒN PLANTUML CHO SƠ ĐỒ USE CASE (PLANTUML SOURCE CODE)

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle
skinparam shadowing false
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 12

actor "Khách vãng lai\n(Guest)" as Guest #LightBlue
actor "Khách hàng VIP\n(VIP Client)" as VIP #Gold
actor "Đối tác B2B\n(Showroom Partner)" as B2B #LightGray
actor "Chuyên viên Tư vấn\n(Sales Rep)" as Sales #LightGreen
actor "Quản trị viên & SOC\n(Super Admin)" as Admin #Tomato

actor "Cổng Thanh toán\n(Payment Gateway)" as PayGW <<External>> #White
actor "Hệ thống SMS/Email\n(Notification Service)" as NotifyService <<External>> #White

VIP -up-|> Guest
B2B -up-|> Guest

rectangle "HỆ THỐNG PHÂN PHỐI XE HẠNG SANG LUXPRIME" {

  ' ========================================================
  ' PHÂN HỆ 1: TÀI KHOẢN & XÁC THỰC
  ' ========================================================
  package "Phân hệ Tài khoản & Xác thực" #F8FAFC {
    usecase "Đăng ký tài khoản\n(Register Account)" as UC_Register
    usecase "Đăng nhập hệ thống\n(Authenticate User)" as UC_Login
    usecase "Xác thực danh tính 2 lớp\n(Verify 2FA Token)" as UC_2FA
    usecase "Quản lý hồ sơ cá nhân\n(Manage Profile)" as UC_Profile
    usecase "Quên mật khẩu\n(Forgot Password)" as UC_Forgot
  }

  ' ========================================================
  ' PHÂN HỆ 2: ĐẶT LỊCH & THANH TOÁN CỌC
  ' ========================================================
  package "Phân hệ Đặt lịch & Thanh toán Cọc" #F0FDF4 {
    usecase "Đặt cọc giữ chỗ trực tuyến\n(Deposit Vehicle Online)" as UC_Deposit
    usecase "Áp dụng mã chiết khấu B2B\n(Apply B2B Voucher)" as UC_B2BVoucher
    usecase "Thanh toán toàn bộ xe 100%\n(Pay Full Price)" as UC_PayFull
    usecase "Thanh toán Napas VietQR\n(Pay via Napas QR)" as UC_PayQR
    usecase "Thanh toán thẻ quốc tế\n(Pay via Visa/Mastercard)" as UC_PayCard
    usecase "Xử lý giao dịch thanh toán\n(Process Payment Transaction)" as UC_ProcessPay
    usecase "Xuất biên lai cọc điện tử\n(Issue Electronic Receipt)" as UC_Receipt
    usecase "Đăng ký lái thử VIP\n(Book VIP Test Drive)" as UC_BookTestDrive
    usecase "Chọn địa điểm lái thử\n(Select Drive Location)" as UC_Location
    usecase "Tra cứu đơn đặt cọc của tôi\n(Track My Deposits)" as UC_TrackDeposit
  }

  ' ========================================================
  ' PHÂN HỆ 3: TRƯNG BÀY & CẤU HÌNH SỐ HÓA
  ' ========================================================
  package "Phân hệ Trưng bày & Cấu hình số hóa" #EFF6FF {
    usecase "Lọc dòng xe\n(Filter Cars by Brand)" as UC_Filter
    usecase "Xem thông số Bento Grid\n(View Bento Specs)" as UC_Specs
    usecase "Đổi màu sơn ngoại thất\n(Customize Car Color)" as UC_Color
    usecase "Xem thư viện cận cảnh\n(View Detail Gallery)" as UC_Gallery
    usecase "Trải nghiệm hình ảnh 3D\n(Explore Scrollytelling)" as UC_3D
    usecase "Tính khấu trừ thuế DN\n(Calculate Tax Deduction)" as UC_Tax
    usecase "Gửi yêu cầu tư vấn / Báo giá\n(Submit Consultation Lead)" as UC_SendLead
  }

  ' ========================================================
  ' PHÂN HỆ 4: VẬN HÀNH & QUẢN TRỊ SALES (CRM)
  ' ========================================================
  package "Phân hệ Vận hành & Quản trị Sales (CRM)" #FEFCE8 {
    usecase "Quản lý danh sách khách\n(Manage Sales Leads)" as UC_ManageLeads
    usecase "Phê duyệt lịch lái thử\n(Approve Test Drive)" as UC_ApproveDrive
    usecase "Phân bổ xe trưng bày\n(Allocate Test Car)" as UC_AllocateCar
    usecase "Cập nhật tiến độ giao xe\n(Update Delivery Status)" as UC_Delivery
  }

  ' ========================================================
  ' PHÂN HỆ 5: QUẢN TRỊ KHO & GIÁM SÁT SOC
  ' ========================================================
  package "Phân hệ Quản trị Kho & Giám sát SOC" #FFF1F2 {
    usecase "Quản lý kho xe theo số VIN\n(Manage Inventory VIN)" as UC_ManageVIN
    usecase "Quản lý danh mục mẫu xe\n(Manage Car Catalog)" as UC_ManageCatalog
    usecase "Điều chỉnh biểu giá niêm yết\n(Update Listed Price)" as UC_UpdatePrice
    usecase "Theo dõi báo cáo doanh thu\n(Monitor Revenue Reports)" as UC_Revenue
    usecase "Quản lý người dùng & phân quyền\n(Manage Users & Roles)" as UC_ManageUsers
    usecase "Giám sát nhật ký an ninh\n(Monitor Audit Logs)" as UC_AuditLogs
    usecase "Truy vết địa chỉ IP cảnh báo\n(Trace Security Breach)" as UC_TraceIP
  }
}

' LIÊN KẾT: KHÁCH VÃNG LAI
Guest --> UC_Register
Guest --> UC_Login
Guest --> UC_Filter
Guest --> UC_Specs
Guest --> UC_Color
Guest --> UC_Gallery
Guest --> UC_3D
Guest --> UC_Tax
Guest --> UC_SendLead

' LIÊN KẾT: KHÁCH HÀNG VIP
VIP --> UC_Profile
VIP --> UC_BookTestDrive
VIP --> UC_Deposit
VIP --> UC_PayFull
VIP --> UC_PayQR
VIP --> UC_PayCard
VIP --> UC_TrackDeposit

' LIÊN KẾT: ĐỐI TÁC B2B
B2B --> UC_B2BVoucher

' LIÊN KẾT: SALES
Sales --> UC_ManageLeads
Sales --> UC_ApproveDrive
Sales --> UC_Delivery

' LIÊN KẾT: SUPER ADMIN / SOC
Admin --> UC_ManageUsers
Admin --> UC_ManageCatalog
Admin --> UC_ManageVIN
Admin --> UC_UpdatePrice
Admin --> UC_Revenue
Admin --> UC_AuditLogs

' INCLUDE & EXTEND RELATIONS
UC_Login .> UC_2FA : <<include>>
UC_Forgot .> NotifyService : <<include>>
UC_BookTestDrive .> UC_Location : <<include>>
UC_ApproveDrive .> UC_AllocateCar : <<include>>

UC_PayFull .> UC_ProcessPay : <<include>>
UC_PayQR .> UC_ProcessPay : <<include>>
UC_PayCard .> UC_ProcessPay : <<include>>
UC_ProcessPay .> UC_Receipt : <<include>>
UC_Deposit .> UC_B2BVoucher : <<extend>>
UC_AuditLogs .> UC_TraceIP : <<extend>>

' EXTERNAL ACTORS
UC_ProcessPay --> PayGW
UC_Receipt --> NotifyService
UC_2FA --> NotifyService

@enduml
```

