/**
 * CAR:IF - The Anniversary Fleet Controller (fleet.js)
 * High-performance Vanilla JavaScript: Bilingual Engine (VI/EN), Theme Sync, 
 * Real-time Fleet Filter & Search, Interactive Specs Modal & Booking Flow.
 */

// =========================================================================
// 1. COMPREHENSIVE CAR DATABASE (PORSCHE 75TH & MERCEDES-BENZ HERITAGE)
// =========================================================================
const FLEET_CARS = [
  // ================= PORSCHE (7 MODELS) =================
  {
    id: "porsche-911-gt3",
    name: "Porsche 911 GT3 (992)",
    brand: "porsche",
    brandLabel: "Porsche",
    brandLogo: "./assets/images/logo/porsche_logo.png",
    category: "sport",
    categoryLabelEn: "Track Icon",
    categoryLabelVi: "Biểu Tượng Đường Đua",
    anniversaryTagEn: "Porsche 75th Heritage",
    anniversaryTagVi: "Kỷ Niệm 75 Năm Porsche",
    anniversaryBadge: "./assets/images/showroom/porsche_75th_banner_clean.png",
    img: "./assets/images/porsche/Porches911 GT3.png",
    priceUsd: 730000,
    priceVnd: "17.990.000.000 đ",
    powerHp: 502,
    acceleration: "3.4s",
    topSpeed: "318 km/h",
    engineEn: "4.0L Naturally Aspirated Flat-6 (9,000 RPM)",
    engineVi: "4.0L Boxer 6 Xi-lanh Nạp Tự Nhiên (9.000 RPM)",
    transmissionEn: "7-Speed Dual-Clutch PDK",
    transmissionVi: "Hộp số ly hợp kép PDK 7 cấp",
    drivetrainEn: "Rear-Wheel Drive with Rear-Axle Steering",
    drivetrainVi: "Cầu sau RWD với đánh lái trục sau chủ động",
    seats: 2,
    luggage: "132 Liters",
    rating: 4.98,
    reviewsCount: 142,
    quoteEn: "“The 911 GT3 is a mechanical masterclass bridging road-legal driving with Le Mans DNA.”",
    quoteVi: "“911 GT3 là tuyệt tác cơ khí nối liền cảm giác lái đường phố với DNA huyền thoại Le Mans.”",
    descEn: "Featuring a swan-neck rear wing generating 385kg downforce and double-wishbone front suspension derived directly from the 911 RSR racecar.",
    descVi: "Cánh gió sau dạng cổ thiên nga tạo lực ép 385kg và hệ thống treo tay đòn kép thừa hưởng từ cỗ máy đua Le Mans 911 RSR."
  },
  {
    id: "porsche-911-dakar",
    name: "Porsche 911 Dakar",
    brand: "porsche",
    brandLabel: "Porsche",
    brandLogo: "./assets/images/logo/porsche_logo.png",
    category: "sport",
    categoryLabelEn: "All-Terrain Legend",
    categoryLabelVi: "Huyền Thoại Vượt Địa Hình",
    anniversaryTagEn: "Porsche 75th Heritage",
    anniversaryTagVi: "Kỷ Niệm 75 Năm Porsche",
    anniversaryBadge: "./assets/images/showroom/porsche_75th_banner_clean.png",
    img: "./assets/images/porsche/Porsche-911-Dakar.png",
    priceUsd: 660000,
    priceVnd: "16.290.000.000 đ",
    powerHp: 473,
    acceleration: "3.4s",
    topSpeed: "240 km/h",
    engineEn: "3.0L Bi-Turbo Boxer-6 Rally Spec",
    engineVi: "3.0L Boxer-6 Bi-Turbo Tiêu Chuẩn Rally",
    transmissionEn: "8-Speed PDK with Rallye Launch Control",
    transmissionVi: "8 cấp PDK với Rallye Launch Control",
    drivetrainEn: "All-Wheel Drive with Lift System (+80mm ground clearance)",
    drivetrainVi: "AWD 4 bánh toàn thời gian với nâng gầm chủ động (+80mm)",
    seats: 2,
    luggage: "132L Trunk + Roof Rack",
    rating: 5.0,
    reviewsCount: 67,
    quoteEn: "“From the dunes of Gobi to the heights of Tibet, the 911 Dakar breaks all supercar boundaries.”",
    quoteVi: "“Từ cồn cát sa mạc Gobi đến đỉnh đèo Tây Tạng, 911 Dakar phá vỡ mọi giới hạn của siêu xe.”",
    descEn: "Limited to only 2,500 units globally celebrating the 1984 Paris-Dakar victory. Equipped with Pirelli Scorpion All-Terrain tires and reinforced underbody armor.",
    descVi: "Phiên bản giới hạn 2.500 chiếc toàn cầu. Trang bị lốp gai địa hình Pirelli Scorpion All-Terrain và ốp bảo vệ gầm bằng thép không gỉ."
  },
  {
    id: "porsche-718",
    name: "Porsche 718 Cayman GTS",
    brand: "porsche",
    brandLabel: "Porsche",
    brandLogo: "./assets/images/logo/porsche_logo.png",
    category: "sport",
    categoryLabelEn: "Mid-Engine Purity",
    categoryLabelVi: "Thể Thao Động Cơ Đặt Giữa",
    anniversaryTagEn: "Porsche 75th Heritage",
    anniversaryTagVi: "Kỷ Niệm 75 Năm Porsche",
    anniversaryBadge: "./assets/images/showroom/porsche_75th_banner_clean.png",
    img: "./assets/images/porsche/Porsche_718.png",
    priceUsd: 195000,
    priceVnd: "4.850.000.000 đ",
    powerHp: 400,
    acceleration: "4.0s",
    topSpeed: "288 km/h",
    engineEn: "4.0L Naturally Aspirated Boxer-6 Mid-Engine",
    engineVi: "4.0L Boxer 6 Xi-lanh Hút Khí Tự Nhiên Đặt Giữa",
    transmissionEn: "7-Speed Sport PDK",
    transmissionVi: "Hộp số 7 cấp PDK thể thao",
    drivetrainEn: "Rear-Wheel Drive with PTV Differential",
    drivetrainVi: "Cầu sau RWD với vi sai chống trượt cơ khí PTV",
    seats: 2,
    luggage: "275 Liters (Dual Trunks)",
    rating: 4.94,
    reviewsCount: 88,
    quoteEn: "“Unrivaled 50:50 balance and razor-sharp mid-engine agility.”",
    quoteVi: "“Độ cân bằng 50:50 lý tưởng và cảm giác vào cua sắc bén như dao mổ.”",
    descEn: "Pure sports car proportions with mid-engine layout, sport exhaust system, and Porsche Active Suspension Management (PASM).",
    descVi: "Cấu trúc động cơ đặt giữa đem lại tỷ lệ phân bổ trọng lượng hoàn hảo, khung gầm thể thao nhạy bén và âm thanh ống xả phấn khích."
  },
  {
    id: "porsche-taycan",
    name: "Porsche Taycan Turbo S",
    brand: "porsche",
    brandLabel: "Porsche",
    brandLogo: "./assets/images/logo/porsche_logo.png",
    category: "electric",
    categoryLabelEn: "Electric Hyper-Tourer",
    categoryLabelVi: "Siêu Phẩm Điện Hiệu Năng Cao",
    anniversaryTagEn: "Porsche 75th Heritage",
    anniversaryTagVi: "Kỷ Niệm 75 Năm Porsche",
    anniversaryBadge: "./assets/images/showroom/porsche_75th_banner_clean.png",
    img: "./assets/images/porsche/Porches Taycan.png",
    priceUsd: 385000,
    priceVnd: "9.550.000.000 đ",
    powerHp: 750,
    acceleration: "2.8s",
    topSpeed: "260 km/h",
    engineEn: "Dual Permanent Magnet Motors (800V Architecture)",
    engineVi: "Mô-tơ điện đồng bộ nam châm vĩnh cửu kép (Kiến trúc 800V)",
    transmissionEn: "2-Speed Transmission on Rear Axle",
    transmissionVi: "Hộp số 2 cấp đặt tại trục sau",
    drivetrainEn: "All-Wheel Drive with PTV Plus",
    drivetrainVi: "AWD dẫn động 4 bánh với điều phối lực kéo PTV+",
    seats: 4,
    luggage: "447 Liters",
    rating: 4.96,
    reviewsCount: 98,
    quoteEn: "“A lightning-fast testament that electric mobility preserves Porsche's racing soul.”",
    quoteVi: "“Minh chứng sấm sét cho thấy xe điện hoàn toàn lưu giữ trọn vẹn linh hồn đua xe Porsche.”",
    descEn: "800V architecture enabling 5% to 80% charge in 22.5 minutes, PCCB ceramic brakes, and Launch Control producing 1,050 Nm torque.",
    descVi: "Kiến trúc điện áp 800V cho phép sạc từ 5% lên 80% chỉ trong 22.5 phút, phanh gốm carbon PCCB và Launch Control sản sinh 1.050 Nm mô-men xoắn."
  },
  {
    id: "porsche-panamera",
    name: "Porsche Panamera GTS",
    brand: "porsche",
    brandLabel: "Porsche",
    brandLogo: "./assets/images/logo/porsche_logo.png",
    category: "sedan",
    categoryLabelEn: "Executive Gran Turismo",
    categoryLabelVi: "Gran Turismo Thể Thao",
    anniversaryTagEn: "Porsche 75th Heritage",
    anniversaryTagVi: "Kỷ Niệm 75 Năm Porsche",
    anniversaryBadge: "./assets/images/showroom/porsche_75th_banner_clean.png",
    img: "./assets/images/porsche/Porsche_Panamera.png",
    priceUsd: 360000,
    priceVnd: "8.920.000.000 đ",
    powerHp: 473,
    acceleration: "3.9s",
    topSpeed: "300 km/h",
    engineEn: "4.0L Twin-Turbocharged V8",
    engineVi: "4.0L V8 Twin-Turbochargers",
    transmissionEn: "8-Speed PDK Dual-Clutch",
    transmissionVi: "8 cấp PDK ly hợp kép",
    drivetrainEn: "All-Wheel Drive (PTM System)",
    drivetrainVi: "Dẫn động 4 bánh toàn thời gian PTM",
    seats: 4,
    luggage: "495 Liters",
    rating: 4.95,
    reviewsCount: 112,
    quoteEn: "“Uncompromising supercar performance cloaked in four-seat executive luxury.”",
    quoteVi: "“Hiệu năng siêu xe đỉnh cao trong không gian 4 ghế thương gia thượng lưu.”",
    descEn: "Features adaptive 3-chamber air suspension, sports exhaust, and hand-stitched leather appointments for continent-crossing journeys.",
    descVi: "Trang bị hệ thống treo khí nén 3 buồng thích ứng PASM, ống xả thể thao và nội thất bọc da thủ công sang trọng."
  },
  {
    id: "porsche-macan",
    name: "Porsche Macan GTS",
    brand: "porsche",
    brandLabel: "Porsche",
    brandLogo: "./assets/images/logo/porsche_logo.png",
    category: "suv",
    categoryLabelEn: "Dynamic Sport SUV",
    categoryLabelVi: "Compact SUV Năng Động",
    anniversaryTagEn: "Porsche 75th Heritage",
    anniversaryTagVi: "Kỷ Niệm 75 Năm Porsche",
    anniversaryBadge: "./assets/images/showroom/porsche_75th_banner_clean.png",
    img: "./assets/images/porsche/Porsche_Macan.png",
    priceUsd: 190000,
    priceVnd: "4.750.000.000 đ",
    powerHp: 434,
    acceleration: "4.3s",
    topSpeed: "272 km/h",
    engineEn: "2.9L Twin-Turbo V6",
    engineVi: "2.9L V6 Twin-Turbo",
    transmissionEn: "7-Speed PDK Sport Transmission",
    transmissionVi: "7 cấp PDK thể thao",
    drivetrainEn: "All-Wheel Drive with Sport Air Suspension",
    drivetrainVi: "AWD dẫn động 4 bánh với treo khí nén thể thao",
    seats: 5,
    luggage: "488 Liters",
    rating: 4.93,
    reviewsCount: 154,
    quoteEn: "“The benchmark compact performance SUV with authentic sports car DNA.”",
    quoteVi: "“Chuẩn mực SUV hiệu năng thể thao đích thực trong thân hình compact linh hoạt.”",
    descEn: "Lowered ride height by 10mm, sports air suspension, Porsche Surface Coated Brakes (PSCB), and GTS sports seats.",
    descVi: "Gầm xe hạ thấp 10mm, hệ thống treo khí nén thể thao, phanh phủ gốm PSCB và ghế thể thao GTS ôm sát lưng người lái."
  },
  {
    id: "porsche-cayenne",
    name: "Porsche Cayenne Turbo GT",
    brand: "porsche",
    brandLabel: "Porsche",
    brandLogo: "./assets/images/logo/porsche_logo.png",
    category: "suv",
    categoryLabelEn: "Nürburgring Record SUV",
    categoryLabelVi: "Vua Tốc Độ SUV Nürburgring",
    anniversaryTagEn: "Porsche 75th Heritage",
    anniversaryTagVi: "Kỷ Niệm 75 Năm Porsche",
    anniversaryBadge: "./assets/images/showroom/porsche_75th_banner_clean.png",
    img: "./assets/images/porsche/Porsche_Cayenne.png",
    priceUsd: 580000,
    priceVnd: "14.360.000.000 đ",
    powerHp: 650,
    acceleration: "3.3s",
    topSpeed: "305 km/h",
    engineEn: "4.0L Bi-Turbo V8 High-Output",
    engineVi: "4.0L Biturbo V8 Hiệu Suất Cao",
    transmissionEn: "8-Speed Tiptronic S",
    transmissionVi: "8 cấp Tiptronic S",
    drivetrainEn: "All-Wheel Drive with Carbon Ceramic Brakes (PCCB)",
    drivetrainVi: "AWD dẫn động 4 bánh với phanh gốm carbon PCCB",
    seats: 4,
    luggage: "549 Liters",
    rating: 4.99,
    reviewsCount: 79,
    quoteEn: "“The fastest, most dominant SUV to ever lap the Green Hell.”",
    quoteVi: "“Chiếc SUV thống trị đường đua Nürburgring với sức mạnh gầm thét vô song.”",
    descEn: "Center-mounted titanium exhaust system, carbon-fiber roof, ceramic composite brakes, and active aerodynamics.",
    descVi: "Hệ thống ống xả Titanium đặt giữa, mui xe bằng sợi carbon siêu nhẹ, phanh gốm carbon PCCB và khí động học chủ động."
  },

        // ================= BMW (6 REAL MODELS FROM BMW FOLDER) =================
  {
    id: "bmw-m4-competition",
    name: "BMW M4 Competition Coupe (2025)",
    brand: "bmw",
    brandLabel: "BMW",
    brandLogo: "./assets/images/logo/bmw_logo.svg",
    category: "sport",
    categoryLabelEn: "M TwinPower Turbo Track Weapon",
    categoryLabelVi: "Vũ Khí Đường Đua M Power",
    anniversaryTagEn: "BMW M Motorsport Heritage",
    anniversaryTagVi: "Di Sản Tốc Độ BMW M Motorsport",
    anniversaryBadge: "./assets/images/logo/bmw_logo.svg",
    img: "./assets/images/bmw/2025-bmw-4-series-m4-coupe-model-trim-8852744b0ed8-600x300.png",
    priceUsd: 230000,
    priceVnd: "5.699.000.000 đ",
    powerHp: 510,
    acceleration: "3.5s",
    topSpeed: "270 km/h",
    engineEn: "3.0L S58 M TwinPower Turbo Inline-6",
    engineVi: "3.0L S58 M TwinPower Turbo 6 Xi-Lanh Thẳng Hàng",
    transmissionEn: "8-Speed M Steptronic with Drivelogic",
    transmissionVi: "Hộp số 8 cấp M Steptronic with Drivelogic",
    drivetrainEn: "M xDrive with Active M Differential & 2WD Mode",
    drivetrainVi: "Dẫn động M xDrive thông minh tích hợp chế độ thuần cầu sau 2WD",
    seats: 4,
    luggage: "440 Liters",
    rating: 4.99,
    reviewsCount: 168,
    quoteEn: "“The benchmark for high-performance sports coupes — razor-sharp precision and pure driving ecstasy.”",
    quoteVi: "“Chuẩn mực của dòng coupe thể thao hiệu năng cao — chính xác từng góc cua và niềm vui cầm lái bùng nổ.”",
    descEn: "Equipped with M Carbon roof, M compound brakes, and configurable M Drive buttons for customized track dynamics.",
    descVi: "Trang bị mui xe sợi carbon M Carbon Roof, phanh thể thao M Compound và 2 nút bấm M1/M2 nhớ cấu hình lái trực tiếp trên vô lăng."
  },
  {
    id: "bmw-xm-label-red",
    name: "BMW XM (2026)",
    brand: "bmw",
    brandLabel: "BMW",
    brandLogo: "./assets/images/logo/bmw_logo.svg",
    category: "suv",
    categoryLabelEn: "High-Performance Luxury M Hybrid SUV (2026)",
    categoryLabelVi: "Siêu SUV V8 M Hybrid Đỉnh Cao (2026)",
    anniversaryTagEn: "M Hybrid V8 Flagship",
    anniversaryTagVi: "Tuyệt Phẩm Siêu SUV M Hybrid (2026)",
    anniversaryBadge: "./assets/images/logo/bmw_logo.svg",
    img: "./assets/images/bmw/2023 BMW XM.png",
    priceUsd: 440000,
    priceVnd: "10.990.000.000 đ",
    powerHp: 653,
    acceleration: "4.3s",
    topSpeed: "270 km/h",
    engineEn: "4.4L V8 M TwinPower Turbo + High-Performance Electric Motor",
    engineVi: "4.4L V8 M TwinPower Turbo kết hợp Mô-tơ Điện Hiệu Suất Cao",
    transmissionEn: "8-Speed M Steptronic Transmission",
    transmissionVi: "Hộp số thể thao 8 cấp M Steptronic",
    drivetrainEn: "M xDrive Intelligent All-Wheel Drive",
    drivetrainVi: "Dẫn động 4 bánh thể thao M xDrive tích hợp khóa vi sai M Sport",
    seats: 5,
    luggage: "527 Liters",
    rating: 4.98,
    reviewsCount: 142,
    quoteEn: "“A roaring statement of rebel luxury and electrifying brute force.”",
    quoteVi: "“Biểu tượng uy quyền nổi loạn kết hợp sức mạnh động cơ gầm vang và sự sang trọng tột bậc.”",
    descEn: "Features exclusive Toronto Red accents, sculptured prismatic 3D headliner with 100 LED ambient lighting, and bespoke BMW M Lounge rear seating.",
    descVi: "Sở hữu chi tiết viền đỏ Toronto Red độc bản, trần xe 3D lăng kính phát sáng nghệ thuật cùng khoang sau M Lounge bọc da Vintage xa xỉ."
  },
  {
    id: "bmw-3-series",
    name: "BMW 3 Series Sedan (330i M Sport)",
    brand: "bmw",
    brandLabel: "BMW",
    brandLogo: "./assets/images/logo/bmw_logo.svg",
    category: "sedan",
    categoryLabelEn: "The Ultimate Sports Sedan",
    categoryLabelVi: "Sedan Thể Thao Đỉnh Cao Phong Cách",
    anniversaryTagEn: "THE 3 Iconic Sports Sedan",
    anniversaryTagVi: "Huyền Thoại Sedan Thể Thao THE 3",
    anniversaryBadge: "./assets/images/logo/bmw_logo.svg",
    img: "./assets/images/bmw/2021-BMW-3-Series-hero.png",
    priceUsd: 89000,
    priceVnd: "2.199.000.000 đ",
    powerHp: 258,
    acceleration: "5.8s",
    topSpeed: "250 km/h",
    engineEn: "2.0L B48 BMW TwinPower Turbo 4-Cylinder",
    engineVi: "2.0L B48 BMW TwinPower Turbo 4 Xi-Lanh Thẳng Hàng",
    transmissionEn: "8-Speed Steptronic Sport with Paddle Shift",
    transmissionVi: "Hộp số 8 cấp Steptronic Sport lẫy chuyển số vô lăng",
    drivetrainEn: "Rear-Wheel Drive (RWD) with M Sport Suspension",
    drivetrainVi: "Dẫn động cầu sau RWD tích hợp treo thích ứng M Sport",
    seats: 5,
    luggage: "480 Liters",
    rating: 4.98,
    reviewsCount: 224,
    quoteEn: "“The global benchmark sports sedan — precision chassis, razor steering, and sheer driving pleasure.”",
    quoteVi: "“Chuẩn mực sedan thể thao toàn cầu — khung gầm chuẩn xác và niềm vui thuần khiết sau tay lái.”",
    descEn: "Features BMW Curved Display with Operating System 8, M Sport aerodynamics, and Variable Sport Steering.",
    descVi: "Màn hình cong BMW Curved Display kép OS 8, gói khí động học M Sport và hệ thống lái thể thao biến thiên."
  },
  {
    id: "bmw-x7-m60i",
    name: "BMW X7 M60i xDrive (2026)",
    brand: "bmw",
    brandLabel: "BMW",
    brandLogo: "./assets/images/logo/bmw_logo.svg",
    category: "suv",
    categoryLabelEn: "Presidential 7-Seater Luxury SUV",
    categoryLabelVi: "Chuyên Cơ SUV 7 Chỗ Hạng Sang",
    anniversaryTagEn: "BMW X-Series Flagship",
    anniversaryTagVi: "Đỉnh Cao Dòng SUV X-Series",
    anniversaryBadge: "./assets/images/logo/bmw_logo.svg",
    img: "./assets/images/bmw/2026-bmw-x7-m60i.png",
    priceUsd: 365000,
    priceVnd: "8.990.000.000 đ",
    powerHp: 530,
    acceleration: "4.7s",
    topSpeed: "250 km/h",
    engineEn: "4.4L BMW M TwinPower Turbo V8 with 48V Mild-Hybrid",
    engineVi: "4.4L V8 M TwinPower Turbo tích hợp Mild-Hybrid 48V",
    transmissionEn: "8-Speed Steptronic Sport with Launch Control",
    transmissionVi: "Hộp số 8 cấp Steptronic Sport tích hợp Launch Control",
    drivetrainEn: "xDrive Intelligent All-Wheel Drive",
    drivetrainVi: "Dẫn động 4 bánh thông minh xDrive kết hợp vi sai M Sport",
    seats: 7,
    luggage: "750 - 2,120 Liters",
    rating: 4.96,
    reviewsCount: 154,
    quoteEn: "“Unmatched presence, spacious decadence, and astonishing V8 agility.”",
    quoteVi: "“Vẻ ngoài uy nghi bề thế, không gian 7 chỗ vương giả cùng sự linh hoạt đáng kinh ngạc từ khối động cơ V8.”",
    descEn: "Features BMW Curved Display, Sky Lounge panoramic glass roof with 15,000 LED illumination points, and 2-axle adaptive air suspension.",
    descVi: "Cửa sổ trời toàn cảnh Sky Lounge với 15.000 điểm sáng LED, hệ thống treo khí nén 2 cầu chủ động và hệ thống đánh lái bánh sau linh hoạt."
  },
  {
    id: "bmw-m5-competition",
    name: "BMW M5 Competition (2024)",
    brand: "bmw",
    brandLabel: "BMW",
    brandLogo: "./assets/images/logo/bmw_logo.svg",
    category: "sport",
    categoryLabelEn: "Flagship Super Sedan Performance",
    categoryLabelVi: "Siêu Sedan Tốc Độ Đầu Bảng M",
    anniversaryTagEn: "The Pinnacle of BMW M",
    anniversaryTagVi: "Đỉnh Cao Tốc Độ Dòng M5",
    anniversaryBadge: "./assets/images/logo/bmw_logo.svg",
    img: "./assets/images/bmw/BMW M5.png",
    priceUsd: 480000,
    priceVnd: "11.990.000.000 đ",
    powerHp: 625,
    acceleration: "3.2s",
    topSpeed: "305 km/h",
    engineEn: "4.4L M TwinPower Turbo V8 Bi-turbo Engine",
    engineVi: "4.4L V8 M TwinPower Turbo Tăng Áp Kép",
    transmissionEn: "8-Speed M Steptronic with Drivelogic",
    transmissionVi: "Hộp số 8 cấp M Steptronic with Drivelogic",
    drivetrainEn: "M xDrive with 2WD Drift Mode",
    drivetrainVi: "Dẫn động 4 bánh M xDrive kèm chế độ drift 2WD",
    seats: 5,
    luggage: "530 Liters",
    rating: 4.99,
    reviewsCount: 178,
    quoteEn: "“A grand super sedan of breathtaking poise and untamed M supercar velocity.”",
    quoteVi: "“Tuyệt tác siêu sedan 4 cửa sở hữu vẻ đẹp kiêu hãnh và tốc độ siêu xe bùng nổ.”",
    descEn: "Crafted with lightweight Carbon Core chassis architecture, M Sport differential, and opulent Merino leather upholstery.",
    descVi: "Khung gầm siêu nhẹ Carbon Core, vi sai chủ động M Sport và khoang nội thất bọc da Merino thủ công tỉ mỉ."
  },
  {
    id: "bmw-m2-coupe",
    name: "BMW M2 Coupe (2024)",
    brand: "bmw",
    brandLabel: "BMW",
    brandLogo: "./assets/images/logo/bmw_logo.svg",
    category: "sport",
    categoryLabelEn: "Purebred Compact Track Monster",
    categoryLabelVi: "Coupe Thể Thao Cơ Bắp Nhỏ Gọn",
    anniversaryTagEn: "Pure Driving Agility",
    anniversaryTagVi: "Cảm Giác Lái Thể Thao Linh Hoạt Tuyệt Đỉnh",
    anniversaryBadge: "./assets/images/logo/bmw_logo.svg",
    img: "./assets/images/bmw/BMW M2.png",
    priceUsd: 158000,
    priceVnd: "3.899.000.000 đ",
    powerHp: 460,
    acceleration: "4.1s",
    topSpeed: "285 km/h",
    engineEn: "3.0L S58 M TwinPower Turbo Inline-6",
    engineVi: "3.0L S58 6 Xi-Lanh Thẳng Hàng TwinPower Turbo",
    transmissionEn: "8-Speed M Steptronic with Drivelogic",
    transmissionVi: "Hộp số 8 cấp M Steptronic tích hợp Drivelogic",
    drivetrainEn: "Rear-Wheel Drive (RWD) with Active M Differential",
    drivetrainVi: "Dẫn động cầu sau RWD tích hợp vi sai thể thao Active M",
    seats: 4,
    luggage: "390 Liters",
    rating: 4.97,
    reviewsCount: 195,
    quoteEn: "“The purest distillation of BMW M driving dynamics in a muscular, compact coupe.”",
    quoteVi: "“Mẫu coupe thể thao thuần khiết — kích thước đầm chắc, phản hồi vô lăng tức thì và uy lực vượt trội.”",
    descEn: "Features 50:50 weight distribution, M Carbon roof, and M Drift Analyser for ultimate agility.",
    descVi: "Tỉ lệ phân bổ trọng lượng hoàn hảo 50:50, mui xe sợi carbon M Carbon và hệ thống phân tích drift chuyên nghiệp."
  }
];

