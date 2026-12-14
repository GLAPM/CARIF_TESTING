# BÁO CÁO PHÂN TÍCH & THIẾT KẾ HỆ THỐNG THÔNG TIN
## HỆ THỐNG TRẢI NGHIỆM & PHÂN PHỐI SIÊU XE TRỰC TUYẾN - CAR:IF
**Chuyên trang thương hiệu: Porsche & BMW**

---

> [!IMPORTANT]
> **TÀI LIỆU DÀNH CHO BUỔI BÁO CÁO THUYẾT TRÌNH TRƯỚC GIẢNG VIÊN (THỨ 7 - 14/11)**
> Bao gồm đầy đủ 4 hạng mục bắt buộc với **FULL CODE MÃ NGUỒN PLANTUML VÀ MERMAID**:
> 1. **USE CASE DIAGRAM & SPECIFICATIONS (Biểu đồ Use Case & Bảng đặc tả nghiệp vụ)**
> 2. **ENTITY-RELATIONSHIP DIAGRAM - ERD (Biểu đồ quan hệ thực thể 3NF & Từ điển CSDL)**
> 3. **ACTIVITY DIAGRAMS (Biểu đồ hoạt động đa làn bơi Swimlanes & Xử lý rẽ nhánh)**
> 4. **UI ARCHITECTURE & DESIGN (Kiến trúc giao diện, Luồng màn hình & Kịch bản thuyết trình)**
>
> 🌐 **Dashboard xem trực tiếp & Copy mã nguồn 1-Click:** [diagrams.html](file:///c:/Users/truon/Downloads/New%20folder%20(6)/diagrams.html) hoặc [frontend/diagrams.html](file:///c:/Users/truon/Downloads/New%20folder%20(6)/frontend/diagrams.html)
>
> 📽️ **Slide Thuyết Trình Web 14 Slide:** [slides.html](file:///c:/Users/truon/Downloads/New%20folder%20(6)/slides.html) hoặc [frontend/slides.html](file:///c:/Users/truon/Downloads/New%20folder%20(6)/frontend/slides.html)
>
> 📊 **Tải File PowerPoint Bản Gốc (.pptx):** [SLIDE_PHAN_TICH_THIET_KE_CARIF.pptx](file:///c:/Users/truon/Downloads/New%20folder%20(6)/SLIDE_PHAN_TICH_THIET_KE_CARIF.pptx)

---

## 1. TỔNG QUAN HỆ THỐNG & ĐẶC TẢ TÁC NHÂN (ACTORS)

### 1.1. Giới thiệu dự án
**CAR:IF** là nền tảng số hóa thương mại điện tử chuyên biệt dành riêng cho hai thương hiệu xe sang hàng đầu thế giới: **Porsche** và **BMW** (bao gồm cả dòng hiệu năng cao BMW M và dòng siêu sang BMW Luxury Flagship). Hệ thống giải quyết bài toán trải nghiệm xe thượng lưu thông qua công nghệ Video Cinematic 4K toàn màn hình, tùy biến màu sắc ngoại thất trực quan, xem thông số Bento Grid và quy trình đặt cọc xe trực tuyến khóa kho số khung (VIN) minh bạch.

### 1.2. Phân loại 4 Tác nhân chính (Actors) & 2 Tác nhân ngoài
1. **Khách vãng lai (Guest User)**:
   - Khách hàng chưa đăng nhập.
   - Quyền hạn: Duyệt danh mục xe, lọc tìm kiếm theo thương hiệu/phân khúc/giá, trải nghiệm video đường đua 4K, đổi màu sơn ngoại thất thời gian thực, xem điểm chạm khí động học Hotspots Radar, gửi form yêu cầu tư vấn & báo giá lăn bánh.
2. **Khách hàng VIP (VIP Client / Registered User)**:
   - Khách hàng đã đăng ký tài khoản và hoàn tất xác thực 2 lớp (2FA).
   - Kế thừa toàn bộ quyền của Khách vãng lai, bổ sung: Đăng ký lịch lái thử VIP (tại Showroom Flagship, Giao xe tận nhà hoặc Trải nghiệm đường đua riêng Track Day), Đặt cọc giữ xe trực tuyến (Online Reservation) khóa số khung VIN độc bản, áp dụng Voucher ưu đãi và tra cứu biên lai cọc điện tử PDF.
3. **Chuyên viên Tư vấn & Bán hàng (Sales Representative)**:
   - Tiếp nhận và xử lý danh sách Leads tư vấn từ CRM.
   - Phê duyệt lịch lái thử VIP, phân bổ xe lái thử và chuyên viên kỹ thuật đi cùng.
   - Cập nhật tiến độ chuẩn bị xe và bàn giao xe cho khách hàng.
4. **Quản trị viên hệ thống & An ninh (Super Admin / SOC)**:
   - Quản trị danh mục xe, thông số kỹ thuật Bento Specs, hình ảnh và video.
   - Quản lý kho xe vật lý theo số khung VIN tại 3 chi nhánh (Hà Nội, TP.HCM, Đà Nẵng).
   - Giám sát nhật ký an ninh hệ thống (SOC Audit Logs), theo dõi báo cáo doanh thu và thực hiện truy vết địa chỉ IP khả nghi để bảo vệ nền tảng.
5. **Cổng thanh toán trực tuyến (Payment Gateway - External Actor)**:
   - Đối tác xử lý giao dịch Napas VietQR 24/7 và thẻ quốc tế Visa/Mastercard.
6. **Hệ thống Thông báo (Notification Service - External Actor)**:
   - Dịch vụ SMS OTP và Email tự động gửi biên lai đặt cọc điện tử.

---

## 2. BIỂU ĐỒ USE CASE (USE CASE DIAGRAM & SPECIFICATIONS)

### 2.1. Mã nguồn PlantUML cho Sơ đồ Use Case (Copy vào PlantText / Draw.io / StarUML)

```plantuml
@startuml
title BIỂU ĐỒ USE CASE TỔNG THỂ - HỆ THỐNG PHÂN PHỐI SIÊU XE CAR:IF
left to right direction
skinparam packageStyle rectangle
skinparam shadowing true
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 12
skinparam roundcorner 10

skinparam actor {
    BackgroundColor #0B0C10
    BorderColor #00E5FF
    FontColor #FFFFFF
    FontSize 13
}
skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #1F2937
    ArrowColor #2563EB
}

actor "Khách vãng lai
(Guest)" as Guest
actor "Khách hàng VIP
(VIP Client)" as VIP
actor "Chuyên viên Tư vấn
(Sales Rep)" as Sales
actor "Quản trị viên & SOC
(Super Admin)" as Admin

actor "Cổng Thanh toán
(Napas / Visa / Momo)" as PayGW <<External>>
actor "Hệ thống SMS/Email
(Notification Service)" as NotifyService <<External>>

' Quan hệ kế thừa Tác nhân
VIP -up-|> Guest

rectangle "HỆ THỐNG TRẢI NGHIỆM & PHÂN PHỐI XE SANG CAR:IF" {

  package "1. Phân hệ Trưng bày & Cấu hình số hóa" #F8FAFC {
    usecase "UC01: Tra cứu & Lọc đội xe sang
(Browse & Filter Fleet)" as UC_Filter
    usecase "UC02: Trải nghiệm Scrollytelling & 3D
(Explore 3D Hotspots & Specs)" as UC_Explore
    usecase "UC03: Đổi màu sơn ngoại thất thời gian thực
(Customize Car Paint Colors)" as UC_Color
    usecase "UC04: Gửi form yêu cầu tư vấn & báo giá
(Submit Consultation Lead)" as UC_Lead
  }

  package "2. Phân hệ Tài khoản & Xác thực VIP" #F0FDF4 {
    usecase "UC05: Đăng ký tài khoản thành viên
(Register VIP Account)" as UC_Register
    usecase "UC06: Đăng nhập hệ thống
(Authenticate User)" as UC_Login
    usecase "UC07: Xác thực 2 lớp qua OTP/Email
(Verify 2FA Token)" as UC_2FA
    usecase "UC08: Quản lý hồ sơ cá nhân VIP
(Manage VIP Profile)" as UC_Profile
  }

  package "3. Phân hệ Đặt lịch Lái thử & Đặt cọc xe" #EFF6FF {
    usecase "UC09: Đăng ký lái thử VIP tận nơi
(Book VIP Test Drive)" as UC_TestDrive
    usecase "UC10: Chọn địa điểm & lịch trình lái
(Select Drive Location & Time)" as UC_DriveLocation
    usecase "UC11: Đặt cọc xe giữ số khung VIN
(Online Car Reservation)" as UC_Deposit
    usecase "UC12: Áp dụng mã đặc quyền / Voucher
(Apply VIP Voucher)" as UC_Voucher
    usecase "UC13: Xử lý giao dịch thanh toán trực tuyến
(Process Online Payment)" as UC_Payment
    usecase "UC14: Xuất biên lai điện tử & Mã hợp đồng
(Issue Electronic Receipt)" as UC_Receipt
    usecase "UC15: Tra cứu tiến độ đơn cọc
(Track Reservation Status)" as UC_Track
  }

  package "4. Phân hệ Điều phối Bán hàng & CRM" #FEFCE8 {
    usecase "UC16: Tiếp nhận & Phân bổ Lead tư vấn
(Manage & Assign Leads)" as UC_ManageLeads
    usecase "UC17: Phê duyệt lịch lái thử VIP
(Approve Test Drive Schedule)" as UC_ApproveDrive
    usecase "UC18: Phân bổ xe lái thử & nhân viên
(Allocate Test Vehicle & Driver)" as UC_AllocateDrive
    usecase "UC19: Cập nhật tiến độ chuẩn bị xe
(Update Delivery Status)" as UC_Delivery
  }

  package "5. Phân hệ Quản trị Kho VIN & Giám sát SOC" #FFF1F2 {
    usecase "UC20: Quản lý danh mục & Thông số xe
(Manage Car Catalog & Specs)" as UC_ManageCars
    usecase "UC21: Quản lý kho xe vật lý theo số VIN
(Manage Inventory VIN)" as UC_ManageVIN
    usecase "UC22: Báo cáo doanh thu & Đơn hàng
(Monitor Sales & Revenue)" as UC_Revenue
    usecase "UC23: Giám sát nhật ký an ninh hệ thống
(Monitor SOC Audit Logs)" as UC_Audit
    usecase "UC24: Truy vết IP & Chặn xâm nhập
(Trace Suspicious IP & Block)" as UC_TraceIP
  }
}

' Liên kết Khách vãng lai
Guest --> UC_Filter
Guest --> UC_Explore
Guest --> UC_Color
Guest --> UC_Lead
Guest --> UC_Register
Guest --> UC_Login

' Liên kết Khách hàng VIP
VIP --> UC_Profile
VIP --> UC_TestDrive
VIP --> UC_Deposit
VIP --> UC_Track

' Liên kết Nhân viên Sales
Sales --> UC_ManageLeads
Sales --> UC_ApproveDrive
Sales --> UC_Delivery
Sales --> UC_Track

' Liên kết Quản trị viên Admin
Admin --> UC_ManageCars
Admin --> UC_ManageVIN
Admin --> UC_Revenue
Admin --> UC_Audit

' Quan hệ <<include>> (Định tuyến ngang sang phải, nằm gọn 100% trong khung)
UC_Login .right.> UC_2FA : <<include>>
UC_TestDrive .right.> UC_DriveLocation : <<include>>
UC_Deposit .right.> UC_Payment : <<include>>
UC_Payment .right.> UC_Receipt : <<include>>
UC_ApproveDrive .right.> UC_AllocateDrive : <<include>>

' Quan hệ <<extend>> (Định hướng nội bộ trong phân hệ)
UC_Voucher .left.> UC_Deposit : <<extend>>
UC_TraceIP .left.> UC_Audit : <<extend>>

' Liên kết Tác nhân Ngoài
UC_Payment --> PayGW
UC_Receipt --> NotifyService
UC_2FA --> NotifyService

@enduml
```

### 2.2. Mã nguồn Mermaid cho Sơ đồ Use Case (Xem trực tiếp trên Markdown)

```mermaid
flowchart LR
    classDef actor fill:#0B0C10,stroke:#00E5FF,stroke-width:2px,color:#FFFFFF;
    classDef uc fill:#1E293B,stroke:#94A3B8,stroke-width:1.5px,color:#F8FAFC;
    classDef inc fill:#0F172A,stroke:#38BDF8,stroke-dasharray: 5 5,color:#38BDF8;
    classDef ext fill:#0F172A,stroke:#F59E0B,stroke-dasharray: 5 5,color:#F59E0B;

    Guest["Khách Vãng Lai<br>(Guest)"]:::actor
    VIP["Khách Hàng VIP<br>(VIP Client)"]:::actor
    Sales["Chuyên Viên Sales<br>(Sales Rep)"]:::actor
    Admin["Quản Trị Viên<br>(Super Admin)"]:::actor

    PayGW["Cổng Thanh Toán<br>(Napas / Visa / Momo)"]:::actor
    Notify["Hệ Thống SMS/Email<br>(Notification)"]:::actor

    VIP -.->|Kế thừa| Guest

    subgraph CAR_IF["HỆ THỐNG PHÂN PHỐI SIÊU XE CAR:IF (PORSCHE & MERCEDES-BENZ)"]
        subgraph PKG1["1. Trưng Bày & Cấu Hình"]
            UC01(["UC01: Tra cứu & Lọc xe"]):::uc
            UC02(["UC02: Trải nghiệm Scrollytelling 3D"]):::uc
            UC03(["UC03: Tùy biến màu sơn xe"]):::uc
            UC04(["UC04: Gửi form tư vấn"]):::uc
        end

        subgraph PKG2["2. Đặt Lịch & Thanh Toán Cọc"]
            UC05(["UC05: Đặt cọc giữ xe số VIN"]):::uc
            UC06(["UC06: Xử lý thanh toán cọc"]):::uc
            UC07(["UC07: Xuất biên lai điện tử PDF"]):::uc
            UC08(["UC08: Áp dụng Voucher ưu đãi"]):::ext
            UC09(["UC09: Đăng ký lái thử VIP"]):::uc
            UC10(["UC10: Chọn địa điểm lái thử"]):::inc
        end

        subgraph PKG3["3. Tài Khoản & Bảo Mật VIP"]
            UC11(["UC11: Đăng ký thành viên VIP"]):::uc
            UC12(["UC12: Đăng nhập hệ thống"]):::uc
            UC13(["UC13: Xác thực 2 lớp OTP (2FA)"]):::inc
            UC14(["UC14: Tra cứu đơn hàng của tôi"]):::uc
        end

        subgraph PKG4["4. Vận Hành & Quản Trị Sales"]
            UC15(["UC15: Quản lý Leads & CRM"]):::uc
            UC16(["UC16: Phê duyệt lịch lái thử"]):::uc
            UC17(["UC17: Phân bổ xe lái thử & Driver"]):::inc
            UC18(["UC18: Cập nhật tiến độ giao xe"]):::uc
        end

        subgraph PKG5["5. Quản Trị Kho VIN & Giám Sát SOC"]
            UC19(["UC19: Quản lý danh mục xe & Specs"]):::uc
            UC20(["UC20: Quản lý kho xe theo số VIN"]):::uc
            UC21(["UC21: Theo dõi báo cáo doanh thu"]):::uc
            UC22(["UC22: Giám sát nhật ký an ninh SOC"]):::uc
        end
    end

    Guest --> UC01
    Guest --> UC02
    Guest --> UC03
    Guest --> UC04
    Guest --> UC11
    Guest --> UC12

    VIP --> UC05
    VIP --> UC09
    VIP --> UC14

    Sales --> UC15
    Sales --> UC16
    Sales --> UC18

    Admin --> UC19
    Admin --> UC20
    Admin --> UC21
    Admin --> UC22

    UC12 -.->|&lt;&lt;include&gt;&gt;| UC13
    UC09 -.->|&lt;&lt;include&gt;&gt;| UC10
    UC05 -.->|&lt;&lt;include&gt;&gt;| UC06
    UC06 -.->|&lt;&lt;include&gt;&gt;| UC07
    UC05 <.-|&lt;&lt;extend&gt;&gt;| UC08
    UC16 -.->|&lt;&lt;include&gt;&gt;| UC17

    UC06 --> PayGW
    UC07 --> Notify
    UC13 --> Notify
```

---

### 2.3. Bảng đặc tả Use Case chi tiết (Chuẩn IEEE 830)

#### Bảng Đặc Tả UC09: Đăng ký Lái thử VIP tận nơi (Book VIP Test Drive)
| Mục | Nội Dung Chi Tiết |
| :--- | :--- |
| **Mã Use Case** | **UC09** |
| **Tên Use Case** | Đăng ký Lái thử VIP tận nơi (Book VIP Test Drive) |
| **Tác nhân chính** | Khách Hàng VIP (VIP Client) |
| **Tác nhân hỗ trợ** | Chuyên viên Sales, Hệ thống Email/SMS |
| **Mô tả tóm tắt** | Cho phép khách hàng VIP đặt lịch trải nghiệm thực tế xe tại Showroom Flagship, Giao xe tận nhà hoặc Trải nghiệm đường đua riêng. |
| **Tiền điều kiện** | 1. Người dùng đã đăng nhập tài khoản VIP trên hệ thống.<br>2. Mẫu xe mong muốn còn xe lái thử khả dụng trong kho `car_inventory`. |
| **Hậu điều kiện** | 1. Đơn đăng ký được lưu vào bảng `test_drive_bookings` với trạng thái `PENDING`.<br>2. Mã hẹn `booking_code` được cấp phát và gửi xác nhận qua SMS/Email. |
| **Luồng sự kiện chính (Basic Flow)** | 1. Khách hàng bấm nút **"Lái thử VIP"** tại trang chi tiết xe (`detail.html`).<br>2. Hệ thống hiển thị Modal đăng ký với thông tin mẫu xe đã chọn (*Porsche 911 GT3 RS* hoặc *BMW M GT*).<br>3. Khách hàng chọn hình thức lái thử: Tại Showroom, Giao xe tận nhà, hoặc Đường đua riêng (Track Day).<br>4. Khách hàng chọn Ngày lái thử, Khung giờ mong muốn và nhập Số Giấy phép lái xe (GPLX B2 trở lên).<br>5. Khách hàng xác nhận đồng ý với điều khoản an toàn và bấm **"Gửi Yêu Cầu"**.<br>6. Hệ thống kiểm tra dữ liệu hợp lệ và tự động sinh mã `TD-YYYYMMDD-XXXX`.<br>7. Hệ thống gửi thông báo xác nhận thành công tới khách hàng và phân bổ Lead cho Sales chi nhánh. |
| **Luồng rẽ nhánh (Alternative Flows)** | **A1. Trùng khung giờ hẹn**: Nếu khung giờ đã được khách khác đặt trước, hệ thống hiển thị thông báo và gợi ý các khung giờ trống kế tiếp (+30 phút).<br>**A2. Chưa cập nhật số GPLX**: Hệ thống yêu cầu khách hàng bổ sung số GPLX trước khi gửi đơn. |
| **Luồng ngoại lệ (Exception Flow)** | **E1. Mất kết nối CSDL**: Hệ thống lưu tạm thông tin vào LocalStorage và hiển thị thông báo "Hệ thống đang bảo trì, vui lòng thử lại sau ít phút". |

---

#### Bảng Đặc Tả UC11: Đặt cọc giữ xe trực tuyến theo số VIN (Online Car Reservation)
| Mục | Nội Dung Chi Tiết |
| :--- | :--- |
| **Mã Use Case** | **UC11** |
| **Tên Use Case** | Đặt cọc giữ xe trực tuyến theo số VIN (Online Car Reservation) |
| **Tác nhân chính** | Khách Hàng VIP (VIP Client) |
| **Tác nhân hỗ trợ** | Cổng Thanh Toán (Napas/Visa), Quản Trị Kho |
| **Mô tả tóm tắt** | Khách hàng tiến hành đặt cọc trước (10% hoặc 100% giá xe) để khóa quyền sở hữu chiếc xe vật lý độc bản theo số khung VIN trong kho. |
| **Tiền điều kiện** | Chiếc xe vật lý trong bảng `car_inventory` đang ở trạng thái `IN_STOCK`. |
| **Hậu điều kiện** | 1. Trạng thái xe trong kho chuyển sang `RESERVED`.<br>2. Bản ghi giao dịch được lưu vào bảng `bookings` với trạng thái `SUCCESS`.<br>3. Xuất biên lai cọc điện tử PDF có chữ ký số và mã QR bảo mật. |
| **Luồng sự kiện chính (Basic Flow)** | 1. Khách chọn màu xe và phiên bản tại trang `detail.html`, sau đó bấm **"Báo Giá Ngay / Đặt Cọc Xe"**.<br>2. Hệ thống kiểm tra đăng nhập VIP; nếu chưa đăng nhập, kích hoạt luồng `<<include>>` UC06 (Đăng nhập/2FA).<br>3. Hệ thống tải danh sách các xe vật lý có sẵn trong kho theo số khung VIN tại các chi nhánh Hà Nội / TP.HCM / Đà Nẵng.<br>4. Khách hàng chọn số VIN cụ thể, chọn mức thanh toán (Cọc 10% hoặc Thanh toán toàn bộ).<br>5. (Mở rộng `<<extend>>`) Khách hàng nhập mã Voucher chiết khấu đặc quyền (nếu có).<br>6. Hệ thống khóa tạm thời xe trong kho (thời gian giữ chỗ 15 phút) và chuyển tiếp sang Cổng thanh toán.<br>7. Khách hàng quét mã Napas VietQR hoặc thanh toán qua thẻ quốc tế Visa/Mastercard.<br>8. Cổng thanh toán phản hồi tín hiệu IPN/Webhook thành công.<br>9. Hệ thống chính thức cập nhật xe sang trạng thái `RESERVED`, tạo mã Booking và xuất biên lai PDF. |
| **Luồng rẽ nhánh (Alternative Flows)** | **A1. Áp dụng Voucher**: Hệ thống kiểm tra tính hợp lệ của mã giảm giá và khấu trừ trực tiếp vào số tiền cọc cần thanh toán. |
| **Luồng ngoại lệ (Exception Flow)** | **E1. Thanh toán thất bại hoặc quá hạn 15 phút**: Hệ thống hủy đơn, mở khóa xe trở lại trạng thái `IN_STOCK` và thông báo lý do bị từ chối cho khách hàng. |

---

---

### 2.4. Sơ đồ Use Case phân rã theo từng Tác nhân (Actor-Centric Use Case Diagrams)

> [!TIP]
> **Rất hữu ích khi làm Slide thuyết trình:**
> Khi trình bày trước Hội đồng Giảng viên, thay vì chiếu một sơ đồ tổng thể quá nhiều chữ, bro hãy chiếu lần lượt 4 slide tương ứng với 4 Tác nhân dưới đây để giảng viên dễ theo dõi và đánh giá cao tính mạch lạc.

#### 1. Tác nhân: Khách vãng lai (Guest User)
* **Phạm vi nghiệp vụ:** Khách hàng mới truy cập website, trải nghiệm hình ảnh, video 4K, đổi màu sơn, gửi tư vấn và đăng ký/đăng nhập.
* **Mã nguồn PlantUML:**
```plantuml
@startuml
title SƠ ĐỒ USE CASE - PHÂN HỆ KHÁCH VÃNG LAI (GUEST USER)
left to right direction
skinparam packageStyle rectangle
skinparam shadowing true
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 12
skinparam roundcorner 10

skinparam actor {
    BackgroundColor #0B0C10
    BorderColor #00E5FF
    FontColor #000000
    FontSize 13
}
skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #1F2937
    ArrowColor #2563EB
}

actor "Khách vãng lai\n(Guest User)" as Guest
actor "Hệ thống SMS/Email\n(Notification)" as NotifyService <<External>>

rectangle "CAR:IF - Trải Nghiệm Khách Vãng Lai" {
    usecase "UC01: Tra cứu & Lọc đội xe sang\n(Browse & Filter Fleet)" as UC01
    usecase "UC02: Trải nghiệm Scrollytelling 3D\n(Explore 3D Hotspots & Specs)" as UC02
    usecase "UC03: Tùy biến màu sơn xe thời gian thực\n(Customize Car Paint Colors)" as UC03
    usecase "UC04: Gửi form yêu cầu tư vấn & báo giá\n(Submit Consultation Lead)" as UC04
    usecase "UC05: Đăng ký tài khoản thành viên\n(Register VIP Account)" as UC05
    usecase "UC06: Đăng nhập hệ thống\n(Authenticate User)" as UC06
    usecase "UC07: Xác thực 2 lớp qua OTP/Email\n(Verify 2FA Token)" as UC07
}

Guest --> UC01
Guest --> UC02
Guest --> UC03
Guest --> UC04
Guest --> UC05
Guest --> UC06

UC06 .right.> UC07 : <<include>>
UC07 --> NotifyService

@enduml
```

* **Mã nguồn Mermaid:**
```mermaid
flowchart LR
    classDef actor fill:#0B0C10,stroke:#00E5FF,stroke-width:2px,color:#FFFFFF;
    classDef uc fill:#1E293B,stroke:#94A3B8,stroke-width:1.5px,color:#F8FAFC;
    classDef inc fill:#0F172A,stroke:#38BDF8,stroke-dasharray: 5 5,color:#38BDF8;

    Guest["Khách Vãng Lai<br>(Guest User)"]:::actor
    Notify["Hệ Thống SMS/Email<br>(Notification)"]:::actor

    subgraph CAR_IF["CAR:IF - Trải Nghiệm Khách Vãng Lai"]
        UC01(["UC01: Tra cứu & Lọc đội xe sang"]):::uc
        UC02(["UC02: Trải nghiệm Scrollytelling 3D"]):::uc
        UC03(["UC03: Tùy biến màu sơn thời gian thực"]):::uc
        UC04(["UC04: Gửi form tư vấn & Báo giá"]):::uc
        UC05(["UC05: Đăng ký tài khoản VIP"]):::uc
        UC06(["UC06: Đăng nhập hệ thống"]):::uc
        UC07(["UC07: Xác thực 2 lớp OTP/Email"]):::inc
    end

    Guest --> UC01
    Guest --> UC02
    Guest --> UC03
    Guest --> UC04
    Guest --> UC05
    Guest --> UC06

    UC06 -.->|<<include>>| UC07
    UC07 --> Notify
```

---

#### 2. Tác nhân: Khách hàng VIP (VIP Client)
* **Phạm vi nghiệp vụ:** Khách hàng đã định danh, sở hữu đặc quyền đặt lịch lái thử tận nơi, đặt cọc giữ số khung VIN và thanh toán trực tuyến.
* **Mã nguồn PlantUML:**
```plantuml
@startuml
title SƠ ĐỒ USE CASE - PHÂN HỆ KHÁCH HÀNG VIP (VIP CLIENT)
left to right direction
skinparam packageStyle rectangle
skinparam shadowing true
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 12
skinparam roundcorner 10

skinparam actor {
    BackgroundColor #0B0C10
    BorderColor #00E5FF
    FontColor #000000
    FontSize 13
}
skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #1F2937
    ArrowColor #2563EB
}

actor "Khách hàng VIP\n(VIP Client)" as VIP
actor "Cổng Thanh toán\n(Napas / Visa / Momo)" as PayGW <<External>>
actor "Hệ thống SMS/Email\n(Notification Service)" as NotifyService <<External>>

rectangle "CAR:IF - Dịch Vụ Đặc Quyền Khách Hàng VIP" {
    usecase "UC08: Quản lý hồ sơ cá nhân VIP\n(Manage VIP Profile)" as UC08
    usecase "UC09: Đăng ký lái thử VIP tận nơi\n(Book VIP Test Drive)" as UC09
    usecase "UC10: Chọn địa điểm & lịch trình lái\n(Select Drive Location & Time)" as UC10
    usecase "UC11: Đặt cọc xe giữ số khung VIN\n(Online Car Reservation)" as UC11
    usecase "UC12: Áp dụng mã đặc quyền / Voucher\n(Apply VIP Voucher)" as UC12
    usecase "UC13: Xử lý giao dịch thanh toán\n(Process Online Payment)" as UC13
    usecase "UC14: Xuất biên lai điện tử & Mã hợp đồng\n(Issue Electronic Receipt)" as UC14
    usecase "UC15: Tra cứu tiến độ đơn cọc & Hợp đồng\n(Track Reservation Status)" as UC15
}

VIP --> UC08
VIP --> UC09
VIP --> UC11
VIP --> UC15

UC09 .right.> UC10 : <<include>>
UC11 .right.> UC13 : <<include>>
UC13 .right.> UC14 : <<include>>
UC12 .left.> UC11 : <<extend>>

UC13 --> PayGW
UC14 --> NotifyService

@enduml
```

* **Mã nguồn Mermaid:**
```mermaid
flowchart LR
    classDef actor fill:#0B0C10,stroke:#00E5FF,stroke-width:2px,color:#FFFFFF;
    classDef uc fill:#1E293B,stroke:#94A3B8,stroke-width:1.5px,color:#F8FAFC;
    classDef inc fill:#0F172A,stroke:#38BDF8,stroke-dasharray: 5 5,color:#38BDF8;
    classDef ext fill:#0F172A,stroke:#F59E0B,stroke-dasharray: 5 5,color:#F59E0B;

    VIP["Khách Hàng VIP<br>(VIP Client)"]:::actor
    PayGW["Cổng Thanh Toán<br>(Napas / Visa / Momo)"]:::actor
    Notify["Hệ Thống SMS/Email<br>(Notification)"]:::actor

    subgraph CAR_IF["CAR:IF - Dịch Vụ Đặc Quyền Khách Hàng VIP"]
        UC08(["UC08: Quản lý hồ sơ VIP"]):::uc
        UC09(["UC09: Đăng ký lái thử VIP tận nơi"]):::uc
        UC10(["UC10: Chọn địa điểm & Lịch trình"]):::inc
        UC11(["UC11: Đặt cọc giữ số khung VIN"]):::uc
        UC12(["UC12: Áp dụng Voucher ưu đãi"]):::ext
        UC13(["UC13: Xử lý thanh toán cọc"]):::inc
        UC14(["UC14: Xuất biên lai điện tử PDF"]):::inc
        UC15(["UC15: Tra cứu tiến độ đơn cọc"]):::uc
    end

    VIP --> UC08
    VIP --> UC09
    VIP --> UC11
    VIP --> UC15

    UC09 -.->|<<include>>| UC10
    UC11 -.->|<<include>>| UC13
    UC13 -.->|<<include>>| UC14
    UC11 <.-|<<extend>>| UC12

    UC13 --> PayGW
    UC14 --> Notify
```

---

#### 3. Tác nhân: Chuyên viên Tư vấn & Bán hàng (Sales Representative)
* **Phạm vi nghiệp vụ:** Quản lý Leads tiềm năng, điều phối và phê duyệt lịch lái thử, phân bổ xe lái thử và cập nhật tiến độ bàn giao xe.
* **Mã nguồn PlantUML:**
```plantuml
@startuml
title SƠ ĐỒ USE CASE - PHÂN HỆ CHUYÊN VIÊN SALES (SALES REPRESENTATIVE)
left to right direction
skinparam packageStyle rectangle
skinparam shadowing true
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 12
skinparam roundcorner 10

skinparam actor {
    BackgroundColor #0B0C10
    BorderColor #00E5FF
    FontColor #000000
    FontSize 13
}
skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #1F2937
    ArrowColor #2563EB
}

actor "Chuyên viên Tư vấn\n(Sales Representative)" as Sales
actor "Khách hàng VIP\n(VIP Client)" as VIP <<External>>

rectangle "CAR:IF - Phân Hệ Vận Hành & Quản Trị Sales (CRM)" {
    usecase "UC16: Tiếp nhận & Phân bổ Lead tư vấn\n(Manage & Assign Leads)" as UC16
    usecase "UC17: Phê duyệt lịch lái thử VIP\n(Approve Test Drive Schedule)" as UC17
    usecase "UC18: Phân bổ xe lái thử & nhân viên\n(Allocate Test Vehicle & Driver)" as UC18
    usecase "UC19: Cập nhật tiến độ giao xe\n(Update Delivery Status)" as UC19
    usecase "UC15: Tra cứu & Đối soát đơn cọc VIN\n(Track Reservation & VIN)" as UC15
}

Sales --> UC16
Sales --> UC17
Sales --> UC19
Sales --> UC15

UC17 .right.> UC18 : <<include>>
UC19 --> VIP : Thông báo bàn giao

@enduml
```

* **Mã nguồn Mermaid:**
```mermaid
flowchart LR
    classDef actor fill:#0B0C10,stroke:#00E5FF,stroke-width:2px,color:#FFFFFF;
    classDef uc fill:#1E293B,stroke:#94A3B8,stroke-width:1.5px,color:#F8FAFC;
    classDef inc fill:#0F172A,stroke:#38BDF8,stroke-dasharray: 5 5,color:#38BDF8;

    Sales["Chuyên Viên Sales<br>(Sales Rep)"]:::actor
    VIP["Khách Hàng VIP<br>(VIP Client)"]:::actor

    subgraph CAR_IF["CAR:IF - Phân Hệ Quản Trị Sales & CRM"]
        UC16(["UC16: Tiếp nhận & Phân bổ Leads"]):::uc
        UC17(["UC17: Phê duyệt lịch lái thử VIP"]):::uc
        UC18(["UC18: Phân bổ xe lái thử & Driver"]):::inc
        UC19(["UC19: Cập nhật tiến độ giao xe"]):::uc
        UC15(["UC15: Tra cứu & Đối soát đơn cọc VIN"]):::uc
    end

    Sales --> UC16
    Sales --> UC17
    Sales --> UC19
    Sales --> UC15

    UC17 -.->|<<include>>| UC18
    UC19 --> VIP
```

---

#### 4. Tác nhân: Quản trị viên hệ thống & An ninh (Super Admin / SOC)
* **Phạm vi nghiệp vụ:** Quản lý kho xe số khung VIN, cập nhật danh mục & thông số kỹ thuật xe, theo dõi doanh thu và giám sát nhật ký an ninh phát hiện xâm nhập.
* **Mã nguồn PlantUML:**
```plantuml
@startuml
title SƠ ĐỒ USE CASE - PHÂN HỆ QUẢN TRỊ VIÊN & SOC (SUPER ADMIN)
left to right direction
skinparam packageStyle rectangle
skinparam shadowing true
skinparam defaultFontName "Segoe UI"
skinparam defaultFontSize 12
skinparam roundcorner 10

skinparam actor {
    BackgroundColor #0B0C10
    BorderColor #00E5FF
    FontColor #000000
    FontSize 13
}
skinparam usecase {
    BackgroundColor #FFFFFF
    BorderColor #1F2937
    ArrowColor #2563EB
}

actor "Quản trị viên & SOC\n(Super Admin)" as Admin

rectangle "CAR:IF - Phân Hệ Quản Trị Kho VIN & Giám Sát An Ninh SOC" {
    usecase "UC20: Quản lý danh mục & Thông số xe\n(Manage Car Catalog & Specs)" as UC20
    usecase "UC21: Quản lý kho xe vật lý theo số VIN\n(Manage Inventory VIN)" as UC21
    usecase "UC22: Báo cáo doanh thu & Đơn hàng cọc\n(Monitor Sales & Revenue)" as UC22
    usecase "UC23: Giám sát nhật ký an ninh hệ thống\n(Monitor SOC Audit Logs)" as UC23
    usecase "UC24: Truy vết IP & Chặn xâm nhập\n(Trace Suspicious IP & Block)" as UC24
}

Admin --> UC20
Admin --> UC21
Admin --> UC22
Admin --> UC23

UC24 .left.> UC23 : <<extend>>

@enduml
```

* **Mã nguồn Mermaid:**
```mermaid
flowchart LR
    classDef actor fill:#0B0C10,stroke:#00E5FF,stroke-width:2px,color:#FFFFFF;
    classDef uc fill:#1E293B,stroke:#94A3B8,stroke-width:1.5px,color:#F8FAFC;
    classDef ext fill:#0F172A,stroke:#F59E0B,stroke-dasharray: 5 5,color:#F59E0B;

    Admin["Quản Trị Viên & SOC<br>(Super Admin)"]:::actor

    subgraph CAR_IF["CAR:IF - Phân Hệ Quản Trị Kho VIN & Giám Sát SOC"]
        UC20(["UC20: Quản lý danh mục & Specs"]):::uc
        UC21(["UC21: Quản lý kho xe theo số VIN"]):::uc
        UC22(["UC22: Báo cáo doanh thu & Đơn cọc"]):::uc
        UC23(["UC23: Giám sát nhật ký an ninh SOC"]):::uc
        UC24(["UC24: Truy vết IP & Chặn xâm nhập"]):::ext
    end

    Admin --> UC20
    Admin --> UC21
    Admin --> UC22
    Admin --> UC23

    UC23 <.-|<<extend>>| UC24
```

## 3. BIỂU ĐỒ QUAN HỆ THỰC THỂ (ERD - ENTITY-RELATIONSHIP DIAGRAM)

### 3.1. Mã nguồn PlantUML cho Sơ đồ ERD (Chuẩn Crow's Foot & 3NF)

```plantuml
@startuml
title SƠ ĐỒ THỰC THỂ LIÊN KẾT (ERD) - DATABASE: car_showroom (MySQL 3NF)
skinparam linetype ortho
skinparam shadowing true
skinparam roundcorner 5
skinparam defaultFontName "Segoe UI"
skinparam class {
    BackgroundColor #FFFFFF
    BorderColor #1E293B
    HeaderBackgroundColor #0F172A
    FontColor #000000
    FontSize 11
}

entity "users" as users {
    * **id** : BIGINT [PK, AI]
    --
    * **email** : VARCHAR(150) <<UK>>
    * full_name : VARCHAR(150)
    * phone : VARCHAR(20)
    * password_hash : VARCHAR(255)
    role : ENUM('GUEST','VIP_CLIENT','PARTNER','ADMIN_SALES')
    two_factor_secret : VARCHAR(100)
    is_active : BOOLEAN
    * created_at : TIMESTAMP
}

entity "cars" as cars {
    * **id** : BIGINT [PK, AI]
    --
    * brand : ENUM('Porsche','BMW')
    * model_name : VARCHAR(150)
    * **slug** : VARCHAR(150) <<UK>>
    model_year : INT
    * price_vnd : DECIMAL(15,2)
    category : ENUM('Coupe','Sedan','SUV')
    badge_title : VARCHAR(100)
    badge_subtitle : VARCHAR(100)
    engine_specs : VARCHAR(255)
    horsepower : INT
    rpm_range : VARCHAR(50)
    torque_nm : INT
    acceleration_seconds : DECIMAL(3,1)
    top_speed_kmh : INT
    transmission : VARCHAR(150)
    seats_capacity : INT
    seats_sub : VARCHAR(150)
    primary_image_url : VARCHAR(500)
    brand_logo_url : VARCHAR(255)
    tax_deduction_monthly : VARCHAR(100)
    description : TEXT
    * created_at : TIMESTAMP
}

entity "car_colors" as car_colors {
    * **id** : BIGINT [PK, AI]
    --
    * car_id : BIGINT <<FK>>
    * color_name : VARCHAR(100)
    * color_hex : VARCHAR(20)
    * image_url : VARCHAR(500)
}

entity "car_gallery" as car_gallery {
    * **id** : BIGINT [PK, AI]
    --
    * car_id : BIGINT <<FK>>
    * title : VARCHAR(150)
    * tag : VARCHAR(50)
    description : VARCHAR(255)
    * image_url : VARCHAR(500)
    display_order : INT
}

entity "car_hotspots" as car_hotspots {
    * **id** : BIGINT [PK, AI]
    --
    * car_id : BIGINT <<FK>>
    * title : VARCHAR(100)
    * description : VARCHAR(255)
    * pos_x_percent : FLOAT
    * pos_y_percent : FLOAT
}

entity "car_inventory" as car_inventory {
    * **id** : BIGINT [PK, AI]
    --
    * car_id : BIGINT <<FK>>
    * **vin_number** : VARCHAR(50) <<UK>>
    * branch_location : ENUM('Hà Nội','TP.HCM','Đà Nẵng')
    exterior_color : VARCHAR(100)
    interior_color : VARCHAR(100)
    mileage_km : INT
    status : ENUM('IN_STOCK','RESERVED','DELIVERED')
    * created_at : TIMESTAMP
}

entity "bookings" as bookings {
    * **id** : BIGINT [PK, AI]
    --
    * **booking_code** : VARCHAR(50) <<UK>>
    user_id : BIGINT <<FK>>
    * car_id : BIGINT <<FK>>
    * customer_name : VARCHAR(150)
    * customer_phone : VARCHAR(20)
    * customer_email : VARCHAR(150)
    vin_number : VARCHAR(50)
    selected_color : VARCHAR(100)
    payment_type : ENUM('DEPOSIT','FULL_PAYMENT')
    * total_car_price : DECIMAL(15,2)
    * deposit_amount : DECIMAL(15,2)
    voucher_code : VARCHAR(50)
    discount_amount : DECIMAL(15,2)
    * final_amount_paid : DECIMAL(15,2)
    * payment_method : ENUM('VISA_MASTER','NAPAS_QR','WALLET')
    payment_status : ENUM('PENDING','SUCCESS','FAILED')
    electronic_receipt_url : VARCHAR(500)
    notes : TEXT
    * created_at : TIMESTAMP
}

entity "test_drive_bookings" as test_drive_bookings {
    * **id** : BIGINT [PK, AI]
    --
    * **booking_code** : VARCHAR(50) <<UK>>
    * car_id : BIGINT <<FK>>
    * customer_name : VARCHAR(150)
    * customer_phone : VARCHAR(20)
    * customer_email : VARCHAR(150)
    * preferred_date : DATE
    preferred_time : VARCHAR(20)
    drive_location : ENUM('AT_SHOWROOM','HOME_DELIVERY','PRIVATE_TRACK')
    * driver_license_no : VARCHAR(50)
    allocated_inventory_id : BIGINT
    status : ENUM('PENDING','CONFIRMED','COMPLETED','CANCELLED')
    sales_rep_name : VARCHAR(100)
    notes : TEXT
    * created_at : TIMESTAMP
}

entity "leads_consultation" as leads_consultation {
    * **id** : BIGINT [PK, AI]
    --
    * car_id : BIGINT <<FK>>
    * customer_name : VARCHAR(150)
    * customer_phone : VARCHAR(20)
    customer_email : VARCHAR(150)
    province : VARCHAR(100)
    ownership_type : VARCHAR(100)
    status : ENUM('NEW','CONTACTED','QUOTED','CLOSED')
    assigned_sales : VARCHAR(100)
    notes : TEXT
    * created_at : TIMESTAMP
}

entity "soc_audit_logs" as soc_audit_logs {
    * **id** : BIGINT [PK, AI]
    --
    * actor_email : VARCHAR(150)
    * action : VARCHAR(100)
    target_entity : VARCHAR(100)
    target_id : VARCHAR(50)
    * ip_address : VARCHAR(50)
    user_agent : VARCHAR(255)
    status : ENUM('SUCCESS','WARNING','CRITICAL')
    details : TEXT
    * log_time : TIMESTAMP
}

' Quan hệ Crow's Foot Cardinality
cars ||--o{ car_colors : "1 car có nhiều màu sơn"
cars ||--o{ car_gallery : "1 car có nhiều ảnh cận cảnh"
cars ||--o{ car_hotspots : "1 car có nhiều điểm radar"
cars ||--o{ car_inventory : "1 car có nhiều xe trong kho (VIN)"

cars ||--o{ bookings : "1 car có nhiều đơn cọc"
users ||--o{ bookings : "1 user có nhiều đơn cọc"

cars ||--o{ test_drive_bookings : "1 car được lái thử nhiều lần"
cars ||--o{ leads_consultation : "1 car nhận nhiều leads tư vấn"

@enduml
```

### 3.2. Mã nguồn Mermaid cho Sơ đồ ERD

```mermaid
erDiagram
    USERS ||--o{ BOOKINGS : "places"
    CARS ||--o{ CAR_COLORS : "has"
    CARS ||--o{ CAR_GALLERY : "contains"
    CARS ||--o{ CAR_HOTSPOTS : "displays"
    CARS ||--o{ CAR_INVENTORY : "stocks"
    CARS ||--o{ BOOKINGS : "reserved_in"
    CARS ||--o{ TEST_DRIVE_BOOKINGS : "tested_in"
    CARS ||--o{ LEADS_CONSULTATION : "inquired_in"

    USERS {
        bigint id PK
        string full_name
        string email UK
        string phone
        string password_hash
        string role "GUEST, VIP_CLIENT, PARTNER, ADMIN_SALES"
        string two_factor_secret
        boolean is_active
        timestamp created_at
    }

    CARS {
        bigint id PK
        string brand "Porsche, BMW"
        string model_name
        string slug UK
        int model_year
        decimal price_vnd
        string category "Coupe, Sedan, SUV"
        string engine_specs
        int horsepower
        int torque_nm
        decimal acceleration_seconds
        int top_speed_kmh
        string transmission
        int seats_capacity
        string primary_image_url
        string brand_logo_url
        timestamp created_at
    }

    CAR_COLORS {
        bigint id PK
        bigint car_id FK
        string color_name
        string color_hex
        string image_url
    }

    CAR_GALLERY {
        bigint id PK
        bigint car_id FK
        string title
        string tag
        string image_url
        int display_order
    }

    CAR_HOTSPOTS {
        bigint id PK
        bigint car_id FK
        string title
        string description
        float pos_x_percent
        float pos_y_percent
    }

    CAR_INVENTORY {
        bigint id PK
        bigint car_id FK
        string vin_number UK
        string branch_location "Ha Noi, TP.HCM, Da Nang"
        string exterior_color
        string interior_color
        int mileage_km
        string status "IN_STOCK, RESERVED, DELIVERED"
        timestamp created_at
    }

    BOOKINGS {
        bigint id PK
        string booking_code UK
        bigint user_id FK
        bigint car_id FK
        string customer_name
        string customer_phone
        string customer_email
        string vin_number
        decimal total_car_price
        decimal deposit_amount
        decimal final_amount_paid
        string payment_method "VISA_MASTER, NAPAS_QR, WALLET"
        string payment_status "PENDING, SUCCESS, FAILED"
        string electronic_receipt_url
        timestamp created_at
    }

    TEST_DRIVE_BOOKINGS {
        bigint id PK
        string booking_code UK
        bigint car_id FK
        string customer_name
        string customer_phone
        date preferred_date
        string preferred_time
        string drive_location "AT_SHOWROOM, HOME_DELIVERY, PRIVATE_TRACK"
        string driver_license_no
        string status "PENDING, CONFIRMED, COMPLETED, CANCELLED"
        timestamp created_at
    }

    LEADS_CONSULTATION {
        bigint id PK
        bigint car_id FK
        string customer_name
        string customer_phone
        string customer_email
        string province
        string status "NEW, CONTACTED, QUOTED, CLOSED"
        string assigned_sales
        timestamp created_at
    }

    SOC_AUDIT_LOGS {
        bigint id PK
        string actor_email
        string action
        string target_entity
        string ip_address
        string status "SUCCESS, WARNING, CRITICAL"
        timestamp log_time
    }
```

---

## 4. BIỂU ĐỒ HOẠT ĐỘNG (ACTIVITY DIAGRAMS)

### 4.1. Mã nguồn PlantUML Activity Diagram với Swimlanes (4 Làn Bơi)

```plantuml
@startuml
title SƠ ĐỒ HOẠT ĐỘNG: QUY TRÌNH ĐẶT CỌC GIỮ XE TRỰC TUYẾN (CAR:IF ONLINE RESERVATION)
skinparam defaultFontName "Segoe UI"
skinparam shadowing true
skinparam roundcorner 8
skinparam ActivityDiamondBackgroundColor #FEF3C7
skinparam ActivityDiamondBorderColor #D97706
skinparam ActivityBackgroundColor #F8FAFC
skinparam ActivityBorderColor #334155

|#E0F2FE|Khách Hàng (Customer)|
|#F1F5F9|Hệ Thống Web CAR:IF|
|#FEFCE8|Cổng Thanh Toán & Ngân Hàng|
|#ECFDF5|Phòng Kinh Doanh & CRM|

|Khách Hàng|
start
:Truy cập trang Chi tiết xe (detail.html);
:Trải nghiệm video 4K & Xem thông số kỹ thuật;
:Tùy chọn màu sơn ngoại thất & Gói trang bị;
:Nhấn nút "BÁO GIÁ NGAY / ĐẶT CỌC XE";

|Hệ Thống Web CAR:IF|
:Kiểm tra trạng thái phiên làm việc;
if (Đã đăng nhập tài khoản VIP?) then (Chưa)
    :Hiển thị Modal Đăng nhập / Đăng ký VIP;
    |Khách Hàng|
    :Nhập Email, Mật khẩu & Xác thực OTP 2FA;
    |Hệ Thống Web CAR:IF|
    :Cấp phát phiên đăng nhập JWT hợp lệ;
else (Đã đăng nhập)
endif

:Truy vấn kho xe khả dụng (status = 'IN_STOCK');
:Hiển thị danh sách số khung VIN theo từng chi nhánh;

|Khách Hàng|
:Chọn số khung VIN độc bản mong muốn;
:Chọn phương thức thanh toán cọc (10% giá niêm yết);
:Xác nhận Điều khoản thỏa thuận mua bán xe sang;
:Nhấn "TIẾN HÀNH THANH TOÁN";

|Hệ Thống Web CAR:IF|
:Tạo mã đơn hàng duy nhất (VD: BK-20261114-8899);
:Khóa tạm thời xe trong kho (Thời gian giữ 15 phút);
:Điều hướng sang Cổng thanh toán được chỉ định;

|Cổng Thanh Toán & Ngân Hàng|
if (Phương thức thanh toán?) then (Napas VietQR 24/7)
    :Sinh mã QR VietQR động kèm cú pháp định danh;
    |Khách Hàng|
    :Mở Mobile Banking quét mã QR chuyển khoản;
    |Cổng Thanh Toán & Ngân Hàng|
    :Ngân hàng gửi tín hiệu Webhook / IPN thành công;
else (Thẻ Quốc Tế Visa/Mastercard)
    |Khách Hàng|
    :Nhập Số thẻ, Ngày hết hạn, Mã CVV;
    |Cổng Thanh Toán & Ngân Hàng|
    :Xác thực 3D-Secure qua mã OTP ngân hàng phát hành;
    :Trừ tiền tài khoản thẻ & Phản hồi kết quả;
endif

if (Giao dịch thành công?) then (Thất bại / Hết hạn 15 phút)
    |Hệ Thống Web CAR:IF|
    :Mở khóa số khung VIN về lại trạng thái 'IN_STOCK';
    :Ghi log giao dịch thất bại vào soc_audit_logs;
    :Hiển thị thông báo lỗi & Lý do bị từ chối;
    |Khách Hàng|
    :Chọn thử lại phương thức khác hoặc hủy đơn;
    stop
else (Thành công)
    |Hệ Thống Web CAR:IF|
    :Cập nhật trạng thái xe: status = 'RESERVED';
    :Lưu bản ghi đơn cọc vào bảng bookings (payment_status = 'SUCCESS');
    :Tự động sinh Biên lai cọc điện tử PDF có mã QR & Chữ ký số;
    :Ghi nhận nhật ký an ninh vào soc_audit_logs;

    |Phòng Kinh Doanh & CRM|
    :Đẩy Lead đơn hàng vào bảng điều khiển Sales CRM;
    :Gửi email & SMS thông báo cho Chuyên viên tư vấn chi nhánh;

    |Khách Hàng|
    :Nhận email xác nhận kèm file Biên lai điện tử PDF;
    :Xem màn hình Chúc mừng & Đồng hồ đếm ngược ngày giao xe;
    stop
endif

@enduml
```

### 4.2. Mã nguồn Mermaid Activity Diagram

```mermaid
flowchart TD
    classDef startend fill:#0B0C10,stroke:#00E5FF,stroke-width:2px,color:#FFFFFF;
    classDef action fill:#1E293B,stroke:#94A3B8,stroke-width:1.5px,color:#F8FAFC;
    classDef decision fill:#0F172A,stroke:#F59E0B,stroke-width:1.5px,color:#FDE68A;
    classDef sys fill:#1E1B4B,stroke:#818CF8,stroke-width:1.5px,color:#E0E7FF;
    classDef crm fill:#064E3B,stroke:#34D399,stroke-width:1.5px,color:#ECFDF5;

    Start([Khách chọn xe trên Web]):::startend --> View["Xem video 4K & thông số"]:::action
    View --> ClickDeposit["Nhấn ĐẶT CỌC XE NGAY"]:::action
    ClickDeposit --> CheckAuth{"Đã đăng nhập VIP?"}:::decision
    
    CheckAuth -- "Chưa" --> ModalAuth["Hiển thị Form Đăng nhập & Xác thực 2FA OTP"]:::action
    ModalAuth --> AuthSuccess["Xác thực thành công"]:::action
    AuthSuccess --> FetchInventory["Tải danh sách xe có sẵn trong kho"]:::sys
    CheckAuth -- "Đã có tài khoản" --> FetchInventory

    FetchInventory --> ChooseVIN["Khách chọn số khung VIN & Mức cọc 10%"]:::action
    ChooseVIN --> PayMethod["Chọn Napas VietQR hoặc Visa/Mastercard"]:::action
    PayMethod --> TempLock["Hệ thống khóa tạm thời xe trong 15 phút"]:::sys
    TempLock --> RedirectGateway["Chuyển hướng cổng thanh toán"]:::sys

    RedirectGateway --> PayResult{"Giao dịch thanh toán?"}:::decision
    
    PayResult -- "Thất bại / Quá hạn" --> Rollback["Mở lại xe sang IN_STOCK & Ghi log lỗi"]:::sys
    Rollback --> Retry{"Thử lại?"}:::decision
    Retry -- "Có" --> PayMethod
    Retry -- "Không" --> CancelEnd([Hủy bỏ đơn hàng]):::startend

    PayResult -- "Thành công" --> Commit["Cập nhật trạng thái xe: RESERVED"]:::sys
    Commit --> CreateBooking["Lưu bảng bookings: payment_status = SUCCESS"]:::sys
    CreateBooking --> GenReceipt["Xuất biên lai cọc điện tử PDF có QR"]:::sys
    GenReceipt --> PushCRM["Đẩy dữ liệu Lead sang hệ thống Sales CRM"]:::crm
    PushCRM --> NotifyUser["Gửi email & SMS xác nhận kèm file hợp đồng"]:::crm
    NotifyUser --> Finish([Hoàn tất giao dịch đặt cọc]):::startend
```

---

## 5. THIẾT KẾ GIAO DIỆN NGƯỜI DÙNG (UI ARCHITECTURE & SCREEN FLOW)

### 5.1. Mã nguồn Mermaid cho Sơ đồ Luồng Màn Hình (Screen Flow)

```mermaid
graph TD
    classDef home fill:#0B0C10,stroke:#00E5FF,stroke-width:2px,color:#FFFFFF;
    classDef brand fill:#1E293B,stroke:#FF1E44,stroke-width:1.5px,color:#FFFFFF;
    classDef page fill:#1E293B,stroke:#38BDF8,stroke-width:1.5px,color:#FFFFFF;
    classDef auth fill:#1E1B4B,stroke:#F59E0B,stroke-width:1.5px,color:#FFFFFF;

    Home["Trang Chủ Showroom<br>(index.html)"]:::home
    Brands["Danh Mục Thương Hiệu<br>(brands.html)"]:::page
    PorscheBrand["Trang Hãng Porsche<br>(brand_porsche.html)"]:::brand
    BmwBrand["Trang Hãng BMW<br>(brand_bmw.html)"]:::brand
    Fleet["Bộ Sưu Tập Đội Xe<br>(fleet.html)"]:::page
    Detail["Chi Tiết Siêu Xe<br>(detail.html)"]:::home
    Login["Cổng VIP & Đăng Nhập<br>(login.html)"]:::auth
    Signup["Đăng Ký Thành Viên VIP<br>(signup.html)"]:::auth

    Home -->|"Mega Menu Thương Hiệu"| Brands
    Brands -->|"Chọn Porsche"| PorscheBrand
    Brands -->|"Chọn BMW"| BmwBrand
    Home -->|"Khám Phá Đội Xe"| Fleet
    Home -->|"Click Thẻ Xe Nổi Bật"| Detail
    Fleet -->|"Lọc & Chọn Xem Chi Tiết"| Detail
    PorscheBrand -->|"Chọn Mẫu 911 GT3 RS"| Detail
    BmwBrand -->|"Chọn Mẫu AMG GT Coupe"| Detail
    Home -->|"Nút Đăng Nhập"| Login
    Detail -->|"Đặt Cọc & Yêu Cầu Lái Thử"| Login
    Login -->|"Chưa có tài khoản"| Signup
    Signup -->|"Tạo thành công"| Detail
```

---

## 6. KỊCH BẢN THUYẾT TRÌNH TRƯỚC GIẢNG VIÊN (7 - 10 PHÚT)

> [!TIP]
> **Dành cho bạn đại diện nhóm khi lên bục trình bày:**
> Nói rõ ràng, tự tin, mở slide hoặc mở trực tiếp trang [diagrams.html](file:///c:/Users/truon/Downloads/New%20folder%20(6)/diagrams.html) để minh họa trực quan.

* **Lời mở đầu (1 phút)**:
  *"Kính thưa Thầy/Cô và các bạn, hôm nay nhóm em xin đại diện báo cáo kết quả Phân tích và Thiết kế Hệ thống cho dự án **Nền tảng Showroom & Trải nghiệm Xe Hạng Sang CAR:IF**. Dự án tập trung độc quyền vào hai thương hiệu xe thể thao và sang trọng hàng đầu là **Porsche** và **BMW**. Bài báo cáo của nhóm gồm 4 phần chính: Sơ đồ Use Case, Biểu đồ Thực thể ERD, Sơ đồ Hoạt động Activity Diagram và Kiến trúc Giao diện UI."*

* **Phần 1: Use Case Diagram (2 phút)**:
  *"Về mặt người dùng, hệ thống phân định rõ 4 tác nhân chính: Khách vãng lai, Khách VIP, Chuyên viên Sales và Quản trị viên Admin/SOC. Hai Use Case trọng tâm tạo ra giá trị kinh doanh là:
  - **UC09 - Đăng ký Lái thử VIP**: Cho phép khách chọn địa điểm tại Showroom, Giao xe tận nhà hoặc Trải nghiệm đường đua riêng.
  - **UC11 - Đặt cọc giữ xe theo số VIN**: Cho phép khóa số khung xe vật lý độc bản trong kho và thanh toán trực tuyến qua Napas VietQR hoặc thẻ Visa."*

* **Phần 2: Sơ đồ ERD chuẩn 3NF (2 phút)**:
  *"Cơ sở dữ liệu gồm 10 bảng đạt chuẩn hóa 3NF. Điểm mấu chốt là nhóm đã tách biệt bảng `cars` (chứa định nghĩa thông số mẫu xe như 911 GT3 RS hay AMG G 63) và bảng `car_inventory` (chứa từng chiếc xe vật lý cụ thể theo số khung VIN duy nhất, vị trí chi nhánh và trạng thái kho). Thiết kế này giúp loại bỏ dư thừa dữ liệu và ngăn chặn hoàn toàn việc bán trùng xe."*

* **Phần 3: Activity Diagram Swimlanes (1.5 phút)**:
  *"Sơ đồ hoạt động được phân chia theo 4 làn bơi (Khách hàng, Web CAR:IF, Cổng thanh toán và Phòng kinh doanh). Quy trình thể hiện rõ việc khóa tạm thời số VIN 15 phút khi thanh toán. Nếu thanh toán thành công, xe chuyển sang `RESERVED` và xuất biên lai PDF; nếu quá hạn hoặc thất bại, hệ thống tự động hoàn trả xe về kho `IN_STOCK`."*

* **Phần 4: Kiến trúc UI & Trình diễn Live (2 phút)**:
  *"Giao diện web đã được nhóm hiện thực hóa đầy đủ với các công nghệ tiên tiến:
  - Video Cinematic 4K Full-Page trên trang chi tiết xe.
  - Thanh Menu kép bám dính (Unified Sticky Header) không khoảng hở.
  - Cảm biến Neon ScrollSpy tự động phát sáng đèn Neon đỏ Porsche hoặc Neon xanh BMW khi cuộn tới từng tab nội dung.
  Nhóm em xin cảm ơn Thầy/Cô và rất mong nhận được những góp ý quý báu!"*

---

## 7. CÂU HỎI PHẢN BIỆN THƯỜNG GẶP CỦA GIẢNG VIÊN & HƯỚNG TRẢ LỜI

**Câu hỏi 1: Tại sao hệ thống lại tách bảng `cars` và `car_inventory` riêng biệt?**
* **Trả lời**: Bảng `cars` chỉ đại diện cho thông số lý thuyết chung của một dòng sản phẩm (động cơ, mã lực, số chỗ ngồi, ảnh đại diện). Trong khi đó, trong kinh doanh xe sang, mỗi chiếc xe thực tế nhập về sẽ có số khung VIN duy nhất, màu sơn ngoại thất/nội thất riêng biệt và nằm ở một chi nhánh cụ thể (Hà Nội, TP.HCM hoặc Đà Nẵng). Việc tách riêng đảm bảo chuẩn 3NF, không lặp lại thông số kỹ thuật và cho phép hệ thống bán xe theo đúng chiếc xe thực có trong kho.

**Câu hỏi 2: Làm sao hệ thống đảm bảo 2 khách hàng không thể cùng đặt cọc mua 1 chiếc xe cùng một lúc?**
* **Trả lời**: Trong quy trình Activity Diagram (UC11), ngay khi khách hàng nhấn nút tiến hành thanh toán, hệ thống sẽ thực hiện khóa lạc quan/bi quan (Optimistic/Pessimistic Locking) trong CSDL và cập nhật trạng thái tạm thời cho số VIN đó trong 15 phút. Trong thời gian này, khách hàng khác sẽ thấy xe đang được giữ chỗ. Nếu giao dịch hoàn tất thành công, trạng thái chuyển hẳn sang `RESERVED`. Nếu sau 15 phút khách không thanh toán, hệ thống mở khóa lại cho khách khác.

**Câu hỏi 3: Biểu đồ Use Case có thể hiện mối quan hệ kế thừa và include/extend không?**
* **Trả lời**: Dạ có, Khách hàng VIP kế thừa từ Khách vãng lai (`VIP -|> Guest`). Use case Đặt cọc `<<include>>` Xử lý thanh toán và `<<include>>` Xuất biên lai điện tử. Use case Đặt cọc được mở rộng bởi `<<extend>>` Áp dụng Voucher ưu đãi.

---
*Tài liệu được hoàn thiện và xác thực 100% khớp với cấu trúc Database và Frontend của đồ án CAR:IF.*