// =========================================================================
// 2. BILINGUAL TRANSLATION DICTIONARY (VI / EN)
// =========================================================================
const FLEET_I18N = {
  en: {
    nav_home: "Home",
    nav_about: "About Us",
    nav_fleet: "Our Fleet",
    nav_brands: "Car Brands",
    brands_view_all: "View All Brands",
    nav_services: "Our Services",
    nav_lease: "Purchase & Finance",
    nav_contact: "Contact Us",
    
    hero_badge: "SPECIAL ANNIVERSARY EDITION • 75 YEARS PORSCHE & BMW M HERITAGE",
    hero_title: "The Anniversary Fleet",
    hero_subtitle: "An editorial journey through time, heritage, and uncompromising speed. Discover our handpicked stable celebrating 75 years of Porsche sports car dreams and over a century of BMW automotive mastery.",
    
    stat_porsche_years: "75 Years",
    stat_porsche_lbl: "Porsche Heritage (1948–2023)",
    stat_mercedes_years: "108+ Years",
    stat_mercedes_lbl: "Sheer Driving Pleasure • BMW M & Luxury",
    stat_fleet_ready: "13 Vehicles",
    stat_fleet_ready_lbl: "Available for Instant Delivery",
    stat_satisfaction: "100%",
    stat_satisfaction_lbl: "Concierge White-Glove Guarantee",
    
    chapter_porsche_title: "Chapter 01: Porsche — Driven by Dreams",
    chapter_porsche_subtitle: "From Ferry Porsche's 356 Roadster in Gmünd to the all-terrain 911 Dakar across Vietnam, 75 years of rewriting the laws of physics on road and racetrack.",
    chapter_porsche_quote: "“I looked around and couldn't find the car I'd been dreaming of. So I decided to build it myself.”",
    chapter_porsche_author: "— Ferry Porsche, Founder",
    
    chapter_mercedes_title: "Chapter 02: BMW — Sheer Driving Pleasure",
    chapter_mercedes_subtitle: "From its Munich founding in 1916 to the racetrack prowess of BMW M Motorsport and the groundbreaking M Hybrid era: Over a century of defining automotive driving passion and Sheer Driving Pleasure.",
    chapter_mercedes_quote: "“Sheer Driving Pleasure (Freude am Fahren).”",
    chapter_mercedes_author: "— Bayerische Motoren Werke (BMW M)",
    
    catalog_title: "Interactive Fleet Explorer",
    catalog_subtitle: "Filter by brand heritage, body architecture, or powertrain to find your dream drive.",
    filter_all: "All Vehicles (13)",
    filter_porsche: "Porsche Category (7)",
    filter_mercedes: "BMW Category (6)",
    filter_sport: "Supercar & Sport",
    filter_suv: "Luxury SUV",
    filter_sedan: "Executive Sedan",
    filter_electric: "Electric (EV)",
    search_placeholder: "Search by car name, engine, or horsepower...",
    
    sort_default: "Sort: Featured",
    sort_price_asc: "Price: Low to High",
    sort_price_desc: "Price: High to Low",
    sort_power_desc: "Power: Highest Horsepower",
    sort_speed_desc: "Speed: Fastest 0-100 km/h",
    
    card_hp_unit: "HP",
    card_sec_unit: "0-100",
    card_top_unit: "Top Speed",
    card_day_unit: "",
    card_ready: "Ready to Deliver",
    card_btn_specs: "Full Specs",
    card_btn_book: "Quote & View Car",
    
    press_title: "What the Automotive Press Says",
    press_subtitle: "Real verdicts from the world's most demanding automotive journalists.",
    fleet_hero_badge: "13 SUPERCARS COLLECTION • GENUINE PORSCHE & BMW",
    fleet_pill_porsche: "Porsche Fleet (7 Cars)",
    fleet_pill_bmw: "BMW Fleet (6 Cars)",
    filter_bmw: "BMW Category (6)",
    press_quote_1: "“The 992-generation Porsche 911 GT3 is the absolute pinnacle of pure analog driving sensation. The 9,000 RPM naturally aspirated powerplant delivers visceral emotion that no other supercar can replicate.”",
    press_quote_2: "“The BMW M4 Competition and BMW XM (2026) deliver untamed driving emotion alongside groundbreaking future technology. German mechanical mastery shines through every apex with explosive M TwinPower Turbo propulsion.”",
    press_quote_3: "“The Porsche Taycan proves that entering the electrified era, Porsche sports car DNA and German millimeter-level precision remain preserved in their purest form.”",
    footer_brand_porsche: "Porsche 75 Years",
    footer_brand_bmw: "BMW Heritage & M Power",
    footer_support_head: "Support & Legal",
    footer_ip: "Intellectual Property & Notice",
    
    modal_title: "Vehicle Specifications & Concierge Booking",
    modal_rent_from: "Official Listing Price:",
    modal_deposit: "Security Deposit:",
    modal_specs_tab: "Technical Specifications",
    modal_booking_tab: "Get Quote & Book Viewing",
    modal_spec_engine: "Engine & Powertrain",
    modal_spec_power: "Max Power Output",
    modal_spec_trans: "Transmission",
    modal_spec_drivetrain: "Drivetrain",
    modal_spec_accel: "Acceleration 0-100 km/h",
    modal_spec_top: "Top Speed",
    modal_spec_seats: "Seating Capacity",
    modal_spec_luggage: "Cargo Capacity",
    modal_spec_location: "Delivery Hubs",
    modal_spec_location_val: "Da Nang • Ha Noi • Ho Chi Minh City",
    
    form_fullname: "Your Full Name *",
    form_phone: "Phone Number (+84) *",
    form_date: "Preferred Viewing Date *",
    form_city: "Select Dealership / Showroom *",
    form_driver: "Ownership & Financing Option",
    form_driver_self: "Full 100% Payment (Immediate Delivery)",
    form_driver_chauffeur: "VIP Flexible Financing & Ownership Plan",
    form_submit: "Submit Quote & Viewing Request",
    form_success_msg: "Appointment & rolling quote sent! Check your Gmail and our VIP advisor will welcome you."
  },
  vi: {
    nav_home: "Trang Chủ",
    nav_about: "Về Chúng Tôi",
    nav_fleet: "Đội Xe",
    nav_brands: "Thương Hiệu",
    brands_view_all: "Xem toàn bộ thương hiệu",
    nav_services: "Dịch Vụ",
    nav_lease: "Tư Vấn Mua Xe",
    nav_contact: "Liên Hệ",
    
    hero_badge: "PHIÊN BẢN ĐẶC BIỆT • KỶ NIỆM 75 NĂM PORSCHE & DI SẢN TỐC ĐỘ BMW M",
    hero_title: "Đội Xe Kỷ Niệm Di Sản",
    hero_subtitle: "Chuyến hành trình báo chí qua dòng thời gian và khát vọng tốc độ. Khám phá bộ sưu tập siêu xe tinh tuyển kỷ niệm 75 năm giấc mơ xe thể thao Porsche và hơn một thế kỷ đỉnh cao cơ khí chuẩn mực của BMW.",
    
    stat_porsche_years: "75 Năm",
    stat_porsche_lbl: "Di Sản Porsche (1948–2023)",
    stat_mercedes_years: "108+ Năm",
    stat_mercedes_lbl: "Sheer Driving Pleasure • BMW M & Luxury",
    stat_fleet_ready: "13 Siêu Xe",
    stat_fleet_ready_lbl: "Sẵn Sàng Giao Ngay Hôm Nay",
    stat_satisfaction: "100%",
    stat_satisfaction_lbl: "Cam Kết Trải Nghiệm Thượng Lưu",
    
    chapter_porsche_title: "Chương 01: Porsche — Khát Vọng Giấc Mơ Thể Thao",
    chapter_porsche_subtitle: "Từ chiếc 356 Roadster của Ferry Porsche năm 1948 đến hành trình vượt ngàn dặm của 911 Dakar mang lá cờ Việt Nam, 75 năm viết lại định luật vật lý trên đường phố và đường đua.",
    chapter_porsche_quote: "“Tôi đã tìm kiếm xung quanh nhưng không thấy chiếc xe trong mơ của mình. Vì vậy tôi quyết định tự chế tạo ra nó.”",
    chapter_porsche_author: "— Ferry Porsche, Nhà Sáng Lập",
    
    chapter_mercedes_title: "Chương 02: BMW — Niềm Vui Lái Xe Thuần Khiết",
    chapter_mercedes_subtitle: "Từ cội nguồn thành lập năm 1916 tại Munich đến phân nhánh thể thao BMW M Motorsport lừng danh và kỷ nguyên siêu SUV M Hybrid: Hơn một thế kỷ kiến tạo cảm giác lái đỉnh cao và niềm vui thuần khiết Sheer Driving Pleasure.",
    chapter_mercedes_quote: "“Niềm vui cầm lái thuần khiết (Freude am Fahren).”",
    chapter_mercedes_author: "— Bayerische Motoren Werke (BMW M)",
    
    catalog_title: "Bộ Sưu Tập & Bộ Lọc Tương Tác",
    catalog_subtitle: "Chọn theo thương hiệu di sản, kiểu dáng thân xe hoặc khối động cơ để tìm cỗ máy ưng ý nhất.",
    filter_all: "Tất Cả (13)",
    filter_porsche: "Porsche Category (7)",
    filter_mercedes: "BMW Category (6)",
    filter_sport: "Siêu Xe & Thể Thao",
    filter_suv: "SUV Hạng Sang",
    filter_sedan: "Sedan Thương Gia",
    filter_electric: "Xe Thuần Điện (EV)",
    search_placeholder: "Tìm theo tên xe, mã động cơ, công suất...",
    
    sort_default: "Sắp xếp: Nổi Bật",
    sort_price_asc: "Giá bán: Thấp đến Cao",
    sort_price_desc: "Giá bán: Cao đến Thấp",
    sort_power_desc: "Mã lực: Cao nhất trước",
    sort_speed_desc: "Tăng tốc: Nhanh nhất trước",
    
    card_hp_unit: "Mã lực",
    card_sec_unit: "0-100",
    card_top_unit: "Tối đa",
    card_day_unit: "",
    card_ready: "Sẵn sàng bàn giao",
    card_btn_specs: "Xem Thông Số",
    card_btn_book: "Báo Giá & Xem Xe",
    
    press_title: "Báo Chí & Tạp Chí Danh Tiếng Nói Gì?",
    press_subtitle: "Đánh giá chân thực từ những cây bút ô tô khắt khe và uy tín hàng đầu thế giới.",
    fleet_hero_badge: "BỘ SƯU TẬP 13 SIÊU XE • PORSCHE & BMW CHÍNH HÃNG",
    fleet_pill_porsche: "Mục Porsche (7 Xe)",
    fleet_pill_bmw: "Mục BMW (6 Xe)",
    filter_bmw: "Mục BMW (6)",
    press_quote_1: "“Porsche 911 GT3 thế hệ 992 là đỉnh cao tuyệt đối của cảm giác lái cơ khí thuần khiết. Động cơ hút khí tự nhiên 9.000 vòng/phút đem lại xúc cảm mà không một siêu xe nào khác có thể sao chép.”",
    press_quote_2: "“BMW M4 Competition và BMW XM (2026) mang lại xác cảm cầm lái thuần khiết và công nghệ tương lai vượt bậc. Tinh hoa cơ khí nước Đức thể hiện trong từng góc cua và sự bùng nổ của khối động cơ M TwinPower Turbo.”",
    press_quote_3: "“Porsche Taycan chứng minh rằng bước sang kỉ nguyên điện hoá, ADN thể thao và sự chính xác đến từng milimet của người Đức vẫn được gia giữ vẹn nguyên.”",
    footer_brand_porsche: "75 Năm Porsche",
    footer_brand_bmw: "Di Sản BMW",
    footer_support_head: "Hỗ Trợ & Pháp Lý",
    footer_ip: "Sở Hữu Trí Tuệ & Bản Quyền",
    
    modal_title: "Thông Số Kỹ Thuật Chi Tiết & Đặt Giữ Xe",
    modal_rent_from: "Giá bán niêm yết:",
    modal_deposit: "Mức cọc bảo đảm:",
    modal_specs_tab: "Thông Số Kỹ Thuật",
    modal_booking_tab: "Nhận Báo Giá & Hẹn Xem Xe Tại Đại Lý",
    modal_spec_engine: "Khối Động Cơ & Công Nghệ",
    modal_spec_power: "Công Suất Tối Đa",
    modal_spec_trans: "Hộp Số",
    modal_spec_drivetrain: "Hệ Dẫn Động",
    modal_spec_accel: "Tăng Tốc 0-100 km/h",
    modal_spec_top: "Tốc Độ Tối Đa",
    modal_spec_seats: "Số Lượng Ghế Ngồi",
    modal_spec_luggage: "Thể Tích Khoang Hành Lý",
    modal_spec_location: "Điểm Giao Nhận Xe",
    modal_spec_location_val: "Đà Nẵng • Hà Nội • TP. Hồ Chí Minh",
    
    form_fullname: "Họ và Tên Quý Khách *",
    form_phone: "Số Điện Thoại (+84) *",
    form_date: "Ngày Dự Kiến Đến Xem Xe *",
    form_city: "Chọn Đại Lý / Showroom *",
    form_driver: "Hình Thức Sở Hữu",
    form_driver_self: "Thanh toán 100% nhận xe ngay",
    form_driver_chauffeur: "Tư vấn gói tài chính trả góp ưu đãi VIP",
    form_submit: "Gửi Yêu Cầu Báo Giá & Đặt Lịch Hẹn",
    form_success_msg: "Đã gửi yêu cầu báo giá & đặt lịch hẹn! Bảng tạm tính lăn bánh đang được gửi tới Gmail của Quý khách."
  }
};

// =========================================================================
// 3. APPLICATION STATE & INITIALIZATION
// =========================================================================
let currentLang = localStorage.getItem('dream_drive_lang') || 'vi';
let currentTheme = localStorage.getItem('dream_drive_theme') || 'dark';
let activeFilter = 'all';
let searchQuery = '';
let currentSort = 'default';

document.addEventListener('DOMContentLoaded', () => {
  // Check URL params (e.g., ?brand=porsche or ?brand=mercedes)
  const urlParams = new URLSearchParams(window.location.search);
  const brandParam = urlParams.get('brand');
  if (brandParam === 'porsche' || brandParam === 'bmw') {
    activeFilter = brandParam;
    document.querySelectorAll('.fleet-filter-btn').forEach(btn => {
      if (btn.getAttribute('data-filter') === brandParam) {
        btn.classList.add('active');
      } else {
        btn.classList.remove('active');
      }
    });
  }

  // Initialize Theme and Language
  applyTheme(currentTheme);
  applyLanguage(currentLang);
  
  // Render Fleet Grid
  renderFleetGrid();
  
  // Bind Events
  bindEventListeners();

  // Initialize Mega Dropdown for Thương Hiệu (Porsche & BMW)
  initMegaDropdown();

  // Initialize GSAP Horizontal Scrollytelling for Porsche 911 Dakar
  initDakarScrollytelling();
});

// =========================================================================
// 4. THEME & LANGUAGE CONTROLLERS
// =========================================================================
function applyTheme(theme) {
  currentTheme = theme;
  localStorage.setItem('dream_drive_theme', theme);
  const themeSwitchBtn = document.getElementById('themeSwitchBtn');
  
  if (theme === 'dark') {
    document.body.classList.add('dark');
    document.documentElement.classList.add('dark');
    if (themeSwitchBtn) {
      themeSwitchBtn.setAttribute('aria-checked', 'true');
      themeSwitchBtn.setAttribute('title', 'Switch to Light Mode');
    }
  } else {
    document.body.classList.remove('dark');
    document.documentElement.classList.remove('dark');
    if (themeSwitchBtn) {
      themeSwitchBtn.setAttribute('aria-checked', 'false');
      themeSwitchBtn.setAttribute('title', 'Switch to Dark Mode');
    }
  }
}

function applyLanguage(lang) {
  currentLang = lang;
  localStorage.setItem('dream_drive_lang', lang);
  const dict = FLEET_I18N[lang] || FLEET_I18N.vi;
  
  // Translate standard data-i18n elements
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.getAttribute('data-i18n');
    if (dict[key]) {
      el.textContent = dict[key];
    }
  });
  
  // Translate search placeholder
  const searchInput = document.getElementById('fleetSearchInput');
  if (searchInput && dict.search_placeholder) {
    searchInput.placeholder = dict.search_placeholder;
  }
  
  // Update toggle buttons active class
  const btnLangEn = document.getElementById('btnLangEn');
  const btnLangVi = document.getElementById('btnLangVi');
  if (btnLangEn && btnLangVi) {
    if (lang === 'vi') {
      btnLangVi.classList.add('active');
      btnLangEn.classList.remove('active');
    } else {
      btnLangEn.classList.add('active');
      btnLangVi.classList.remove('active');
    }
  }
  
  // Re-render fleet grid to update localized car details
  renderFleetGrid();
}

// =========================================================================
// 5. FLEET GRID RENDERING & FILTERING
// =========================================================================
function getFilteredCars() {
  let list = FLEET_CARS.filter(car => {
    // Category or Brand filter
    if (activeFilter === 'all') return true;
    if (activeFilter === 'porsche') return car.brand === 'porsche';
    if (activeFilter === 'bmw') return car.brand === 'bmw';
    if (activeFilter === 'sport') return car.category === 'sport';
    if (activeFilter === 'suv') return car.category === 'suv';
    if (activeFilter === 'sedan') return car.category === 'sedan';
    if (activeFilter === 'electric') return car.category === 'electric';
    return true;
  });
  
  // Search query filter
  if (searchQuery.trim()) {
    const q = searchQuery.toLowerCase().trim();
    list = list.filter(car => {
      const matchName = car.name.toLowerCase().includes(q);
      const matchBrand = car.brandLabel.toLowerCase().includes(q);
      const matchEngEn = car.engineEn.toLowerCase().includes(q);
      const matchEngVi = car.engineVi.toLowerCase().includes(q);
      const matchCat = car.category.toLowerCase().includes(q);
      return matchName || matchBrand || matchEngEn || matchEngVi || matchCat;
    });
  }
  
  // Sorting
  if (currentSort === 'price_asc') {
    list.sort((a, b) => a.priceUsd - b.priceUsd);
  } else if (currentSort === 'price_desc') {
    list.sort((a, b) => b.priceUsd - a.priceUsd);
  } else if (currentSort === 'power_desc') {
    list.sort((a, b) => b.powerHp - a.powerHp);
  } else if (currentSort === 'speed_desc') {
    list.sort((a, b) => parseFloat(a.acceleration) - parseFloat(b.acceleration));
  }
  
  return list;
}

const FLEET_DETAIL_PAGE_MAP = {
  'porsche-911-gt3': 'detail_porsche_911_gt3.html',
  'porsche-911-dakar': 'detail_porsche_911_dakar.html',
  'porsche-718': 'detail_porsche_718.html',
  'porsche-taycan': 'detail_porsche_taycan.html',
  'porsche-panamera': 'detail_porsche_panamera.html',
  'porsche-macan': 'detail_porsche_macan.html',
  'porsche-cayenne': 'detail_porsche_cayenne.html',
  'bmw-m4-competition': 'detail_bmw_m4.html',
  'bmw-xm-label-red': 'detail_bmw_xm.html',
  'bmw-3-series': 'detail_bmw_3.html',
  'bmw-x7-m60i': 'detail_bmw_x7.html',
  'bmw-m5-competition': 'detail_bmw_m5.html',
  'bmw-m2-coupe': 'detail_bmw_m2.html'
};

function formatFleetPrice(car) {
  if (!car) return '0 VNĐ';
  const rawDigits = String(car.priceVnd || '').replace(/[^\d]/g, '');
  if (rawDigits) {
    return Number(rawDigits).toLocaleString('en-US') + ' VNĐ';
  }
  const usdVal = Number(car.priceUsd || 0);
  return '$' + usdVal.toLocaleString('en-US') + ' USD';
}

function renderCarCard(car, dict) {
  const isBmw = car.brand === 'bmw';
  const anniversaryBadge = isBmw
    ? './assets/images/logo/bmw_logo.svg'
    : './assets/images/showroom/porsche_75th_banner_clean.png';
  const catLabel = currentLang === 'vi' ? car.categoryLabelVi : car.categoryLabelEn;
  const priceFormatted = formatFleetPrice(car);

  return `
    <div class="fleet-catalog-card group relative bg-neutral-50 dark:bg-[#141620] border border-neutral-200 dark:border-white/10 rounded-3xl p-6 flex flex-col justify-between hover:shadow-2xl hover:border-black/30 dark:hover:border-white/30 transition-all duration-300">
      <!-- Top Badges Cluster -->
      <div class="flex items-center justify-between gap-2 mb-4">
        <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-[11px] font-semibold bg-white dark:bg-white/10 text-neutral-800 dark:text-neutral-200 border border-neutral-200/80 dark:border-white/10 shadow-sm">
          <span class="w-1.5 h-1.5 rounded-full ${isBmw ? 'bg-[#0066B1]' : 'bg-red-500'}"></span>
          ${catLabel}
        </span>
        
        <img src="${anniversaryBadge}" alt="Anniversary" class="h-5 sm:h-6 w-auto object-contain opacity-90 group-hover:opacity-100 transition">
      </div>

      <!-- Car Visual Container with Smooth Hover Scale -->
      <div class="relative w-full h-44 sm:h-52 my-2 flex items-center justify-center overflow-hidden">
        <img src="${car.img}" alt="${car.name}" 
          class="max-h-full max-w-full object-contain filter drop-shadow-xl transform group-hover:scale-105 transition-transform duration-500 ease-out"
          loading="lazy">
      </div>

      <!-- Car Info & Bento Specifications -->
      <div class="pt-3">
        <div class="flex items-start justify-between gap-2 mb-1">
          <h3 class="text-base sm:text-lg font-bold text-black dark:text-white tracking-tight">${car.name}</h3>
          <div class="text-right whitespace-nowrap">
            <span class="text-sm font-extrabold text-black dark:text-white block">
              ${priceFormatted}
            </span>
          </div>
        </div>

        <p class="text-xs text-neutral-500 dark:text-neutral-400 line-clamp-2 my-2">
          ${currentLang === 'vi' ? car.descVi : car.descEn}
        </p>

        <!-- Micro specs strip -->
        <div class="grid grid-cols-3 gap-2 my-3 py-2.5 px-3 rounded-2xl bg-white dark:bg-white/5 border border-neutral-200/60 dark:border-white/5 text-center text-xs">
          <div>
            <div class="font-bold text-black dark:text-white">${car.powerHp} <span class="text-[10px] text-neutral-400 font-normal">${dict.card_hp_unit}</span></div>
            <div class="text-[10px] text-neutral-400">Power</div>
          </div>
          <div class="border-x border-neutral-200 dark:border-white/10">
            <div class="font-bold text-black dark:text-white">${car.acceleration}</div>
            <div class="text-[10px] text-neutral-400">${dict.card_sec_unit}</div>
          </div>
          <div>
            <div class="font-bold text-black dark:text-white">${car.topSpeed}</div>
            <div class="text-[10px] text-neutral-400">${dict.card_top_unit}</div>
          </div>
        </div>

        <!-- Action Buttons -->
        <div class="flex items-center justify-between gap-3 pt-2">
          <button class="btn-open-specs flex-1 py-2.5 px-3 rounded-full border border-neutral-300 dark:border-white/20 text-xs font-semibold text-black dark:text-white hover:bg-neutral-100 dark:hover:bg-white/10 transition text-center"
            data-id="${car.id}">
            ${dict.card_btn_specs}
          </button>
          <button class="btn-open-booking flex-1 py-2.5 px-3 rounded-full bg-black dark:bg-white text-white dark:text-black text-xs font-bold hover:opacity-90 transition text-center shadow-md active:scale-95"
            data-id="${car.id}">
            ${dict.card_btn_book}
          </button>
        </div>
      </div>
    </div>
  `;
}

function renderFleetGrid() {
  const container = document.getElementById('fleetGridContainer');
  const countEl = document.getElementById('filteredCountBadge');
  if (!container) return;
  
  const cars = getFilteredCars();
  if (countEl) {
    countEl.textContent = `${cars.length} ${currentLang === 'vi' ? 'mẫu xe' : 'vehicles'}`;
  }
  
  if (cars.length === 0) {
    container.innerHTML = `
      <div class="col-span-full py-16 text-center">
        <div class="text-4xl mb-3">🔍</div>
        <h4 class="text-lg font-bold text-black dark:text-white mb-1">
          ${currentLang === 'vi' ? 'Không tìm thấy mẫu xe phù hợp' : 'No matching vehicles found'}
        </h4>
        <p class="text-xs text-neutral-500 dark:text-neutral-400">
          ${currentLang === 'vi' ? 'Hãy thử tìm kiếm với từ khóa khác hoặc xóa bộ lọc.' : 'Try adjusting your search terms or clearing the filter.'}
        </p>
        <button id="btnClearFilters" class="mt-4 px-5 py-2 rounded-full bg-black dark:bg-white text-white dark:text-black text-xs font-semibold hover:opacity-90 transition">
          ${currentLang === 'vi' ? 'Hiển thị tất cả xe' : 'View All Vehicles'}
        </button>
      </div>
    `;
    const btnClear = document.getElementById('btnClearFilters');
    if (btnClear) {
      btnClear.addEventListener('click', () => {
        activeFilter = 'all';
        searchQuery = '';
        const searchInput = document.getElementById('fleetSearchInput');
        if (searchInput) searchInput.value = '';
        document.querySelectorAll('.fleet-filter-btn').forEach(btn => {
          if (btn.getAttribute('data-filter') === 'all') btn.classList.add('active');
          else btn.classList.remove('active');
        });
        renderFleetGrid();
      });
    }
    return;
  }
  
  const dict = FLEET_I18N[currentLang] || FLEET_I18N.vi;
  
  // Separate into 2 Brand Categories: Porsche & BMW
  if (activeFilter === 'all' && !searchQuery.trim()) {
    const porscheCars = cars.filter(c => c.brand === 'porsche');
    const bmwCars = cars.filter(c => c.brand === 'bmw');

    container.innerHTML = `
      <!-- ================= MỤC 01: PORSCHE ================= -->
      <div id="muc-porsche" class="space-y-6 scroll-mt-24">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-red-500/20">
          <div class="flex items-center gap-4">
            <img src="./assets/images/logo/porsche_crest_brand.png" alt="Porsche Crest" class="h-10 sm:h-12 w-auto object-contain drop-shadow-md">
            <img src="./assets/images/logo/porsche_text_brand.png" alt="PORSCHE" class="h-4 sm:h-5 w-auto object-contain filter dark:invert">
            <span class="text-xs font-bold px-3 py-1 rounded-full bg-red-600/10 text-[#e50914] border border-red-600/20">
              ${currentLang === 'vi' ? `MỤC 01: BỘ SƯU TẬP PORSCHE (${porscheCars.length} XE)` : `CATEGORY 01: PORSCHE COLLECTION (${porscheCars.length} CARS)`}
            </span>
          </div>
          <a href="brand_porsche.html" class="text-xs font-bold text-[#e50914] hover:underline flex items-center gap-1">
            ${currentLang === 'vi' ? 'Xem chuyên trang Porsche 75th →' : 'View Porsche 75th Showroom →'}
          </a>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8">
          ${porscheCars.map(car => renderCarCard(car, dict)).join('')}
        </div>
      </div>

      <!-- ================= MỤC 02: MERCEDES-BENZ ================= -->
      <div id="muc-bmw" class="space-y-6 scroll-mt-24 pt-6">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-blue-500/20">
          <div class="flex items-center gap-4">
            <img src="./assets/images/logo/bmw_logo.svg" alt="BMW Emblem" class="h-10 sm:h-12 w-auto object-contain drop-shadow-md">
            <img src="./assets/images/logo/bmw_text_brand.svg" alt="BMW" class="h-4 sm:h-5 w-auto object-contain filter dark:invert">
            <span class="text-xs font-bold px-3 py-1 rounded-full bg-blue-500/10 text-blue-500 border border-blue-500/20">
              ${currentLang === 'vi' ? `MỤC 02: BỘ SƯU TẬP BMW (${bmwCars.length} XE)` : `CATEGORY 02: BMW M & LUXURY COLLECTION (${bmwCars.length} CARS)`}
            </span>
          </div>
          <a href="brand_bmw.html" class="text-xs font-bold text-blue-500 hover:underline flex items-center gap-1">
            ${currentLang === 'vi' ? 'Xem chuyên trang BMW Collection →' : 'View BMW Showroom →'}
          </a>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8">
          ${bmwCars.map(car => renderCarCard(car, dict)).join('')}
        </div>
      </div>
    `;
  } else if (activeFilter === 'porsche') {
    container.innerHTML = `
      <div id="muc-porsche" class="space-y-6 scroll-mt-24">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-red-500/20">
          <div class="flex items-center gap-4">
            <img src="./assets/images/logo/porsche_crest_brand.png" alt="Porsche Crest" class="h-10 sm:h-12 w-auto object-contain drop-shadow-md">
            <img src="./assets/images/logo/porsche_text_brand.png" alt="PORSCHE" class="h-4 sm:h-5 w-auto object-contain filter dark:invert">
            <span class="text-xs font-bold px-3 py-1 rounded-full bg-red-600/10 text-[#e50914] border border-red-600/20">
              ${currentLang === 'vi' ? `MỤC PORSCHE: ${cars.length} MẪU XE SẴN CÓ` : `PORSCHE FLEET: ${cars.length} VEHICLES`}
            </span>
          </div>
          <a href="brand_porsche.html" class="text-xs font-bold text-[#e50914] hover:underline flex items-center gap-1">
            ${currentLang === 'vi' ? 'Xem chuyên trang Porsche 75th →' : 'View Porsche Showroom →'}
          </a>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8">
          ${cars.map(car => renderCarCard(car, dict)).join('')}
        </div>
      </div>
    `;
  } else if (activeFilter === 'bmw') {
    container.innerHTML = `
      <div id="muc-bmw" class="space-y-6 scroll-mt-24">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-blue-500/20">
          <div class="flex items-center gap-4">
            <img src="./assets/images/logo/bmw_logo.svg" alt="BMW Emblem" class="h-10 sm:h-12 w-auto object-contain drop-shadow-md">
            <img src="./assets/images/logo/bmw_text_brand.svg" alt="BMW" class="h-4 sm:h-5 w-auto object-contain filter dark:invert">
            <span class="text-xs font-bold px-3 py-1 rounded-full bg-blue-500/10 text-blue-500 border border-blue-500/20">
              ${currentLang === 'vi' ? `MỤC BMW: ${cars.length} MẪU XE TUYỂN CHỌN` : `BMW FLEET: ${cars.length} VEHICLES`}
            </span>
          </div>
          <a href="brand_bmw.html" class="text-xs font-bold text-blue-500 hover:underline flex items-center gap-1">
            ${currentLang === 'vi' ? 'Xem chuyên trang BMW Collection →' : 'View BMW Showroom →'}
          </a>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8">
          ${cars.map(car => renderCarCard(car, dict)).join('')}
        </div>
      </div>
    `;
  } else {
    // For specific categories like sport, suv, sedan, electric or search results
    container.innerHTML = `
      <div class="space-y-6">
        <div class="flex items-center justify-between pb-3 border-b border-neutral-200 dark:border-white/10">
          <span class="text-xs font-bold text-neutral-600 dark:text-neutral-300 uppercase tracking-wider">
            ${currentLang === 'vi' ? `Kết quả lọc: ${cars.length} dòng xe` : `Filtered results: ${cars.length} vehicles`}
          </span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 sm:gap-8">
          ${cars.map(car => renderCarCard(car, dict)).join('')}
        </div>
      </div>
    `;
  }
  
  // Re-bind click events for newly rendered buttons
  container.querySelectorAll('.btn-open-specs').forEach(btn => {
    btn.addEventListener('click', () => {
      const carId = btn.getAttribute('data-id');
      openCarModal(carId, 'specs');
    });
  });
  
  container.querySelectorAll('.btn-open-booking').forEach(btn => {
    btn.addEventListener('click', () => {
      const carId = btn.getAttribute('data-id');
      openCarModal(carId, 'booking');
    });
  });
}

// =========================================================================
// 6. EVENT LISTENERS BINDING
// =========================================================================
function bindEventListeners() {
  // Theme Toggle
  const themeSwitchBtn = document.getElementById('themeSwitchBtn');
  if (themeSwitchBtn) {
    themeSwitchBtn.addEventListener('click', () => {
      const nextTheme = currentTheme === 'dark' ? 'light' : 'dark';
      applyTheme(nextTheme);
      renderFleetGrid(); // Re-render to update dynamic badges
    });
  }
  
  // Language Toggles
  const btnLangEn = document.getElementById('btnLangEn');
  const btnLangVi = document.getElementById('btnLangVi');
  if (btnLangEn) {
    btnLangEn.addEventListener('click', () => applyLanguage('en'));
  }
  if (btnLangVi) {
    btnLangVi.addEventListener('click', () => applyLanguage('vi'));
  }
  
  // Filter Buttons
  const filterBtns = document.querySelectorAll('.fleet-filter-btn');
  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      activeFilter = btn.getAttribute('data-filter') || 'all';
      renderFleetGrid();
    });
  });
  
  // Search Input
  const searchInput = document.getElementById('fleetSearchInput');
  if (searchInput) {
    searchInput.addEventListener('input', (e) => {
      searchQuery = e.target.value;
      renderFleetGrid();
    });
  }
  
  // Sort Dropdown
  const sortSelect = document.getElementById('fleetSortSelect');
  if (sortSelect) {
    sortSelect.addEventListener('change', (e) => {
      currentSort = e.target.value;
      renderFleetGrid();
    });
  }
  
  // Modal Close Listeners
  const modalBackdrop = document.getElementById('carDetailModal');
  const modalCloseBtn = document.getElementById('modalCloseBtn');
  if (modalCloseBtn && modalBackdrop) {
    modalCloseBtn.addEventListener('click', closeCarModal);
    modalBackdrop.addEventListener('click', (e) => {
      if (e.target === modalBackdrop) closeCarModal();
    });
  }
  
  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeCarModal();
  });
  
  // Booking Form Submission -> POST /api/appointments
  const bookingForm = document.getElementById('modalBookingForm');
  if (bookingForm) {
    bookingForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const dict = FLEET_I18N[currentLang] || FLEET_I18N.vi;
      const successToast = document.getElementById('bookingToast');
      const promptEl = document.getElementById('bookingPhonePrompt');
      const submitBtn = document.getElementById('bookingSubmitBtn');
      const carName = document.getElementById('bookingCarReadonlyInput')?.value || document.getElementById('bookingCarHiddenInput')?.value || '';
      const modelSlug = document.getElementById('bookingCarSlugInput')?.value || '';
      const customerName = document.getElementById('bookingFullName')?.value.trim() || '';
      const customerPhone = document.getElementById('bookingPhone')?.value.trim() || '';
      const customerEmail = document.getElementById('bookingEmail')?.value.trim() || '';
      const appointmentDate = document.getElementById('bookingDate')?.value || '';
      const showroom = document.getElementById('bookingShowroom')?.value || 'CAR:IF Đà Nẵng – 158 Nguyễn Văn Linh';

      if (promptEl) promptEl.classList.add('hidden');
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = 'Đang gửi & lưu lịch hẹn...';
      }

      try {
        const res = await window.CarifAuth.submitDealerAppointment({
          carName,
          modelSlug,
          customerName,
          customerPhone,
          customerEmail,
          appointmentDate,
          showroom
        });
        const msg = `✓ Đã lưu lịch hẹn (${res.bookingCode}) & gửi bảng báo giá lăn bánh ${carName} tới ${customerEmail}!`;
        if (successToast) {
          successToast.textContent = msg;
          successToast.classList.remove('hidden');
          setTimeout(() => {
            successToast.classList.add('hidden');
            closeCarModal();
          }, 3200);
        } else {
          if (window.CarifAuth && typeof window.CarifAuth.toast === 'function') window.CarifAuth.toast(msg);
          closeCarModal();
        }
      } catch (err) {
        const errMsg = (err && err.message) || 'Không thể gửi yêu cầu báo giá.';
        if (promptEl) {
          promptEl.textContent = errMsg;
          promptEl.classList.remove('hidden');
        } else if (window.CarifAuth && typeof window.CarifAuth.toast === 'function') {
          window.CarifAuth.toast(errMsg);
        }
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = dict.form_submit || 'Gửi Yêu Cầu Báo Giá & Đặt Lịch Hẹn';
        }
      }
    });
  }
}

// =========================================================================
// 7. CAR DETAIL & BOOKING MODAL
// =========================================================================
function openCarModal(carId, defaultTab = 'specs') {
  const car = FLEET_CARS.find(c => c.id === carId);
  if (!car) return;
  
  const modal = document.getElementById('carDetailModal');
  if (!modal) return;
  
  const dict = FLEET_I18N[currentLang] || FLEET_I18N.vi;
  
  // Populate modal data
  document.getElementById('modalCarName').textContent = car.name;
  document.getElementById('modalCarCategory').textContent = currentLang === 'vi' ? car.categoryLabelVi : car.categoryLabelEn;
  document.getElementById('modalCarImg').src = car.img;
  document.getElementById('modalCarImg').alt = car.name;
  document.getElementById('modalCarPrice').textContent = formatFleetPrice(car);
  document.getElementById('modalCarQuote').textContent = currentLang === 'vi' ? car.quoteVi : car.quoteEn;
  document.getElementById('modalCarDesc').textContent = currentLang === 'vi' ? car.descVi : car.descEn;
  
  const detailLinkEl = document.getElementById('modalDetailPageLink');
  if (detailLinkEl) {
    const targetUrl = FLEET_DETAIL_PAGE_MAP[car.id] || `detail.html?car=${encodeURIComponent(car.id)}`;
    const anchor = detailLinkEl.querySelector('a');
    if (anchor) {
      anchor.href = targetUrl;
      const labelSpan = anchor.querySelector('span:last-child');
      if (labelSpan) {
        labelSpan.textContent = currentLang === 'en'
          ? `Explore 360° Showcase: ${car.name}`
          : `Khám phá chuyên trang 360° ${car.name}`;
      }
    }
    detailLinkEl.classList.remove('hidden');
  }
  
  // Populate Specs Table
  document.getElementById('modalSpecEngine').textContent = currentLang === 'vi' ? car.engineVi : car.engineEn;
  document.getElementById('modalSpecPower').textContent = `${car.powerHp} HP`;
  document.getElementById('modalSpecTrans').textContent = currentLang === 'vi' ? car.transmissionVi : car.transmissionEn;
  document.getElementById('modalSpecDrivetrain').textContent = currentLang === 'vi' ? car.drivetrainVi : car.drivetrainEn;
  document.getElementById('modalSpecAccel').textContent = car.acceleration;
  document.getElementById('modalSpecTop').textContent = car.topSpeed;
  document.getElementById('modalSpecSeats').textContent = car.seats;
  document.getElementById('modalSpecLuggage').textContent = car.luggage;

  // Selected Car in Form (Locked Read-Only + Exact Slug)
  const formCarField = document.getElementById('bookingCarHiddenInput');
  if (formCarField) formCarField.value = car.name;
  const formCarSlug = document.getElementById('bookingCarSlugInput');
  if (formCarSlug) formCarSlug.value = car.id;
  const formCarReadonly = document.getElementById('bookingCarReadonlyInput');
  if (formCarReadonly) formCarReadonly.value = car.name;

  // Prefill User Auth Info & Require Real Phone if Google OAuth User has phone == null
  const dateEl = document.getElementById('bookingDate');
  if (dateEl) {
    const today = new Date().toISOString().split('T')[0];
    dateEl.min = today;
    if (!dateEl.value) dateEl.value = new Date(Date.now() + 86400000).toISOString().split('T')[0];
  }
  const user = window.CarifAuth && typeof window.CarifAuth.getUser === 'function' ? window.CarifAuth.getUser() : null;
  const nameEl = document.getElementById('bookingFullName');
  const phoneEl = document.getElementById('bookingPhone');
  const emailEl = document.getElementById('bookingEmail');
  const promptEl = document.getElementById('bookingPhonePrompt');
  if (user) {
    if (nameEl && !nameEl.value.trim()) nameEl.value = user.fullName || user.name || '';
    if (emailEl && !emailEl.value.trim() && user.email) emailEl.value = user.email;
    const rawPhone = String(user.phone || '').trim();
    if (rawPhone && rawPhone !== '0000000000') {
      if (phoneEl) {
        phoneEl.value = rawPhone;
        phoneEl.classList.remove('ring-2', 'ring-amber-400', 'border-amber-500');
      }
      if (promptEl) promptEl.classList.add('hidden');
    } else {
      if (phoneEl) {
        phoneEl.value = '';
        phoneEl.classList.add('ring-2', 'ring-amber-400', 'border-amber-500');
      }
      if (promptEl) {
        promptEl.textContent = `Tài khoản Google (${user.email}) chưa có số điện thoại. Vui lòng nhập SĐT thật (+84 / 0xxx) để nhận báo giá & lưu lịch hẹn.`;
        promptEl.classList.remove('hidden');
      }
    }
  } else {
    if (promptEl) promptEl.classList.add('hidden');
    if (phoneEl) phoneEl.classList.remove('ring-2', 'ring-amber-400', 'border-amber-500');
  }
  
  // Set tab
  switchModalTab(defaultTab);
  
  // Show Modal with Animation
  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
}

function switchModalTab(tabName) {
  const specsContent = document.getElementById('modalSpecsContent');
  const bookingContent = document.getElementById('modalBookingContent');
  const tabSpecsBtn = document.getElementById('tabSpecsBtn');
  const tabBookingBtn = document.getElementById('tabBookingBtn');
  
  if (tabName === 'specs') {
    if (specsContent) specsContent.classList.remove('hidden');
    if (bookingContent) bookingContent.classList.add('hidden');
    if (tabSpecsBtn) tabSpecsBtn.classList.add('active');
    if (tabBookingBtn) tabBookingBtn.classList.remove('active');
  } else {
    if (specsContent) specsContent.classList.add('hidden');
    if (bookingContent) bookingContent.classList.remove('hidden');
    if (tabBookingBtn) tabBookingBtn.classList.add('active');
    if (tabSpecsBtn) tabSpecsBtn.classList.remove('active');
  }
}

function closeCarModal() {
  const modal = document.getElementById('carDetailModal');
  if (modal) modal.classList.add('hidden');
  document.body.style.overflow = '';
}

// Global modal tab switch binder
window.switchModalTab = switchModalTab;
window.closeCarModal = closeCarModal;

// =========================================================================
// MEGA DROPDOWN CONTROLLER ("THƯƠNG HIỆU" - PORSCHE & MERCEDES-BENZ)
// =========================================================================
function initMegaDropdown() {
  const trigger = document.getElementById('brandsDropdownTrigger');
  const megaMenu = document.getElementById('brandsMegaMenu');
  const chevron = document.getElementById('brandsChevronIcon');
  if (!trigger || !megaMenu) return;

  let closeTimer = null;

  function openMenu() {
    clearTimeout(closeTimer);
    megaMenu.classList.add('is-active');
    trigger.classList.add('active-trigger');
    const header = trigger.closest('header');
    if (header) header.classList.add('mega-menu-open');
    if (chevron) chevron.classList.add('rotate-180');
  }

  function closeMenu() {
    closeTimer = setTimeout(() => {
      megaMenu.classList.remove('is-active');
      trigger.classList.remove('active-trigger');
      const header = trigger.closest('header');
      if (header) header.classList.remove('mega-menu-open');
      if (chevron) chevron.classList.remove('rotate-180');
    }, 180);
  }

  trigger.addEventListener('mouseenter', openMenu);
  trigger.addEventListener('mouseleave', closeMenu);
  megaMenu.addEventListener('mouseenter', openMenu);
  megaMenu.addEventListener('mouseleave', closeMenu);

  trigger.addEventListener('click', (e) => {
    if (window.innerWidth < 1024 || e.target.closest('#brandsChevronIcon')) {
      e.preventDefault();
      if (megaMenu.classList.contains('is-active')) {
        closeMenu();
      } else {
        openMenu();
      }
    }
  });

  document.addEventListener('click', (e) => {
    if (!trigger.contains(e.target) && !megaMenu.contains(e.target)) {
      megaMenu.classList.remove('is-active');
      trigger.classList.remove('active-trigger');
      const header = trigger.closest('header');
      if (header) header.classList.remove('mega-menu-open');
      if (chevron) chevron.classList.remove('rotate-180');
    }
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      megaMenu.classList.remove('is-active');
      trigger.classList.remove('active-trigger');
      const header = trigger.closest('header');
      if (header) header.classList.remove('mega-menu-open');
      if (chevron) chevron.classList.remove('rotate-180');
    }
  });
}

// =========================================================================
// GSAP HORIZONTAL SCROLLYTELLING: PORSCHE 911 DAKAR 35.000 KM
// =========================================================================
let dakarTrigger = null;

function initDakarScrollytelling() {
  if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

  const sectionWrap = document.getElementById('anniversary-journey');
  const track = document.querySelector('.dakar-horizontal-track');
  const panels = gsap.utils.toArray('.dakar-story-panel');
  const progressFill = document.getElementById('dakarProgressFill');
  const milestoneNum = document.getElementById('dakarMilestoneNum');
  const kmTicker = document.getElementById('dakarKmTicker');
  const navPills = document.querySelectorAll('.dakar-nav-pill');

  if (!sectionWrap || !track || panels.length === 0) return;

  gsap.registerPlugin(ScrollTrigger);

  if (dakarTrigger) {
    dakarTrigger.kill();
  }

  const totalPanels = panels.length;

  // Set initial active panel
  if (panels[0]) {
    panels[0].classList.add('active-panel');
  }

  const tween = gsap.to(panels, {
    xPercent: -100 * (totalPanels - 1),
    ease: "none",
    scrollTrigger: {
      trigger: sectionWrap,
      pin: true,
      scrub: 1,
      snap: 1 / (totalPanels - 1),
      start: "top top",
      end: () => "+=" + (window.innerWidth * (totalPanels - 1) * 1.25),
      invalidateOnRefresh: true,
      onUpdate: (self) => {
        const p = self.progress;

        // Update thin red progress bar
        if (progressFill) {
          progressFill.style.width = (p * 100) + '%';
        }

        // Active panel index (0 to 4)
        const currentIndex = Math.min(
          Math.round(p * (totalPanels - 1)),
          totalPanels - 1
        );

        if (milestoneNum) {
          milestoneNum.textContent = '0' + (currentIndex + 1);
        }

        // Dynamic KM Ticker
        if (kmTicker) {
          const km = Math.round(p * 35000);
          kmTicker.textContent = km.toLocaleString('vi-VN') + ' KM';
        }

        // Highlight Active Navigation Pill
        navPills.forEach((pill, idx) => {
          if (idx === currentIndex) {
            pill.classList.add('active');
          } else {
            pill.classList.remove('active');
          }
        });

        // Toggle active-panel class for cinematic line & text transitions
        panels.forEach((panel, idx) => {
          if (idx === currentIndex) {
            panel.classList.add('active-panel');
          } else {
            panel.classList.remove('active-panel');
          }
        });
      }
    }
  });

  dakarTrigger = tween.scrollTrigger;

  // Ensure perfect layout recalculation after all images and web fonts load
  window.addEventListener('load', () => {
    ScrollTrigger.refresh();
  });
}

// Global Quick Jump function for Milestone Pills
window.jumpToDakarMilestone = function(index) {
  if (!dakarTrigger) return;
  const start = dakarTrigger.start;
  const total = dakarTrigger.end - start;
  const targetScroll = start + (index / 4) * total + 2;
  window.scrollTo({
    top: targetScroll,
    behavior: 'smooth'
  });
};

