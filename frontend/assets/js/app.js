/**
 * CAR:IF - LUXURY AUTOMOTIVE SHOWROOM
 * Modern Vanilla JavaScript: Bilingual Engine (VI/EN), Theme Switcher (Light/Dark), Interactive Radar Arc & Sliders
 */

// BILINGUAL TRANSLATION DICTIONARY (VI & EN)
const translations = {
  en: {
    // Nav
    nav_home: "Home",
    nav_about: "About Us",
    nav_fleet: "Our Fleet",
    nav_brands: "Car Brands",
    brands_view_all: "View All Brands",
    nav_services: "Our Services",
    nav_lease: "Ownership & Finance",
    nav_contact: "Sign In",

    // Hero
    hero_title_1: "Drive Your Dream Car,",
    hero_title_2: "Anytime, Anywhere",
    hero_desc: "CAR:IF offers curated luxury cars, quick booking, and seamless delivery for an unforgettable ride.",
    hero_btn_book: "Get Quote & Book Viewing",
    hero_btn_browse: "Browse Our Fleet",

    // Section 2: Drive Luxury Live Freedom
    freedom_title_1: "Drive Luxury Live",
    freedom_title_2: "Freedom",
    freedom_desc: "Experience our luxury automotive showroom crafted for comfort, supreme performance, and style. Offering modern sports cars, supercars, sedans, and executive ground jets for discerning drivers and enterprises.",
    stat_cars_num: "500+",
    stat_cars_lbl: "Luxury Cars",
    stat_road_num: "24/7",
    stat_road_lbl: "Road Assistance",
    stat_guarantee_num: "100%",
    stat_guarantee_lbl: "Service Guarantee",
    stat_pickup_num: "60+",
    stat_pickup_lbl: "Pickup Locations",
    stat_clients_num: "800+",
    stat_clients_lbl: "Satisfied Clients",

    // Section 3: Find Your Perfect Ride
    perfect_title: "Find Your Perfect Ride",
    perfect_desc: "Explore a handpicked collection of luxury and performance cars built for every journey. From Porsche track icons to BMW high-performance powerhouses.",
    perfect_btn_fleet: "View Full Fleet",
    fleet_card1_badge: "Track Icon",
    fleet_card1_title: "Porsche 911 GT3",
    fleet_card1_specs: "502 HP • 0-100: 3.4s • 9,000 RPM Flat-6",
    fleet_card1_price: "17.990.000.000 đ",
    fleet_card2_badge: "Power & Luxury Super SUV",
    fleet_card2_title: "BMW XM (2026)",
    fleet_card2_specs: "653 HP • V8 4.4L M Hybrid • 800 Nm",
    fleet_card2_price: "10.990.000.000 đ",
    fleet_card3_badge: "Purebred Track Beast",
    fleet_card3_title: "BMW M4 Competition Coupe",
    fleet_card3_specs: "510 HP • 0-100: 3.5s • S58 M TwinPower Turbo",
    fleet_card3_price: "5.699.000.000 đ",
    fleet_btn_book: "Quote & View Car →",

    // Section 4: Luxury Meets Reliability (Radar Dial)
    reliability_title: "Luxury Meets Reliability",
    reliability_desc: "We combine the elegance of luxury vehicles with an unmatched ownership and consultation experience",
    tab_expert: "Expert",
    tab_flexible: "Flexible",
    tab_sanitized: "Sanitized",
    tab_booking: "Booking",
    tab_membership: "Membership",
    radar_learn_more: "Learn More",
    radar_expert_title: "Expert Service",
    radar_expert_desc: "Professional guidance for your perfect ride",
    radar_flexible_title: "Flexible Terms",
    radar_flexible_desc: "Custom acquisition and financing options tailored to your lifestyle",
    radar_sanitized_title: "100% Sanitized",
    radar_sanitized_desc: "Hospital-grade detailing before every journey",
    radar_booking_title: "Instant Booking",
    radar_booking_desc: "Fast mobile approval with 2-minute verification",
    radar_membership_title: "VIP Membership",
    radar_membership_desc: "Unlock priority delivery and complimentary upgrades",
    highlight_ins_tag: "INSURANCE",
    highlight_ins_title: "100% Comprehensive Coverage",
    highlight_ins_desc: "Zero-deductible policy • 24/7 official roadside rescue",
    highlight_deliv_tag: "DELIVERY",
    highlight_deliv_title: "60-Min White-Glove Handover",
    highlight_deliv_desc: "Private airport & residence concierge delivery 24/7",
    highlight_clean_tag: "QUALITY",
    highlight_clean_title: "150-Point Certified Sanitization",
    highlight_clean_desc: "Medical-grade ozone sterilization & factory inspection",
    highlight_vip_tag: "EXCLUSIVE",
    highlight_vip_title: "VIP Owners Club Privileges",
    highlight_vip_desc: "Priority allocation • Private track day invitations",
    fleet_ready: "Ready to Deliver",
    destinations_badge: "CAR:IF Destinations",

    // Section 5: Cinematic Video Showcase
    picks_badge: "Porsche 911 GT3 RS • Official Track Film",
    picks_title: "Porsche 911 GT3 RS in Motion",
    picks_desc: "Experience the pure adrenaline, aerodynamic excellence, and racetrack engineering of the iconic Porsche 911 GT3 RS.",
    picks_btn_book: "Purchase Consultation",
    picks_btn_all: "View All Cars",

    // Section 6: Simple. Fast. Hassle-Free
    simple_title: "Simple. Fast. Hassle-Free",
    simple_desc: "Experience a smooth rental process designed to get you on the road in minutes. From selecting your dream car to confirming your booking.",
    simple_btn_start: "Start Booking",
    step_1_title: "Browse Cars",
    step_1_desc: "Select from our premium collection",
    step_2_title: "Choose Ride",
    step_2_desc: "Pick the perfect car",
    step_3_title: "Set Your Date",
    step_3_desc: "Pick duration and location",
    step_4_title: "Add Preferences",
    step_4_desc: "Tailor with extras like a driver",
    step_5_title: "Confirm Booking",
    step_5_desc: "Secure your ride",
    step_6_title: "Pick Up & Drive",
    step_6_desc: "Collect your car and enjoy the road ahead",

    // Section 7: Trusted by Thousands
    trusted_title: "Trusted by Thousands",
    trusted_desc: "Real experiences from real drivers. See why thousands of customers trust us for comfort, quality, and reliability every time they hit the road.",
    testimonial_1_text: "Outstanding 1:1 consultation from 3D configuration to handover at the Da Nang showroom. My Porsche 911 GT3 (992) arrived in immaculate factory condition, with rolling taxes and plate registration handled seamlessly.",
    testimonial_1_author: "Minh Quân Nguyễn",
    testimonial_1_city: "Đà Nẵng • Porsche 911 GT3 (992)",
    testimonial_2_text: "The real-time 3D Studio let me preview exterior paints and cabin angles before placing my deposit. Right after booking online, I received a transparent HCMC rolling-cost breakdown for my Taycan Turbo S.",
    testimonial_2_author: "Thanh Thảo Lê",
    testimonial_2_city: "TP. Hồ Chí Minh • Porsche Taycan Turbo S",
    testimonial_3_text: "Visited several dealers, and CAR:IF stood out for speed and transparency. My BMW M4 Competition test drive in Hanoi was confirmed instantly, and the specialists knew every detail of M xDrive and M Carbon Ceramic brakes.",
    testimonial_3_author: "Hoàng Nam Trần",
    testimonial_3_city: "Hà Nội • BMW M4 Competition",
    testimonial_4_text: "We chose the BMW X7 M60i for family and executive travel. The private Cigar Lounge handover and 24/7 concierge after-sales care truly set CAR:IF apart from conventional dealerships.",
    testimonial_4_author: "Quốc Bảo Phạm",
    testimonial_4_city: "TP. Hồ Chí Minh • BMW X7 M60i",
    testimonial_5_text: "I loved how transparently the site calculates monthly financing and regional registration fees. My advisor helped me configure a Porsche Macan GTS and delivered it right on schedule.",
    testimonial_5_author: "Ngọc Ánh Đặng",
    testimonial_5_city: "Hà Nội • Porsche Macan GTS",
    testimonial_6_text: "The 150-point inspection and delivery of my Porsche 911 Dakar met global Porsche standards. Every VIN history record and import document was presented transparently from day one.",
    testimonial_6_author: "Daniel Roberts",
    testimonial_6_city: "Singapore • Porsche 911 Dakar",

    // Section 8: Dedicated Footer Section
    footer_links_head: "Links",
    footer_contact: "Contact us",
    footer_support: "Support Forum",
    footer_trial: "Free Trial",
    footer_careers: "Careers",
    footer_blog: "Our Blog",
    footer_affiliates: "Affiliates",
    footer_eula: "EULA",
    footer_privacy: "Privacy Policy",
    footer_terms: "Terms & Conditions",
    footer_rights: "© 2026 CAR:IF Luxury Automotive. All rights reserved.",
    footer_designed: "Coded and designed by CAR:IF. All rights reserved.",
    // Mega Dropdown: About Us
    mega_about_b1_badge: "HERITAGE & VISION",
    mega_about_b1_title: "Heritage & Vision",
    mega_about_b1_desc: "Over a decade shaping luxury automotive standards. Honoring two legendary engineering heritages: Porsche Motorsport and BMW M Power.",
    mega_about_b1_link: "Explore Heritage",
    mega_about_b2_badge: "150-POINT INSPECTION",
    mega_about_b2_title: "150-Point Inspection",
    mega_about_b2_desc: "100% of vehicles undergo strict international inspection using genuine PIWIS & ISTA diagnostic computers, guaranteeing pristine original condition.",
    mega_about_b2_link: "Inspection Process",
    mega_about_b3_badge: "VIRTUAL & PHYSICAL 3D",
    mega_about_b3_title: "Architecture & 3D Studio",
    mega_about_b3_desc: "Minimalist infinity showroom spanning 3,500m², private Cigar Lounge, and proprietary real-time 360-degree interactive 3D Car Configurator.",
    mega_about_b3_link: "Experience 3D Studio",
    mega_about_b4_badge: "1:1 CONCIERGE CARE",
    mega_about_b4_title: "1:1 Supercar Concierge",
    mega_about_b4_desc: "German-trained private concierge team accompanying owners for life: VIP registration, 24/7 enclosed transport rescue, and bespoke doorstep care.",
    mega_about_b4_link: "Contact VIP Concierge",

    // Mega Dropdown: Services
    mega_serv_b1_badge: "CERTIFIED WORKSHOP",
    mega_serv_b1_title: "Certified Maintenance",
    mega_serv_b1_desc: "In-ground hydraulic lifts, genuine PIWIS 3 & BMW ISTA/D diagnostic software, 100% imported OEM fluids and components.",
    mega_serv_b1_link: "Service Details",
    mega_serv_b2_badge: "ENCLOSED TRANSPORTER",
    mega_serv_b2_title: "60-Min Enclosed Delivery",
    mega_serv_b2_desc: "Velvet-lined hydraulic enclosed trucks, 100% insured transit value, delivered directly to private residences, villas, or airports nationwide.",
    mega_serv_b2_link: "Transport Fleet",
    mega_serv_b3_badge: "BESPOKE DETAILING",
    mega_serv_b3_title: "Ceramic 9H & PPF Film",
    mega_serv_b3_desc: "Self-healing USA PPF wrap, hydrophobic 9H mirror ceramic coating, forged custom wheel upgrades, Akrapovic exhaust, and aero carbon kits.",
    mega_serv_b3_link: "VIP Detailing Packages",
    mega_serv_b4_badge: "TRADE-IN & CONSIGNMENT",
    mega_serv_b4_title: "Trade-In & Consignment",
    mega_serv_b4_desc: "Transparent algorithm-based valuation in 15 mins, same-day payout, climate-controlled high-security showroom consignment.",
    mega_serv_b4_link: "Value Your Vehicle",

    // Mega Dropdown: Ownership & Finance
    mega_cons_b1_badge: "FINANCING & LEASING",
    mega_cons_b1_title: "Financing & Lease Solutions",
    mega_cons_b1_desc: "Up to 85% vehicle financing, preferential fixed rates partnered with 12 premier banks, confidential approval within 2 hours.",
    mega_cons_b1_link: "Loan Calculator",
    mega_cons_b2_badge: "VIP TEST DRIVE",
    mega_cons_b2_title: "Doorstep Drive & Trackday",
    mega_cons_b2_desc: "Experience vehicles at your private estate or participate in closed-circuit trackdays guided by professional racing coaches.",
    mega_cons_b2_link: "Book VIP Test Drive",
    mega_cons_b3_badge: "RARE ALLOCATIONS",
    mega_cons_b3_title: "Rare Allocations Worldwide",
    mega_cons_b3_desc: "Direct global partner network granting swift priority access to limited allocations: Porsche 911 GT3 RS, Dakar, BMW XM Label Red.",
    mega_cons_b3_link: "Rare Cars Catalog",
    mega_cons_b4_badge: "VIP ADVISORY 1:1",
    mega_cons_b4_title: "Ownership & 1:1 Advisory",
    mega_cons_b4_desc: "Transparent on-road fee itemization, 3-year ownership forecasts, and discrete 1:1 consulting via encrypted channels or private VIP Lounge.",
    mega_cons_b4_link: "VIP Hotline: 1900 8888",

    // Sub-Footer & Modals
    footer_slide: "Report Slides",
    footer_uml: "UML Architecture",
    modal_consult_title: "VIP Consultation & Doorstep Test Drive",
    modal_consult_desc: "A senior CAR:IF advisor will reach out within 15 minutes to arrange your personalized private schedule.",
    modal_btn_submit: "Confirm VIP Booking →",
    modal_loan_title: "VIP Loan & Financing Calculator",
    modal_loan_desc: "Calculate initial capital, monthly installments and flexible preferential interest rates.",
    modal_loan_btn_calc: "Recalculate Estimate",
    modal_loan_btn_apply: "Apply For This Preferential Loan →",

    brands_badge: "BRAND COLLECTION • 75 YEARS OF PORSCHE & BAVARIAN BMW HERITAGE",
    brands_title: "Heritage Brand Collection",
    brands_subtitle: "Where two world-leading automotive philosophies converge: Stuttgart's precision engineering and over a century of Bavarian BMW heritage. Discover the 75-year journey of Porsche sports cars and more than 100 years of BMW M motorsport engineering.",
    hero_badge: "SPECIAL EDITION • 75 YEARS OF PORSCHE & BMW M HERITAGE",
    hero_title: "Heritage Fleet Collection",
    hero_subtitle: "An editorial journey through motorsport history and pure passion for speed. Explore our curated fleet celebrating 75 years of Porsche sports car dreams and legendary BMW M mechanical supremacy.",
    stat_porsche_years: "75 Years",
    stat_porsche_lbl: "Porsche Heritage (1948–2023)",
    stat_mercedes_years: "108+ Years",
    stat_mercedes_lbl: "Bavaria & BMW M Power Heritage",
    stat_fleet_ready: "13 Supercars",
    stat_fleet_ready_lbl: "Ready for Delivery Today",
    stat_satisfaction: "100%",
    stat_satisfaction_lbl: "VIP Experience Commitment",
    catalog_title: "Fleet Ready For Immediate Delivery",
    catalog_subtitle: "Explore 13 pinnacle sports and luxury models. Curated into two distinct categories: Porsche 75-Year Heritage and BMW M High Performance Masterpieces.",
    press_title: "What Prestigious Motoring Press Say",
    press_subtitle: "Authentic evaluations from the world's most discerning and respected automotive journalists.",
    modal_rent_from: "MSRP Price:",
    modal_specs_tab: "Technical Specifications",
    modal_booking_tab: "Purchase & Private Test Drive",
    modal_spec_engine: "Engine:",
    modal_spec_power: "Power Output:",
    modal_spec_trans: "Transmission:",
    modal_spec_drivetrain: "Drivetrain:",
    modal_spec_accel: "0-100 km/h:",
    modal_spec_top: "Top Speed:",
    modal_spec_seats: "Seating:",
    modal_spec_luggage: "Luggage Capacity:",
    modal_spec_location: "Available Delivery Points:",
    modal_spec_location_val: "Da Nang • Hanoi • Ho Chi Minh City",
    form_fullname: "Full Name",
    form_phone: "Phone Number",
    form_date: "Preferred Delivery Date",
    form_city: "Delivery City",
    form_driver: "Ownership Method",
    form_driver_self: "Full payment & immediate delivery",
    form_driver_chauffeur: "VIP financing advisory (up to 85%)",
    form_submit: "Submit VIP Allocation Request",
    fleet_hero_badge: "13 SUPERCARS COLLECTION • GENUINE PORSCHE & BMW",
    fleet_pill_porsche: "Porsche Fleet (7 Cars)",
    fleet_pill_bmw: "BMW Fleet (6 Cars)",
    filter_all: "All (13)",
    filter_porsche: "Porsche Fleet (7)",
    filter_bmw: "BMW Fleet (6)",
    filter_sport: "Supercars & Sports",
    filter_suv: "Luxury SUVs",
    filter_sedan: "Sedan & VIP MPVs",
    filter_electric: "EVs & Hybrids",
    sort_default: "Sort: Default",
    sort_price_asc: "Price: Low to High",
    sort_price_desc: "Price: High to Low",
    sort_power_desc: "Horsepower: Highest",
    fleet_count_text: "13 vehicles ready for delivery",
    fleet_cat_porsche: "CATEGORY 01: PORSCHE COLLECTION (7 CARS)",
    fleet_view_porsche: "View Porsche 75th Showroom →",
    fleet_cat_bmw: "CATEGORY 02: BMW M & LUXURY (6 CARS)",
    fleet_view_bmw: "View BMW M Showroom →",
    press_quote_1: "“The 992-generation Porsche 911 GT3 is the absolute pinnacle of pure analog driving sensation. The 9,000 RPM naturally aspirated powerplant delivers visceral emotion that no other supercar can replicate.”",
    press_quote_2: "“The BMW M4 Competition and BMW XM (2026) deliver untamed driving emotion alongside groundbreaking future technology. German mechanical mastery shines through every apex with explosive M TwinPower Turbo propulsion.”",
    press_quote_3: "“The Porsche Taycan proves that entering the electrified era, Porsche sports car DNA and German millimeter-level precision remain preserved in their purest form.”",
    footer_brand_porsche: "Porsche 75 Years",
    footer_brand_bmw: "BMW Heritage & M Power",
    footer_support_head: "Support & Legal",
    footer_ip: "Intellectual Property & Notice",
    breadcrumb_home: "HOME",
    breadcrumb_brands: "BRANDS",
    bmw_hero_badge: "THE ULTIMATE DRIVING MACHINE • BAVARIAN & M POWER HERITAGE",
    bmw_hero_title: "BMW M & LUXURY MASTERPIECES",
    bmw_hero_desc: "Over a century crafting Sheer Driving Pleasure: Racetrack-bred performance from BMW M Motorsport combined with supreme flagship luxury from the 7 Series & X7. Explore 6 authentic BMW masterworks available at CAR:IF.",
    bmw_btn_explore_porsche: "Explore Porsche Brand →",
    bmw_btn_view_fleet: "View 6 BMW Models ↓",
    bmw_stat_models: "6 Models",
    bmw_stat_models_sub: "Ready for Delivery 24/7",
    bmw_stat_power_sub: "BMW M Hybrid Flagship",
    bmw_stat_accel_sub: "0-100 km/h Record",
    bmw_stat_import_sub: "100% Genuine Import",
    bmw_fleet_title: "BMW M & Luxury Fleet Ready For Experience",
    bmw_fleet_desc: "Comprehensive luxury insurance, white-glove doorstep delivery and 24/7 national roadside assistance included.",
    bmw_fleet_count: "6 Available Cars",
    porsche_hero_badge: "DRIVEN BY DREAMS • 75 YEARS OF PORSCHE HERITAGE",
    porsche_hero_title: "PORSCHE SPORTS CARS & SUPERCARS",
    porsche_hero_desc: "Celebrating 75 years of sports car heritage: From Ferry Porsche's original vision to Le Mans racing glory and the modern electric Taycan. Experience 7 authentic Porsche legends at CAR:IF.",
    porsche_btn_explore_bmw: "Explore BMW Brand →",
    porsche_btn_view_fleet: "View 7 Porsche Supercars ↓",
    porsche_stat_models: "7 Models",
    porsche_stat_models_sub: "Ready for Delivery 24/7",
    porsche_stat_power_sub: "Most Powerful Output",
    porsche_stat_accel_sub: "0-100 km/h Record",
    porsche_stat_import_sub: "100% Genuine Import",
    porsche_fleet_title: "Porsche Fleet Ready For Delivery",
    porsche_fleet_desc: "Comprehensive luxury insurance, white-glove doorstep delivery and 24/7 national roadside assistance included.",
    porsche_fleet_count: "7 Available Cars",
    detail_subnav_overview: "Overview",
    detail_subnav_design: "Design",
    detail_subnav_exterior: "Exterior",
    detail_subnav_interior: "Interior",
    detail_subnav_engine: "Engine",
    detail_subnav_360view: "360° View",
    detail_subnav_interior360: "360° Interior",
    detail_subnav_colors: "Colors",
    detail_subnav_specs: "Specs",
    detail_subnav_reviews: "Reviews",
    detail_subnav_testdrive: "Test Drive",
    detail_subnav_reserve: "Reserve Now",
    detail_optgroup_bmw: "BMW M & Luxury Series (6 Cars)",
    detail_optgroup_porsche: "Porsche Collection (7 Supercars)",
    detail_hero_price_label: "Starting from:",
    detail_btn_testdrive: "Book Test Drive",
    detail_btn_explore: "Explore Details",
    detail_btn_sound_start: "Start Engine",
    detail_btn_sound_stop: "Stop Engine",
    detail_color_title: "Which color looks best?",
    detail_reasons_title: "Key reasons to choose this vehicle",
    detail_engine_title: "Engine",
    detail_engine_top_speed: "Top Speed",
    detail_engine_accel: "Acceleration",
    detail_engine_trans: "Transmission",
    detail_engine_torque: "Max Torque",
    detail_engine_fuel: "Fuel Type",
    detail_engine_gasoline: "Gasoline",
    detail_engine_mild_hybrid: "Gasoline + 48V Mild Hybrid Technology",
    detail_engine_plug_in: "Gasoline + M Hybrid Electric Motor (PHEV)",
    detail_engine_electric: "800V High-Voltage Electric",
    detail_interior_badge: "PANORAMIC CABIN",
    detail_interior_title: "360° Digital Cockpit",
    detail_interior_desc: "Ultra-luxury cabin engineered with driver-focused next-generation curved displays and tactile craftsmanship.",
    detail_interior_drag_hint: "Touch & drag to pan 360-degree luxury interior view",
    detail_specs_title: "Detailed Technical Specifications",
    detail_specs_subtitle: "Comprehensive benchmark engineering data certified by the manufacturer.",
    detail_booking_badge: "VIP ALLOCATION & TEST DRIVE",
    detail_booking_title: "Experience Private Test Drive & Concierge",
    detail_booking_subtitle: "CAR:IF senior concierge will contact you within 15 minutes to arrange private doorstep appointment.",
    detail_form_fullname: "Full Name",
    detail_form_phone: "Phone Number",
    detail_form_city: "City / Delivery Location",
    detail_form_notes: "Notes or Custom Requests",
    detail_form_submit: "Submit VIP Request →",
    loader_badge: "PORSCHE 911 GT3 RS"
  },

  vi: {
    // Nav
    nav_home: "Trang Chủ",
    nav_about: "Về Chúng Tôi",
    nav_fleet: "Đội Xe",
    nav_brands: "Thương Hiệu",
    brands_view_all: "Xem toàn bộ thương hiệu",
    nav_services: "Dịch Vụ",
    nav_lease: "Tư Vấn Mua Xe",
    nav_contact: "Đăng Nhập",

    // Hero
    hero_title_1: "Lái Chiếc Xe Mơ Ước Của Bạn,",
    hero_title_2: "Mọi Lúc, Mọi Nơi",
    hero_desc: "CAR:IF mang đến bộ sưu tập xe sang tuyển chọn, đặt xe nhanh chóng và giao xe tận nơi cho hành trình khó quên.",
    hero_btn_book: "Nhận Báo Giá & Xem Xe",
    hero_btn_browse: "Khám Phá Đội Xe",

    // Section 2: Drive Luxury Live Freedom
    freedom_title_1: "Lái Xe Hạng Sang",
    freedom_title_2: "Sống Trọn Tự Do",
    freedom_desc: "Trải nghiệm showroom mua bán ô tô hạng sang được chế tác vì sự tiện nghi, hiệu năng đỉnh cao và phong cách. Cung cấp các mẫu xe hiện đại, siêu xe thể thao, sedan và chuyên cơ mặt đất cho doanh nhân và doanh nghiệp.",
    stat_cars_num: "500+",
    stat_cars_lbl: "Xe Hạng Sang",
    stat_road_num: "24/7",
    stat_road_lbl: "Cứu Hộ Đường Bộ",
    stat_guarantee_num: "100%",
    stat_guarantee_lbl: "Cam Kết Dịch Vụ",
    stat_pickup_num: "60+",
    stat_pickup_lbl: "Điểm Nhận Xe",
    stat_clients_num: "800+",
    stat_clients_lbl: "Khách Hàng Hài Lòng",

    // Section 3: Find Your Perfect Ride
    perfect_title: "Chọn Chiếc Xe Hoàn Hảo Của Bạn",
    perfect_desc: "Bộ sưu tập tuyển chọn những siêu phẩm Porsche và BMW đỉnh cao. Từ xe thể thao đường đua đến siêu SUV đẳng cấp dẫn đầu.",
    perfect_btn_fleet: "Xem Toàn Bộ Đội Xe",
    fleet_card1_badge: "Vua Đường Đua",
    fleet_card1_title: "Porsche 911 GT3",
    fleet_card1_specs: "502 Mã Lực • 0-100: 3.4s • Động Cơ Flat-6",
    fleet_card1_price: "17.990.000.000 đ",
    fleet_card2_badge: "Biểu Tượng Quyền Lực",
    fleet_card2_title: "BMW XM (2026)",
    fleet_card2_specs: "653 Mã Lực • V8 4.4L M Hybrid • 800 Nm",
    fleet_card2_price: "10.990.000.000 đ",
    fleet_card3_badge: "Mãnh Thú Đường Đua",
    fleet_card3_title: "BMW M4 Competition Coupe (2025)",
    fleet_card3_specs: "510 Mã Lực • 0-100: 3.5s • 3.0L S58 M TwinPower",
    fleet_card3_price: "5.699.000.000 đ",
    fleet_btn_book: "Báo Giá & Xem Xe →",

    // Section 4: Luxury Meets Reliability
    reliability_title: "Đẳng Cấp Thượng Lưu & Sự Tin Cậy",
    reliability_desc: "Chúng tôi kết hợp sự trang nhã của những cỗ máy xa xỉ với trải nghiệm mua bán và sở hữu xe minh bạch, chu đáo nhất.",
    tab_expert: "Chuyên Gia",
    tab_flexible: "Linh Hoạt",
    tab_sanitized: "Vệ Sinh Khử Khuẩn",
    tab_booking: "Đặt Xe Nhanh",
    tab_membership: "Hội Viên VIP",
    radar_learn_more: "Tìm Hiểu Thêm",
    radar_expert_title: "Dịch Vụ Chuyên Gia",
    radar_expert_desc: "Chỉ dẫn tận tâm chuyên nghiệp cho hành trình hoàn hảo",
    radar_flexible_title: "Điều Khoản Linh Hoạt",
    radar_flexible_desc: "Gói tài chính và chính sách sở hữu linh hoạt theo nhu cầu của bạn",
    radar_sanitized_title: "Khử Khuẩn Tuyệt Đối",
    radar_sanitized_desc: "Quy chuẩn vệ sinh và khử khuẩn chuyên sâu trước mỗi chuyến đi",
    radar_booking_title: "Đặt Chỗ Tức Thì",
    radar_booking_desc: "Xác thực hồ sơ trực tuyến chỉ trong 2 phút",
    radar_membership_title: "Hội Viên Độc Quyền",
    radar_membership_desc: "Đặc quyền nhận xe ưu tiên và nâng hạng miễn phí",
    highlight_ins_tag: "BẢO HIỂM",
    highlight_ins_title: "Bảo Hiểm Toàn Diện 100%",
    highlight_ins_desc: "Bồi thường trọn gói • Cứu hộ chính hãng 24/7",
    highlight_deliv_tag: "GIAO XE",
    highlight_deliv_title: "Giao Tận Nơi 60 Phút",
    highlight_deliv_desc: "Bàn giao tại tư dinh & sân bay quốc tế 24/7",
    highlight_clean_tag: "CHẤT LƯỢNG",
    highlight_clean_title: "150 Bước Khử Khuẩn & Kiểm Định",
    highlight_clean_desc: "Chuẩn y khoa Ozone • Kiểm định chính hãng nghiêm ngặt",
    highlight_vip_tag: "ĐẶC QUYỀN",
    highlight_vip_title: "Đặc Quyền Hội Viên VIP",
    highlight_vip_desc: "Ưu tiên phân bổ xe • Trải nghiệm đường đua riêng",
    fleet_ready: "Xem Chi Tiết",
    destinations_badge: "Điểm Đến Đẳng Cấp CAR:IF",

    // Section 5: Cinematic Video Showcase
    picks_badge: "Porsche 911 GT3 RS • Thước Phim Đẳng Cấp",
    picks_title: "Chiêm Ngưỡng Porsche 911 GT3 RS",
    picks_desc: "Trải nghiệm sức mạnh thuần khiết, thiết kế khí động học đỉnh cao và kỹ nghệ đường đua kiêu hãnh của Porsche 911 GT3 RS.",
    picks_btn_book: "Nhận Báo Giá & Xem Xe",
    picks_btn_all: "Xem Tất Cả Xe",

    // Section 6: Simple. Fast. Hassle-Free
    simple_title: "Đơn Giản. Nhanh Chóng. Tiện Lợi",
    simple_desc: "Trải nghiệm quy trình tư vấn báo giá và đón tiếp xem xe chuyên nghiệp tại showroom chính hãng.",
    simple_btn_start: "Báo Giá & Hẹn Xem Xe",
    step_1_title: "Khám Phá Xe",
    step_1_desc: "Chọn lựa từ bộ sưu tập xe cao cấp",
    step_2_title: "Chọn Mẫu Xe",
    step_2_desc: "Tìm thấy chiếc xe ưng ý nhất",
    step_3_title: "Chọn Thời Gian",
    step_3_desc: "Thiết lập thời gian & điểm giao xe",
    step_4_title: "Thêm Tiện Ích",
    step_4_desc: "Tùy chỉnh thêm tài xế riêng VIP",
    step_5_title: "Xác Nhận Đặt Chỗ",
    step_5_desc: "Đảm bảo lịch trình an toàn tuyệt đối",
    step_6_title: "Nhận Xe & Lên Đường",
    step_6_desc: "Nhận chìa khóa và tận hưởng cung đường",

    // Section 7: Trusted by Thousands
    trusted_title: "Hàng Ngàn Khách Hàng Tin Tưởng",
    trusted_desc: "Trải nghiệm chân thực từ những chủ nhân xe sang. Khám phá lý do hàng ngàn khách hàng trao gửi niềm tin cho sự chuyên nghiệp và đẳng cấp của CAR:IF.",
    testimonial_1_text: "Tư vấn 1:1 cực kỳ chuyên nghiệp từ khâu chọn cấu hình 3D đến ngày nhận xe tại showroom Đà Nẵng. Chiếc Porsche 911 GT3 (992) bàn giao chuẩn từng chi tiết, bảng tính lăn bánh và đăng ký biển số xong gọn trong một buổi sáng.",
    testimonial_1_author: "Minh Quân Nguyễn",
    testimonial_1_city: "Đà Nẵng • Porsche 911 GT3 (992)",
    testimonial_2_text: "Ấn tượng nhất là Studio 3D cho phép xoay nội thất và đổi màu sơn trực tiếp trước khi chốt xe. Sau khi đặt lịch trên web, vài giây sau mình đã nhận được email báo giá lăn bánh chi tiết tại TP.HCM cho chiếc Taycan Turbo S.",
    testimonial_2_author: "Thanh Thảo Lê",
    testimonial_2_city: "TP. Hồ Chí Minh • Porsche Taycan Turbo S",
    testimonial_3_text: "Tham khảo nhiều đại lý nhưng CAR:IF làm việc rõ ràng và nhanh gọn nhất. Lịch hẹn xem BMW M4 Competition tại Hà Nội được xác nhận tức thì, kỹ thuật viên nắm rất chắc về M xDrive và phanh gốm Carbon.",
    testimonial_3_author: "Hoàng Nam Trần",
    testimonial_3_city: "Hà Nội • BMW M4 Competition",
    testimonial_4_text: "Gia đình mình chọn BMW X7 M60i cho những chuyến đi xa. Không gian Cigar Lounge riêng tư lúc bàn giao xe cùng dịch vụ chăm sóc hậu mãi 24/7 thực sự khác biệt hoàn toàn so với showroom truyền thống.",
    testimonial_4_author: "Quốc Bảo Phạm",
    testimonial_4_city: "TP. Hồ Chí Minh • BMW X7 M60i",
    testimonial_5_text: "Mình rất thích cách web tính sẵn trả góp và lệ phí trước bạ theo từng tỉnh thành rất minh bạch. Chuyên viên hỗ trợ mình phối cấu hình Porsche Macan GTS và bàn giao đúng lịch hẹn.",
    testimonial_5_author: "Ngọc Ánh Đặng",
    testimonial_5_city: "Hà Nội • Porsche Macan GTS",
    testimonial_6_text: "Quy trình kiểm định 150 điểm và bàn giao chiếc Porsche 911 Dakar đạt chuẩn quốc tế. Mọi hồ sơ nhập khẩu và kiểm tra số khung VIN đều được công khai rõ ràng ngay từ buổi tư vấn đầu tiên.",
    testimonial_6_author: "Daniel Roberts",
    testimonial_6_city: "Singapore • Porsche 911 Dakar",

    // Section 8: Dedicated Footer Section
    footer_links_head: "Liên Kết",
    footer_contact: "Liên Hệ",
    footer_support: "Diễn Đàn Hỗ Trợ",
    footer_trial: "Đăng Ký Lái Thử",
    footer_careers: "Tuyển Dụng",
    footer_blog: "Góc Tin Tức",
    footer_affiliates: "Đối Tác Đại Lý",
    footer_eula: "Hợp Đồng Mua Bán Xe",
    footer_privacy: "Chính Sách Bảo Mật",
    footer_terms: "Điều Khoản Sử Dụng",
    footer_rights: "© 2026 CAR:IF Luxury Automotive. Bản quyền đã được bảo lưu.",
    footer_designed: "Thiết kế & phát triển bởi CAR:IF. Toàn bộ bản quyền được bảo lưu.",
    // Mega Dropdown: About Us
    mega_about_b1_badge: "DI SẢN & SỨ MỆNH",
    mega_about_b1_title: "Di Sản & Sứ Mệnh",
    mega_about_b1_desc: "Hơn một thập kỷ kiến tạo chuẩn mực mua sắm ô tô thượng lưu. Tôn vinh hai di sản cơ khí vĩ đại: Porsche Motorsport và BMW M Power.",
    mega_about_b1_link: "Khám Phá Di Sản",
    mega_about_b2_badge: "KIỂM ĐỊNH 150 ĐIỂM",
    mega_about_b2_title: "Kiểm Định 150 Điểm",
    mega_about_b2_desc: "100% xe trải qua quy trình kiểm tra khắt khe chuẩn quốc tế bằng máy chẩn đoán chính hãng PIWIS & ISTA, bảo đảm nguyên bản từng chi tiết.",
    mega_about_b2_link: "Quy Trình Kiểm Tra",
    mega_about_b3_badge: "KHÔNG GIAN TRƯNG BÀY 3D",
    mega_about_b3_title: "Kiến Trúc & Studio 3D",
    mega_about_b3_desc: "Không gian trưng bày vô cực tối giản diện tích 3.500m², quầy Cigar Lounge riêng tư và Studio 3D thời gian thực tương tác 360 độ độc bản.",
    mega_about_b3_link: "Trải Nghiệm Studio 3D",
    mega_about_b4_badge: "QUẢN GIA SIÊU XE 1:1",
    mega_about_b4_title: "Quản Gia Siêu Xe 1:1",
    mega_about_b4_desc: "Đội ngũ chuyên gia được đào tạo tại Đức đồng hành trọn đời cùng chủ nhân xe: đăng ký biển VIP, cứu hộ chuyên dụng 24/7 và dịch vụ tại gia.",
    mega_about_b4_link: "Liên Hệ Cố Vấn VIP",

    // Mega Dropdown: Services
    mega_serv_b1_badge: "BẢO DƯỠNG CHUẨN HÃNG",
    mega_serv_b1_title: "Bảo Dưỡng Chuyên Sâu",
    mega_serv_b1_desc: "Cầu nâng âm sàn cao cấp, phần mềm quét mã lỗi chính hãng PIWIS 3 & BMW ISTA/D, 100% linh kiện và dầu nhờn OEM nhập khẩu.",
    mega_serv_b1_link: "Chi Tiết Dịch Vụ",
    mega_serv_b2_badge: "VẬN CHUYỂN KHÉP KÍN",
    mega_serv_b2_title: "Giao Xe Khép Kín 60 Phút",
    mega_serv_b2_desc: "Xe thùng kín thủy lực chuyên dụng phủ nhung, bảo hiểm 100% giá trị xe, giao tận nơi tại tư gia, biệt thự hoặc sân bay trên toàn quốc.",
    mega_serv_b2_link: "Đội Xe Vận Chuyển",
    mega_serv_b3_badge: "CHĂM SÓC & PPF CAO CẤP",
    mega_serv_b3_title: "Ceramic 9H & Phim PPF",
    mega_serv_b3_desc: "Dán phim PPF tự phục hồi vết xước của Mỹ, phủ ceramic bóng gương kháng nước, nâng cấp mâm rèn forged, pô Akrapovic và bodykit carbon.",
    mega_serv_b3_link: "Gói Detailing VIP",
    mega_serv_b4_badge: "THU ĐỔI & KÝ GỬI",
    mega_serv_b4_title: "Thu Cũ Đổi Mới & Ký Gửi",
    mega_serv_b4_desc: "Định giá minh bạch theo thuật toán thị trường trong 15 phút, giải ngân trong ngày, nhận ký gửi siêu xe tại showroom phòng kính an ninh tối mật.",
    mega_serv_b4_link: "Định Giá Xe Của Bạn",

    // Mega Dropdown: Ownership & Finance
    mega_cons_b1_badge: "TÀI CHÍNH ĐỘC BẢN",
    mega_cons_b1_title: "Gói Vay Tài Chính Ưu Đãi",
    mega_cons_b1_desc: "Hỗ trợ vay đến 85% giá trị xe, lãi suất ưu đãi cố định liên kết cùng 12 ngân hàng hàng đầu, duyệt hồ sơ bảo mật trong 2 giờ.",
    mega_cons_b1_link: "Bảng Tính Trả Góp",
    mega_cons_b2_badge: "LÁI THỬ TẬN NƠI",
    mega_cons_b2_title: "Lái Thử Tận Nơi & Trackday",
    mega_cons_b2_desc: "Trải nghiệm xe tại tư gia hoặc tham gia các sự kiện chạy thử trên trường đua khép kín cùng huấn luyện viên lái xe thể thao chuyên nghiệp.",
    mega_cons_b2_link: "Đặt Lịch Lái Thử VIP",
    mega_cons_b3_badge: "SUẤT ĐẶT XE HIẾM",
    mega_cons_b3_title: "Săn Đặt Bản Giới Hạn",
    mega_cons_b3_desc: "Mạng lưới đối tác toàn cầu cho phép tiếp cận nhanh nhất các suất đặt xe giới hạn: Porsche 911 GT3 RS, Dakar, BMW XM Label Red.",
    mega_cons_b3_link: "Danh Mục Xe Hiếm",
    mega_cons_b4_badge: "TƯ VẤN 1:1 RIÊNG TƯ",
    mega_cons_b4_title: "Dự Toán & Tư Vấn 1:1",
    mega_cons_b4_desc: "Bảng kê minh bạch thuế phí lăn bánh, chi phí vận hành 3 năm và hỗ trợ tư vấn trực tiếp qua kênh bảo mật cao cấp hoặc tại VIP Lounge.",
    mega_cons_b4_link: "Hotline VIP: 1900 8888",

    // Sub-Footer & Modals
    footer_slide: "Slide Báo Cáo",
    footer_uml: "Sơ Đồ UML",
    modal_consult_title: "Nhận Báo Giá & Hẹn Xem Xe Tại Đại Lý",
    modal_consult_desc: "Hệ thống sẽ gửi bảng tạm tính chi phí lăn bánh qua Gmail và sắp xếp chuyên viên đón tiếp Quý khách tại Showroom đã chọn.",
    modal_btn_submit: "Gửi Yêu Cầu Báo Giá & Đặt Lịch Hẹn",
    modal_loan_title: "Bảng Tính Trả Góp & Ước Tính Lãi Suất VIP",
    modal_loan_desc: "Dự toán vốn ban đầu, số tiền trả hàng tháng và lãi suất ưu đãi linh hoạt.",
    modal_loan_btn_calc: "Tính Lại Dự Toán",
    modal_loan_btn_apply: "Đăng Ký Hồ Sơ Vay Ưu Đãi Này →",

    brands_badge: "BỘ SƯU TẬP THƯƠNG HIỆU • KỶ NIỆM 75 NĂM PORSCHE & DI SẢN BAVARIA BMW",
    brands_title: "Bộ Sưu Tập Thương Hiệu Di Sản",
    brands_subtitle: "Nơi hai triết lý chế tác siêu xe hàng đầu thế giới hội tụ: Sức mạnh cơ khí chính xác từ Stuttgart và di sản hơn một thế kỷ của biểu tượng cánh quạt xanh xứ Bavaria BMW. Khám phá hành trình di sản kỷ niệm 75 năm Porsche và hơn 100 năm di sản thể thao và công nghệ BMW.",
    hero_badge: "PHIÊN BẢN ĐẶC BIỆT • KỶ NIỆM 75 NĂM PORSCHE & DI SẢN BMW M",
    hero_title: "Đội Xe Kỷ Niệm Di Sản",
    hero_subtitle: "Chuyến hành trình báo chí qua dòng thời gian và khát vọng tốc độ. Khám phá bộ sưu tập siêu xe tinh tuyển kỷ niệm 75 năm giấc mơ xe thể thao Porsche và di sản cơ khí đỉnh cao BMW M Power.",
    stat_porsche_years: "75 Năm",
    stat_porsche_lbl: "Di Sản Porsche (1948–2023)",
    stat_mercedes_years: "108+ Năm",
    stat_mercedes_lbl: "Di Sản Bavaria & BMW M Power",
    stat_fleet_ready: "13 Siêu Xe",
    stat_fleet_ready_lbl: "Sẵn Sàng Giao Ngay Hôm Nay",
    stat_satisfaction: "100%",
    stat_satisfaction_lbl: "Cam Kết Trải Nghiệm Thượng Lưu",
    catalog_title: "Danh Mục Xe Sẵn Sàng Giao Ngay",
    catalog_subtitle: "Khám phá 13 dòng xe thể thao và hạng sang đỉnh cao. Được chia riêng biệt thành 2 mục: Bộ sưu tập siêu xe Porsche 75 năm và Tuyệt tác công nghệ và hiệu năng BMW M.",
    press_title: "Báo Chí & Tạp Chí Danh Tiếng Nói Gì?",
    press_subtitle: "Đánh giá chân thực từ những cây bút ô tô khắt khe và uy tín hàng đầu thế giới.",
    modal_rent_from: "Giá niêm yết:",
    modal_specs_tab: "Thông Số Kỹ Thuật",
    modal_booking_tab: "Đăng Ký Mua Xe & Lái Thử",
    modal_spec_engine: "Khối Động Cơ:",
    modal_spec_power: "Công Suất:",
    modal_spec_trans: "Hộp Số:",
    modal_spec_drivetrain: "Hệ Dẫn Động:",
    modal_spec_accel: "Tăng Tốc 0-100:",
    modal_spec_top: "Tốc Độ Tối Đa:",
    modal_spec_seats: "Số Chỗ Ngồi:",
    modal_spec_luggage: "Khoang Hành Lý:",
    modal_spec_location: "Điểm Nhận Xe Sẵn Có:",
    modal_spec_location_val: "Đà Nẵng • Hà Nội • TP. Hồ Chí Minh",
    form_fullname: "Họ và Tên Quý Khách",
    form_phone: "Số Điện Thoại Liên Hệ",
    form_date: "Ngày Nhận Xe Dự Kiến",
    form_city: "Thành Phố Nhận Xe",
    form_driver: "Hình Thức Sở Hữu",
    form_driver_self: "Thanh toán 100% nhận xe ngay",
    form_driver_chauffeur: "Tư vấn gói tài chính trả góp ưu đãi VIP",
    form_submit: "Gửi Yêu Cầu Giữ Xe Ngay",
    fleet_hero_badge: "BỘ SƯU TẬP 13 SIÊU XE • PORSCHE & BMW CHÍNH HÃNG",
    fleet_pill_porsche: "Mục Porsche (7 Xe)",
    fleet_pill_bmw: "Mục BMW (6 Xe)",
    filter_all: "Tất Cả (13)",
    filter_porsche: "Mục Porsche (7)",
    filter_bmw: "Mục BMW (6)",
    filter_sport: "Siêu Xe & Thể Thao",
    filter_suv: "SUV Hạng Sang",
    filter_sedan: "Sedan & MPV VIP",
    filter_electric: "Xe Điện & Hybrid",
    sort_default: "Sắp xếp: Mặc định",
    sort_price_asc: "Giá bán: Thấp đến Cao",
    sort_price_desc: "Giá bán: Cao đến Thấp",
    sort_power_desc: "Mã lực: Cao nhất",
    fleet_count_text: "13 xe sẵn sàng giao",
    fleet_cat_porsche: "BỘ SƯU TẬP PORSCHE (7 XE)",
    fleet_view_porsche: "Xem Showroom Porsche 75 Năm →",
    fleet_cat_bmw: "BỘ SƯU TẬP BMW M & LUXURY (6 XE)",
    fleet_view_bmw: "Xem Showroom BMW M →",
    press_quote_1: "“Porsche 911 GT3 thế hệ 992 là đỉnh cao tuyệt đối của cảm giác lái cơ khí thuần khiết. Động cơ hút khí tự nhiên 9.000 vòng/phút đem lại xúc cảm mà không một siêu xe nào khác có thể sao chép.”",
    press_quote_2: "“BMW M4 Competition và BMW XM (2026) mang lại xác cảm cầm lái thuần khiết và công nghệ tương lai vượt bậc. Tinh hoa cơ khí nước Đức thể hiện trong từng góc cua và sự bùng nổ của khối động cơ M TwinPower Turbo.”",
    press_quote_3: "“Porsche Taycan chứng minh rằng bước sang kỉ nguyên điện hoá, ADN thể thao và sự chính xác đến từng milimet của người Đức vẫn được gia giữ vẹn nguyên.”",
    footer_brand_porsche: "75 Năm Porsche",
    footer_brand_bmw: "Di Sản BMW",
    footer_support_head: "Hỗ Trợ & Pháp Lý",
    footer_ip: "Sở Hữu Trí Tuệ & Bản Quyền",
    breadcrumb_home: "TRANG CHỦ",
    breadcrumb_brands: "THƯƠNG HIỆU",
    bmw_hero_badge: "THE ULTIMATE DRIVING MACHINE • DI SẢN BAVARIA & M POWER",
    bmw_hero_title: "DANH MỤC TUYỆT PHẨM BMW M & LUXURY",
    bmw_hero_desc: "Hơn một thế kỷ kiến tạo niềm vui cầm lái thuần khiết (Sheer Driving Pleasure): Sức mạnh đường đua đỉnh cao từ BMW M Motorsport song hành cùng sự xa hoa tột bậc của dòng Flagship 7 Series & X7. Khám phá 6 siêu phẩm BMW chính hãng đang có mặt tại CAR:IF.",
    bmw_btn_explore_porsche: "Khám phá thương hiệu Porsche →",
    bmw_btn_view_fleet: "Xem 6 Siêu Phẩm BMW ↓",
    bmw_stat_models: "6 Mẫu Xe",
    bmw_stat_models_sub: "Sẵn Sàng Giao Ngay 24/7",
    bmw_stat_power_sub: "BMW M Hybrid Flagship",
    bmw_stat_accel_sub: "Kỷ Lục Tăng Tốc 0-100 km/h",
    bmw_stat_import_sub: "Chính Hãng Nhập Khẩu",
    bmw_fleet_title: "Danh Sách Mẫu Xe BMW M & Luxury Sẵn Sàng Trải Nghiệm",
    bmw_fleet_desc: "Bao gồm đầy đủ bảo hiểm cao cấp, giao xe tận nơi và hỗ trợ cứu hộ 24/7 toàn quốc.",
    bmw_fleet_count: "6 Xe Sẵn Có",
    porsche_hero_badge: "DRIVEN BY DREAMS • DI SẢN 75 NĂM PORSCHE",
    porsche_hero_title: "DANH MỤC SIÊU XE PORSCHE",
    porsche_hero_desc: "Kỷ niệm 75 năm di sản xe thể thao: Từ tầm nhìn nguyên bản của Ferry Porsche đến vinh quang trường đua Le Mans và siêu xe thuần điện Taycan. Trải nghiệm 7 huyền thoại Porsche chính hãng tại CAR:IF.",
    porsche_btn_explore_bmw: "Khám phá thương hiệu BMW →",
    porsche_btn_view_fleet: "Xem 7 Siêu Xe Porsche ↓",
    porsche_stat_models: "7 Mẫu Xe",
    porsche_stat_models_sub: "Sẵn Sàng Giao Ngay 24/7",
    porsche_stat_power_sub: "Công Suất Mạnh Mẽ Nhất",
    porsche_stat_accel_sub: "Kỷ Lục Tăng Tốc 0-100 km/h",
    porsche_stat_import_sub: "Chính Hãng Nhập Khẩu",
    porsche_fleet_title: "Danh Sách Mẫu Xe Porsche Sẵn Sàng",
    porsche_fleet_desc: "Bao gồm đầy đủ bảo hiểm cao cấp, giao xe tận nơi và hỗ trợ cứu hộ 24/7 toàn quốc.",
    porsche_fleet_count: "7 Xe Sẵn Có",
    detail_subnav_overview: "Tổng quan",
    detail_subnav_design: "Thiết kế",
    detail_subnav_exterior: "Ngoại thất",
    detail_subnav_interior: "Nội thất",
    detail_subnav_engine: "Động cơ",
    detail_subnav_360view: "360view car",
    detail_subnav_interior360: "Nội thất 360°",
    detail_subnav_colors: "Màu sắc",
    detail_subnav_specs: "Thông số",
    detail_subnav_reviews: "Đánh giá",
    detail_subnav_testdrive: "Lái Thử",
    detail_subnav_reserve: "Đặt Cọc",
    detail_optgroup_bmw: "BMW M & Luxury Series (6 Xe)",
    detail_optgroup_porsche: "Porsche Collection (7 Siêu Xe)",
    detail_hero_price_label: "Giá từ:",
    detail_btn_testdrive: "Đăng ký lái thử",
    detail_btn_explore: "Khám phá chi tiết",
    detail_btn_sound_start: "Khởi Động Động Cơ",
    detail_btn_sound_stop: "Tắt Tiếng Động Cơ",
    detail_color_title: "Màu nào trông đẹp nhất?",
    detail_reasons_title: "Lý do chính để chọn xe này",
    detail_engine_title: "Động cơ",
    detail_engine_top_speed: "Vận tốc tối đa",
    detail_engine_accel: "Gia tốc",
    detail_engine_trans: "Hộp số",
    detail_engine_torque: "Mô-men xoắn cực đại",
    detail_engine_fuel: "Loại nhiên liệu",
    detail_engine_gasoline: "Xăng",
    detail_engine_mild_hybrid: "Xăng + Công nghệ trợ lực điện 48V (Mild Hybrid)",
    detail_engine_plug_in: "Xăng + Mô-tơ điện M Hybrid (PHEV)",
    detail_engine_electric: "Điện cao áp 800V",
    detail_interior_badge: "KHOANG LÁI TOÀN CẢNH",
    detail_interior_title: "Khoang Lái Kỹ Thuật Số 360°",
    detail_interior_desc: "Không gian nội thất thượng lưu kết hợp màn hình cong đồ sộ và vật liệu thủ công tinh xảo.",
    detail_interior_drag_hint: "Chạm và kéo để xoay 360 độ góc nhìn nội thất cao cấp",
    detail_specs_title: "Bảng Thông Số Kỹ Thuật Chi Tiết",
    detail_specs_subtitle: "Toàn bộ thông số hiệu năng chuẩn mực được chứng nhận bởi hãng xe.",
    detail_booking_badge: "ĐẶT XE & LÁI THỬ VIP",
    detail_booking_title: "Đăng Ký Trải Nghiệm Lái Thử & Tư Vấn VIP",
    detail_booking_subtitle: "Chuyên viên cố vấn cao cấp của CAR:IF sẽ liên hệ lại trong vòng 15 phút để sắp xếp lịch trình riêng tư.",
    detail_form_fullname: "Họ và Tên Quý Khách",
    detail_form_phone: "Số Điện Thoại Liên Hệ",
    detail_form_city: "Thành Phố / Địa Điểm Nhận Xe",
    detail_form_notes: "Ghi Chú Hoặc Địa Điểm Nhận Xe",
    detail_form_submit: "Xác Nhận Đăng Ký Cố Vấn VIP →",
    loader_badge: "PORSCHE 911 GT3 RS"
  }
};

// RADAR DIAL TAB DATA
const radarTabData = {
  expert: {
    titleEn: "Expert Service",
    titleVi: "Dịch Vụ Chuyên Gia",
    descEn: "Professional guidance for your perfect ride",
    descVi: "Chỉ dẫn tận tâm chuyên nghiệp cho hành trình hoàn hảo",
    img: "./assets/images/showroom/porsche_992_gts_cropped.png",
    nodeIndex: "01 / 05",
    rotationDeg: -55
  },
  flexible: {
    titleEn: "Flexible Terms",
    titleVi: "Điều Khoản Linh Hoạt",
    descEn: "Custom acquisition and financing options tailored to your lifestyle",
    descVi: "Gói tài chính và chính sách sở hữu linh hoạt theo nhu cầu của bạn",
    img: "./assets/images/showroom/Porches Taycan.png",
    nodeIndex: "02 / 05",
    rotationDeg: -28
  },
  sanitized: {
    titleEn: "100% Sanitized",
    titleVi: "Khử Khuẩn Tuyệt Đối",
    descEn: "Hospital-grade detailing before every journey",
    descVi: "Quy chuẩn vệ sinh và khử khuẩn chuyên sâu trước mỗi chuyến đi",
    img: "./assets/images/showroom/bmw_i7_xdrive60.png",
    nodeIndex: "03 / 05",
    rotationDeg: 0
  },
  booking: {
    titleEn: "Instant Booking",
    titleVi: "Đặt Chỗ Tức Thì",
    descEn: "Fast mobile approval with 2-minute verification",
    descVi: "Xác thực hồ sơ trực tuyến chỉ trong 2 phút",
    img: "./assets/images/showroom/bmw_xm_label_red.png",
    nodeIndex: "04 / 05",
    rotationDeg: 28
  },
  membership: {
    titleEn: "VIP Membership",
    titleVi: "Hội Viên Độc Quyền",
    descEn: "Unlock priority delivery and complimentary upgrades",
    descVi: "Đặc quyền nhận xe ưu tiên và nâng hạng miễn phí",
    img: "./assets/images/showroom/porsche_992_gts_cropped.png",
    nodeIndex: "05 / 05",
    rotationDeg: 55
  }
};

document.addEventListener('DOMContentLoaded', () => {
  // 1. DOM REFERENCES
  const themeSwitchBtn = document.getElementById('themeSwitchBtn');
  const btnLangEn = document.getElementById('btnLangEn');
  const btnLangVi = document.getElementById('btnLangVi');

  // 2. THEME & LANGUAGE HELPERS
  function applyTheme(theme) {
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
    const dict = translations[lang] || translations.en;
    document.querySelectorAll('[data-i18n]').forEach(el => {
      const key = el.getAttribute('data-i18n');
      if (dict[key]) {
        if (key === 'nav_contact') {
          if (window.CarifAuth && window.CarifAuth.getUser()) {
            return;
          }
        }
        if (key === 'freedom_desc') {
          el.setAttribute('data-fulltext', dict[key]);
          if (typeof window.triggerTypewriterFreedomDesc === 'function') {
            window.triggerTypewriterFreedomDesc();
          } else {
            el.textContent = dict[key];
          }
        } else {
          el.textContent = dict[key];
          if (el.classList.contains('matrix-stat-counter')) {
            el.setAttribute('data-target', dict[key]);
          }
        }
      }
    });

    // Update active radar card text (title & desc)
    const activeTab = document.querySelector('.radar-tab-btn.active');
    const tabKey = activeTab ? activeTab.getAttribute('data-tab') : 'expert';
    const data = radarTabData[tabKey] || radarTabData.expert;
    const cardTitleEl = document.getElementById('radarCardTitle');
    const cardDescEl = document.getElementById('radarCardDesc');
    if (cardTitleEl) {
      cardTitleEl.setAttribute('data-i18n', `radar_${tabKey}_title`);
      cardTitleEl.textContent = lang === 'vi' ? data.titleVi : data.titleEn;
    }
    if (cardDescEl) {
      cardDescEl.setAttribute('data-i18n', `radar_${tabKey}_desc`);
      cardDescEl.textContent = lang === 'vi' ? data.descVi : data.descEn;
    }

    if (btnLangEn && btnLangVi) {
      if (lang === 'vi') {
        btnLangVi.classList.add('active');
        btnLangEn.classList.remove('active');
      } else {
        btnLangEn.classList.add('active');
        btnLangVi.classList.remove('active');
      }
    }

    // =========================================================================
    // DYNAMIC RUNTIME TRANSLATOR FOR DETAIL PAGES, BRAND PAGES & FLEET
    // =========================================================================
    try {
      // Hero Section Banner CTAs & Price Labels
      const heroPriceDisplay = document.getElementById('heroPriceDisplay');
      if (heroPriceDisplay && heroPriceDisplay.previousElementSibling) {
        heroPriceDisplay.previousElementSibling.textContent = lang === 'en' ? 'Starting from:' : 'Giá từ:';
      }
      const heroTestDriveBtn = document.querySelector('#overview a[href="#testdrive"], .hero-cta-btn');
      if (heroTestDriveBtn) heroTestDriveBtn.textContent = lang === 'en' ? 'Book Test Drive' : 'Đăng ký lái thử';

      // 5. Sound Button Text
      const soundText = document.getElementById('engineSoundText');
      if (soundText) {
        const isPlaying = window.isEngineAudioPlaying;
        if (isPlaying) {
          soundText.textContent = lang === 'en' ? 'Stop Engine Sound' : 'Tắt Tiếng Động Cơ';
        } else {
          soundText.textContent = lang === 'en' ? 'Start Engine' : 'Khởi Động Động Cơ';
        }
      }

      // 6. Color / 3D Configurator Headings
      document.querySelectorAll('h2, h3').forEach(h => {
        const txt = h.textContent.trim();
        if (txt === 'Màu nào trông đẹp nhất?' || txt === 'Which color looks best?') {
          h.textContent = lang === 'en' ? 'Which color looks best?' : 'Màu nào trông đẹp nhất?';
        } else if (txt.startsWith('Lý do chính để chọn') || txt.startsWith('Key reasons to choose')) {
          const carPart = txt.replace('Lý do chính để chọn', '').replace('Key reasons to choose', '').replace('này', '').replace('this vehicle', '').trim();
          h.textContent = lang === 'en' ? `Key reasons to choose ${carPart || 'this vehicle'}` : `Lý do chính để chọn ${carPart || 'xe này'}`;
        }
      });

      // 7. Engine Showcase Specs (Labels & Values)
      const engineHeaders = document.querySelectorAll('#engineShowcaseSection h2, #dongco h2, section[id*="engine"] h2');
      engineHeaders.forEach(eh => {
        if (eh.textContent.trim() === 'Động cơ' || eh.textContent.trim() === 'Engine') {
          eh.textContent = lang === 'en' ? 'Engine' : 'Động cơ';
        }
      });

      // Translate labels inside engine specs cards
      const specLabelPairs = [
        ['Vận tốc tối đa', 'Top Speed'],
        ['Gia tốc', 'Acceleration'],
        ['Hộp số', 'Transmission'],
        ['Mô-men xoắn cực đại', 'Max Torque'],
        ['Loại nhiên liệu', 'Fuel Type'],
        ['Xăng', 'Gasoline'],
        ['Xăng + Công nghệ trợ lực điện 48V (Mild Hybrid)', 'Gasoline + 48V Mild Hybrid Technology'],
        ['Xăng + Mô-tơ điện M Hybrid (PHEV)', 'Gasoline + M Hybrid Electric Motor (PHEV)'],
        ['Điện cao áp 800V', '800V High-Voltage Electric']
      ];
      document.querySelectorAll('#engineShowcaseSection, #dongco, section[id*="engine"]').forEach(sec => {
        sec.querySelectorAll('div, span, p').forEach(el => {
          if (el.children.length === 0) {
            const raw = el.textContent.trim();
            for (const [viText, enText] of specLabelPairs) {
              if (raw === viText && lang === 'en') {
                el.textContent = enText;
              } else if (raw === enText && lang === 'vi') {
                el.textContent = viText;
              }
            }
            if (raw.includes('để đạt 100 km/h') && lang === 'en') {
              el.textContent = raw.replace('trong', 'in').replace('để đạt 100 km/h', '0-100 km/h');
            } else if (raw.includes('0-100 km/h') && raw.includes('in ') && lang === 'vi') {
              el.textContent = raw.replace('in ', 'trong ').replace('0-100 km/h', 'để đạt 100 km/h');
            }
          }
        });
      });

      // 8. Interior 360 Panorama Headings
      const intTitle = document.getElementById('interiorViewTitle');
      if (intTitle) {
        if (lang === 'en') intTitle.textContent = '360° DIGITAL COCKPIT';
        else intTitle.textContent = 'KHOANG LÁI KỸ THUẬT SỐ 360°';
      }
      const intDesc = document.getElementById('interiorViewDesc');
      if (intDesc) {
        if (lang === 'en') intDesc.textContent = 'Ultra-luxury cabin engineered with next-generation curved displays and tactile craftsmanship.';
        else intDesc.textContent = 'Không gian nội thất thượng lưu kết hợp màn hình cong đồ sộ và vật liệu thủ công tinh xảo.';
      }

      // 9. Fleet Filter Buttons & Sort Options
      document.querySelectorAll('.fleet-filter-btn').forEach(btn => {
        const f = btn.getAttribute('data-filter');
        if (f === 'all') btn.textContent = lang === 'en' ? 'All (13)' : 'Tất Cả (13)';
        else if (f === 'porsche') btn.textContent = lang === 'en' ? 'Porsche Fleet (7)' : 'Mục Porsche (7)';
        else if (f === 'bmw') btn.textContent = lang === 'en' ? 'BMW Fleet (6)' : 'Mục BMW (6)';
        else if (f === 'sport') btn.textContent = lang === 'en' ? 'Supercars & Sports' : 'Siêu Xe & Thể Thao';
        else if (f === 'suv') btn.textContent = lang === 'en' ? 'Luxury SUVs' : 'SUV Hạng Sang';
        else if (f === 'sedan') btn.textContent = lang === 'en' ? 'Sedan & VIP MPVs' : 'Sedan & MPV VIP';
        else if (f === 'electric') btn.textContent = lang === 'en' ? 'EVs & Hybrids' : 'Xe Điện & Hybrid';
      });

      const sortSelect = document.getElementById('fleetSortSelect');
      if (sortSelect) {
        Array.from(sortSelect.options).forEach(opt => {
          if (opt.value === 'default') opt.textContent = lang === 'en' ? 'Sort: Default' : 'Sắp xếp: Mặc định';
          else if (opt.value === 'price_asc') opt.textContent = lang === 'en' ? 'Price: Low to High' : 'Giá bán: Thấp đến Cao';
          else if (opt.value === 'price_desc') opt.textContent = lang === 'en' ? 'Price: High to Low' : 'Giá bán: Cao đến Thấp';
          else if (opt.value === 'power_desc') opt.textContent = lang === 'en' ? 'Horsepower: Highest' : 'Mã lực: Cao nhất';
        });
      }

      const searchInput = document.getElementById('fleetSearchInput');
      if (searchInput) {
        searchInput.placeholder = lang === 'en' ? 'Search by car name, engine, or horsepower...' : 'Tìm theo tên xe, mã động cơ, công suất...';
      }

      // 10. Brand Pages Elements (BMW & Porsche)
      document.querySelectorAll('.brand-hero-title, h1').forEach(h => {
        const txt = h.textContent.trim();
        if (txt.includes('DANH MỤC TUYỆT PHẨM BMW') || txt.includes('BMW M & LUXURY MASTERPIECES')) {
          h.innerHTML = lang === 'en' ? 'BMW M & LUXURY <span class="text-blue-500">MASTERPIECES</span>' : 'DANH MỤC TUYỆT PHẨM <span class="text-blue-500">BMW M & LUXURY</span>';
        } else if (txt.includes('DANH MỤC SIÊU XE PORSCHE') || txt.includes('PORSCHE SPORTS CARS & SUPERCARS')) {
          h.innerHTML = lang === 'en' ? 'PORSCHE <span class="text-red-500">SPORTS CARS & SUPERCARS</span>' : 'DANH MỤC SIÊU XE <span class="text-red-500">PORSCHE</span>';
        }
      });
    } catch (err) {
      console.warn('CAR:IF localization helper notice:', err);
    }

    // Call comprehensive detail pages internationalization engine
    if (typeof window.translateDetailPage === 'function') {
      try {
        window.translateDetailPage(lang);
      } catch (e) {
        console.warn('translateDetailPage error:', e);
      }
    }
  }

  // 3. STATE INITIALIZATION
  let currentLang = localStorage.getItem('dream_drive_lang') || 'en';
  let currentTheme = localStorage.getItem('dream_drive_theme') || 'light';

  // Build Mobile Navigation Drawer before applying initial language translations
  initMobileNavigation();

  // Apply theme & language
  applyTheme(currentTheme);
  applyLanguage(currentLang);

  // 4. LANGUAGE SWITCHER HANDLER
  if (btnLangEn && btnLangVi) {
    btnLangEn.addEventListener('click', () => {
      currentLang = 'en';
      localStorage.setItem('dream_drive_lang', 'en');
      applyLanguage('en');
      if (typeof refreshMobileNavAuth === 'function') refreshMobileNavAuth();
    });

    btnLangVi.addEventListener('click', () => {
      currentLang = 'vi';
      localStorage.setItem('dream_drive_lang', 'vi');
      applyLanguage('vi');
      if (typeof refreshMobileNavAuth === 'function') refreshMobileNavAuth();
    });
  }

  // 5. THEME TOGGLE HANDLER (LIGHT / DARK)
  if (themeSwitchBtn) {
    themeSwitchBtn.addEventListener('click', () => {
      const isDark = document.body.classList.contains('dark');
      const newTheme = isDark ? 'light' : 'dark';
      localStorage.setItem('dream_drive_theme', newTheme);
      applyTheme(newTheme);
    });
  }

  // 4. RADAR DIAL / GAUGE TAB INTERACTION
  const radarTabs = document.querySelectorAll('.radar-tab-btn');
  const radarCardTitle = document.getElementById('radarCardTitle');
  const radarCardDesc = document.getElementById('radarCardDesc');
  const radarCardImg = document.getElementById('radarCardImg');
  const radarArcMarker = document.getElementById('radarArcMarker');
  const radarMarkerIndex = document.getElementById('radarMarkerIndex');

  radarTabs.forEach(tab => {
    tab.addEventListener('click', () => {
      radarTabs.forEach(t => t.classList.remove('active'));
      tab.classList.add('active');

      const key = tab.getAttribute('data-tab');
      const data = radarTabData[key];
      if (!data) return;

      // Update text
      if (radarCardTitle) {
        radarCardTitle.setAttribute('data-i18n', `radar_${key}_title`);
        radarCardTitle.textContent = currentLang === 'vi' ? data.titleVi : data.titleEn;
      }
      if (radarCardDesc) {
        radarCardDesc.setAttribute('data-i18n', `radar_${key}_desc`);
        radarCardDesc.textContent = currentLang === 'vi' ? data.descVi : data.descEn;
      }
      if (radarCardImg) {
        radarCardImg.src = data.img;
      }
      if (radarMarkerIndex) {
        radarMarkerIndex.textContent = data.nodeIndex;
      }

      // Rotate arc dot
      if (radarArcMarker) {
        radarArcMarker.style.transform = `rotate(${data.rotationDeg}deg)`;
      }
    });
  });

  // 5. TESTIMONIAL SLIDER INTERACTION (PREV/NEXT)
  const btnTestimonialPrev = document.getElementById('btnTestimonialPrev');
  const btnTestimonialNext = document.getElementById('btnTestimonialNext');
  const testimonialContainer = document.getElementById('testimonialContainer');

  if (btnTestimonialPrev && btnTestimonialNext && testimonialContainer) {
    const getStep = () => {
      const firstCard = testimonialContainer.querySelector('.testimonial-card');
      return firstCard ? firstCard.offsetWidth + 24 : 434;
    };

    btnTestimonialNext.addEventListener('click', () => {
      const maxScroll = testimonialContainer.scrollWidth - testimonialContainer.clientWidth;
      if (testimonialContainer.scrollLeft >= maxScroll - 8) {
        testimonialContainer.scrollTo({ left: 0, behavior: 'smooth' });
      } else {
        testimonialContainer.scrollBy({ left: getStep(), behavior: 'smooth' });
      }
    });

    btnTestimonialPrev.addEventListener('click', () => {
      const maxScroll = testimonialContainer.scrollWidth - testimonialContainer.clientWidth;
      if (testimonialContainer.scrollLeft <= 8) {
        testimonialContainer.scrollTo({ left: maxScroll, behavior: 'smooth' });
      } else {
        testimonialContainer.scrollBy({ left: -getStep(), behavior: 'smooth' });
      }
    });
  }

  // 6. ACTIVE SECTION DETECTOR & SIDE DOTS NAVIGATION (DUAL SYNCHRONIZATION)
  const sections = Array.from(document.querySelectorAll('.snap-section'));
  const sideDots = Array.from(document.querySelectorAll('.side-dot'));

  let ticking = false;

  function setActiveDotById(targetId) {
    if (!targetId) return;
    sideDots.forEach(dot => {
      if (dot.getAttribute('data-target') === targetId) {
        dot.classList.add('active');
      } else {
        dot.classList.remove('active');
      }
    });
  }

  function updateActiveDot() {
    if (!sections.length || !sideDots.length) return;

    // Viewport focal line (45% from top of screen, directly under header)
    const midY = window.innerHeight * 0.45;
    let currentId = '';

    for (let i = 0; i < sections.length; i++) {
      const rect = sections[i].getBoundingClientRect();
      if (rect.top <= midY && rect.bottom >= midY) {
        currentId = sections[i].getAttribute('id');
        break;
      }
    }

    // Edge fallbacks (near top or bottom of document)
    const scrollY = window.pageYOffset || document.documentElement.scrollTop || (document.body ? document.body.scrollTop : 0) || 0;
    const windowH = window.innerHeight || document.documentElement.clientHeight;
    const docH = Math.max(document.body ? document.body.scrollHeight : 0, document.documentElement.scrollHeight);

    if (scrollY < 100) {
      currentId = sections[0].getAttribute('id');
    } else if (scrollY + windowH >= docH - 100) {
      currentId = sections[sections.length - 1].getAttribute('id');
    }

    if (currentId) {
      setActiveDotById(currentId);
    }
  }

  const stickyNav = document.querySelector('.sticky-nav');
  const darkSectionIds = new Set(['about', 'fleet', 'top-picks', 'process', 'testimonials', 'footer']);

  function updateNavTheme() {
    if (!stickyNav) return;
    if (document.body.classList.contains('dark')) {
      stickyNav.classList.add('dark');
      stickyNav.classList.add('nav-dark');
      return;
    }

    // In Light Mode: stickyNav remains clean light theme with full contrast
    stickyNav.classList.remove('dark');
    stickyNav.classList.remove('nav-dark');
  }

  function updateNavBackground() {
    if (!stickyNav) return;
    const sy = window.pageYOffset || document.documentElement.scrollTop || 0;
    if (sy > 20) {
      stickyNav.classList.add('scrolled');
    } else {
      stickyNav.classList.remove('scrolled');
    }
  }

  function onScroll() {
    if (!ticking) {
      requestAnimationFrame(() => {
        updateActiveDot();
        updateNavBackground();
        updateNavTheme();
        ticking = false;
      });
      ticking = true;
    }
  }

  // Real-time smooth capture listeners on window, document, and body
  window.addEventListener('scroll', onScroll, { capture: true, passive: true });
  document.addEventListener('scroll', onScroll, { capture: true, passive: true });
  if (document.body) {
    document.body.addEventListener('scroll', onScroll, { capture: true, passive: true });
  }
  window.addEventListener('resize', onScroll, { passive: true });

  // IntersectionObserver dual sync for high-precision viewport tracking
  if ('IntersectionObserver' in window && sections.length > 0) {
    const sectionObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting && entry.intersectionRatio >= 0.35) {
          const id = entry.target.getAttribute('id');
          if (id) setActiveDotById(id);
        }
      });
    }, {
      root: null,
      threshold: [0.35, 0.65]
    });
    sections.forEach(sec => sectionObserver.observe(sec));
  }

  // Initial trigger
  updateActiveDot();
  setTimeout(updateActiveDot, 150);
  setTimeout(updateActiveDot, 500);

  // Smooth click scroll on side dots
  sideDots.forEach(dot => {
    dot.addEventListener('click', (e) => {
      e.preventDefault();
      const targetId = dot.getAttribute('data-target');
      const targetEl = document.getElementById(targetId);
      if (targetEl) {
        setActiveDotById(targetId);
        if (targetId === 'footer') {
          window.scrollTo({ top: document.documentElement.scrollHeight, behavior: 'smooth' });
        } else {
          targetEl.scrollIntoView({ behavior: 'smooth' });
        }
      }
    });
  });

  // Initialize Porsche 911 GT3 RS Driving Preloader
  initPreloader();

  // Initialize Adaptive Nav Theme
  updateNavTheme();

  // Initialize Luxury Multi-Mega Dropdowns & Global Search
  initLuxuryNavDropdowns();
  initGlobalHeaderSearch();

  // Initialize Matrix Digital Number Scramble Decoder
  initMatrixCounters();

  // Initialize Typewriter Effect for Section 3 Description
  initTypewriterEffect();

  // Initialize Auth Nav State
  if (window.CarifAuth) {
    window.CarifAuth.render();
  }
});

// =========================================================================
// MOBILE NAVIGATION DRAWER CONTROLLER (< 1024px)
// =========================================================================
function getMobileNavAuthMarkup() {
  const user = (window.CarifAuth && typeof window.CarifAuth.getUser === 'function')
    ? window.CarifAuth.getUser()
    : null;
  const lang = (localStorage.getItem('dream_drive_lang') || 'vi').toLowerCase();
  const isEn = lang === 'en';

  if (user && user.name) {
    const clean = String(user.name).trim();
    const initial = clean.charAt(0).toUpperCase() || 'V';
    const isStaff = user.role && ['ADMIN', 'SALES', 'ADMIN_SALES', 'WAREHOUSE'].includes(user.role);
    const roleLabel = user.role === 'ADMIN'
      ? (isEn ? 'SOC Admin Portal' : 'Quản Trị SOC Root')
      : (user.role === 'WAREHOUSE' ? (isEn ? 'Warehouse Portal' : 'Quản Trị Kho & VIN') : (isEn ? 'Sales VIP Portal' : 'Cổng Nghiệp Vụ Sales'));

    return `
      <div class="p-4 rounded-2xl bg-neutral-100/90 dark:bg-white/5 border border-neutral-200 dark:border-white/10 space-y-3">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-full bg-black dark:bg-white text-white dark:text-black flex items-center justify-center text-sm font-black uppercase ring-2 ring-amber-400 shrink-0">${initial}</div>
          <div class="min-w-0">
            <div class="text-xs font-extrabold text-black dark:text-white truncate">${clean}</div>
            <div class="text-[11px] text-neutral-500 dark:text-neutral-400 truncate">${user.email || (user.tier || 'VIP Member')}</div>
          </div>
        </div>
        ${isStaff ? `
          <a href="admin.html" class="w-full flex items-center justify-center gap-2 py-2.5 px-3 rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 text-white text-xs font-bold shadow-sm">
            <span>${roleLabel} →</span>
          </a>
        ` : ''}
        <button type="button" onclick="if(window.CarifAuth){window.CarifAuth.logout();}" class="w-full py-2 px-3 rounded-xl border border-rose-500/30 text-rose-600 dark:text-rose-400 hover:bg-rose-50 dark:hover:bg-rose-950/30 text-xs font-bold transition cursor-pointer">
          ${isEn ? 'Sign Out' : 'Đăng Xuất Tài Khoản'}
        </button>
      </div>
    `;
  }

  return `
    <a href="login.html" class="w-full flex items-center justify-center gap-2 py-3 px-4 rounded-2xl bg-black dark:bg-white text-white dark:text-black text-xs font-bold shadow-sm hover:opacity-90 transition">
      <span>${isEn ? 'Sign In / VIP Account' : 'Đăng Nhập / Tài Khoản VIP'}</span>
      <span>→</span>
    </a>
  `;
}

function refreshMobileNavAuth() {
  const container = document.getElementById('mobileNavAuthSection');
  if (container) {
    container.innerHTML = getMobileNavAuthMarkup();
  }
}

function initMobileNavigation() {
  const header = document.querySelector('header.sticky-nav');
  if (!header) return;

  // Ensure Hamburger toggle button exists in right action cluster on all public pages
  let toggleBtn = document.getElementById('mobileMenuToggleBtn');
  if (!toggleBtn) {
    const rightCluster = header.querySelector('.flex.items-center.gap-3, .flex.items-center.gap-2');
    if (rightCluster) {
      toggleBtn = document.createElement('button');
      toggleBtn.id = 'mobileMenuToggleBtn';
      toggleBtn.type = 'button';
      toggleBtn.setAttribute('aria-label', 'Open Navigation Menu');
      toggleBtn.setAttribute('aria-expanded', 'false');
      toggleBtn.className = 'lg:hidden w-9 h-9 rounded-full flex items-center justify-center border border-neutral-200 dark:border-white/15 bg-neutral-100/80 dark:bg-white/10 text-black dark:text-white hover:bg-neutral-200 dark:hover:bg-white/20 transition cursor-pointer';
      toggleBtn.innerHTML = '<svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>';
      rightCluster.appendChild(toggleBtn);
    }
  }
  if (!toggleBtn) return;

  // Create Mobile Drawer & Backdrop once
  let backdrop = document.getElementById('mobileNavBackdrop');
  let drawer = document.getElementById('mobileNavDrawer');
  if (!drawer) {
    backdrop = document.createElement('div');
    backdrop.id = 'mobileNavBackdrop';
    backdrop.className = 'fixed inset-0 z-[1090] bg-black/60 backdrop-blur-xs hidden opacity-0 transition-opacity duration-300 lg:hidden';

    const path = window.location.pathname.split('/').pop() || 'index.html';
    const navItems = [
      { href: 'index.html', label: 'Trang Chủ', i18n: 'nav_home' },
      { href: 'about.html', label: 'Về Chúng Tôi', i18n: 'nav_about' },
      { href: 'fleet.html', label: 'Bộ Sưu Tập Xe', i18n: 'nav_fleet' },
      { href: 'brands.html', label: 'Thương Hiệu Di Sản', i18n: 'nav_brands' },
      { href: 'brand_porsche.html', label: '• Porsche 75th Heritage', sub: true },
      { href: 'brand_bmw.html', label: '• BMW M & Luxury', sub: true },
      { href: 'services.html', label: 'Dịch Vụ Hậu Mãi', i18n: 'nav_services' },
      { href: 'consultation.html', label: 'Tư Vấn Mua Xe VIP', i18n: 'nav_lease' },
      { href: 'configurator.html', label: '3D Car Configurator', accent: true }
    ];

    const linksHtml = navItems.map(item => {
      const isActive = path === item.href || (path === '' && item.href === 'index.html');
      const baseCls = item.sub
        ? 'pl-7 pr-4 py-2 text-xs font-medium text-neutral-500 dark:text-neutral-400 hover:text-black dark:hover:text-white'
        : (item.accent
          ? 'px-4 py-2.5 text-xs font-extrabold text-amber-600 dark:text-amber-400 bg-amber-500/10 border border-amber-500/20'
          : 'px-4 py-2.5 text-sm font-bold text-neutral-800 dark:text-neutral-200 hover:bg-neutral-100 dark:hover:bg-white/5');
      const activeCls = isActive ? ' bg-black dark:bg-white !text-white dark:!text-black' : '';
      const i18nAttr = item.i18n ? ` data-i18n="${item.i18n}"` : '';
      return `<a href="${item.href}" class="block rounded-xl transition ${baseCls}${activeCls}"${i18nAttr}>${item.label}</a>`;
    }).join('');

    drawer = document.createElement('aside');
    drawer.id = 'mobileNavDrawer';
    drawer.setAttribute('aria-label', 'Mobile Navigation');
    drawer.className = 'fixed top-0 right-0 bottom-0 z-[1100] w-[85vw] max-w-[340px] bg-white dark:bg-[#0B0C10] border-l border-neutral-200 dark:border-white/10 shadow-2xl flex flex-col justify-between transform translate-x-full transition-transform duration-300 ease-out lg:hidden';
    drawer.innerHTML = `
      <div class="p-5 border-b border-neutral-200 dark:border-white/10 flex items-center justify-between shrink-0">
        <a href="index.html" class="flex items-center gap-2">
          <img src="./assets/images/logo/Logo Web.png" alt="CAR:IF" class="h-8 w-auto object-contain block dark:hidden" onerror="this.src='./assets/images/logo/logo_web.png'">
          <img src="./assets/images/logo/Logo Web Dark Cropped.png" alt="CAR:IF" class="h-8 w-auto object-contain hidden dark:block" onerror="this.src='./assets/images/logo/Logo Web Dark.png'">
        </a>
        <button id="mobileNavCloseBtn" type="button" aria-label="Close Navigation Menu" class="w-9 h-9 rounded-full bg-neutral-100 dark:bg-white/10 text-neutral-600 dark:text-neutral-300 hover:text-black dark:hover:text-white flex items-center justify-center font-bold text-sm cursor-pointer transition">✕</button>
      </div>
      <div class="flex-1 overflow-y-auto p-4 space-y-4">
        <div id="mobileNavAuthSection">${getMobileNavAuthMarkup()}</div>
        <nav class="space-y-1">${linksHtml}</nav>
      </div>
      <div class="p-4 border-t border-neutral-200 dark:border-white/10 text-[11px] font-mono text-neutral-400 flex items-center justify-between">
        <span>CAR:IF VIP CONCIERGE</span>
        <a href="tel:19008888" class="font-bold text-blue-600 dark:text-blue-400">1900 8888</a>
      </div>
    `;

    document.body.appendChild(backdrop);
    document.body.appendChild(drawer);
  }

  function openDrawer() {
    refreshMobileNavAuth();
    backdrop.classList.remove('hidden');
    requestAnimationFrame(() => {
      backdrop.classList.remove('opacity-0');
      backdrop.classList.add('opacity-100');
      drawer.classList.remove('translate-x-full');
      drawer.classList.add('translate-x-0');
    });
    toggleBtn.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  }

  function closeDrawer() {
    backdrop.classList.remove('opacity-100');
    backdrop.classList.add('opacity-0');
    drawer.classList.remove('translate-x-0');
    drawer.classList.add('translate-x-full');
    toggleBtn.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
    setTimeout(() => {
      if (drawer.classList.contains('translate-x-full')) {
        backdrop.classList.add('hidden');
      }
    }, 300);
  }

  toggleBtn.onclick = openDrawer;
  backdrop.onclick = closeDrawer;
  const closeBtn = document.getElementById('mobileNavCloseBtn');
  if (closeBtn) closeBtn.onclick = closeDrawer;

  drawer.querySelectorAll('a').forEach(a => {
    a.addEventListener('click', closeDrawer);
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !drawer.classList.contains('translate-x-full')) {
      closeDrawer();
    }
  });

  window.addEventListener('resize', () => {
    if (window.innerWidth >= 1024 && !drawer.classList.contains('translate-x-full')) {
      closeDrawer();
    }
  });
}

window.refreshMobileNavAuth = refreshMobileNavAuth;

// =========================================================================
// CAR:IF MINIMALIST PRELOADER CONTROLLER
// =========================================================================
function initPreloader() {
  const preloader = document.getElementById('pagePreloader');
  if (preloader) {
    preloader.style.display = 'none';
  }
}

// Global hook to toggle preloader visibility cleanly
window.triggerCarLoader = function () {
  initPreloader();
};

// =========================================================================
// MATRIX DIGITAL NUMBER SCRAMBLE DECODER FOR STATS COUNTERS
// =========================================================================
function initMatrixCounters() {
  const container = document.getElementById('statsCounterContainer');
  const counters = document.querySelectorAll('.matrix-stat-counter');
  if (!counters.length) return;

  const GLYPHS = '0123456789$#%*+=-/<>_[]{}~!?@&';
  let hasTriggered = false;
  let cooldownTimer = null;

  function runMatrixAnimation(el, delay = 0, customDuration = 2400) {
    if (el._matrixAnimFrame) {
      cancelAnimationFrame(el._matrixAnimFrame);
    }

    const targetText = el.getAttribute('data-target') || el.textContent.trim();
    const length = targetText.length;
    const duration = customDuration;
    const startTime = performance.now() + delay;

    // Buffer to hold current displayed glyphs so individual characters are clearly perceptible (~50ms)
    const currentGlyphs = [];
    for (let i = 0; i < length; i++) {
      currentGlyphs.push(GLYPHS[Math.floor(Math.random() * GLYPHS.length)]);
    }
    let lastGlyphUpdate = 0;
    const GLYPH_INTERVAL = 50; // Update random glyphs every 50ms for clear, legible matrix cipher dance

    function step(now) {
      if (now < startTime) {
        el._matrixAnimFrame = requestAnimationFrame(step);
        return;
      }

      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);

      // Periodically refresh the dancing characters so the eye can follow the numbers and symbols
      if (now - lastGlyphUpdate > GLYPH_INTERVAL) {
        for (let i = 0; i < length; i++) {
          currentGlyphs[i] = GLYPHS[Math.floor(Math.random() * GLYPHS.length)];
        }
        lastGlyphUpdate = now;
      }

      // Initial pure scramble phase for 35% of total time (~850ms), then progressive left-to-right lock
      let lockedCount = 0;
      if (progress > 0.35) {
        const lockProgress = (progress - 0.35) / 0.65;
        lockedCount = Math.floor(lockProgress * (length + 1));
      }

      let html = '';
      for (let i = 0; i < length; i++) {
        if (i < lockedCount || progress >= 1) {
          // Locked true character in solid crisp white
          html += '<span class="matrix-locked-char">' + targetText[i] + '</span>';
        } else if (i === lockedCount) {
          // Lead decrypting character: glowing neon emerald with pulse
          html += '<span class="matrix-lead-char">' + currentGlyphs[i] + '</span>';
        } else {
          // Trailing digital cipher glyph
          html += '<span class="matrix-trail-char">' + currentGlyphs[i] + '</span>';
        }
      }

      el.innerHTML = html;

      if (progress < 1) {
        el._matrixAnimFrame = requestAnimationFrame(step);
      } else {
        el._matrixAnimFrame = null;
        el.textContent = targetText;
      }
    }

    el._matrixAnimFrame = requestAnimationFrame(step);
  }

  function triggerWave() {
    counters.forEach((counter, idx) => {
      // Dramatic cascading wave across the 5 cards (300ms stagger, 2600ms duration)
      runMatrixAnimation(counter, idx * 300, 2600);
    });
  }

  // Hover micro-decode effect on each card (1400ms duration for leisurely appreciation)
  counters.forEach(counter => {
    const card = counter.closest('.matrix-stat-card') || counter;
    card.addEventListener('mouseenter', () => {
      runMatrixAnimation(counter, 0, 1400);
    });
  });

  // IntersectionObserver to trigger when scrolled into view
  const targetToObserve = container || counters[0];
  if ('IntersectionObserver' in window && targetToObserve) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          if (!hasTriggered) {
            hasTriggered = true;
            triggerWave();
            clearTimeout(cooldownTimer);
            cooldownTimer = setTimeout(() => {
              hasTriggered = false;
            }, 3000);
          }
        }
      });
    }, {
      threshold: 0.25
    });

    observer.observe(targetToObserve);
  } else {
    triggerWave();
  }
}

// =========================================================================
// TYPEWRITER EFFECT FOR SECTION 3 "FREEDOM_DESC"
// =========================================================================
function initTypewriterEffect() {
  const el = document.getElementById('typewriterFreedomDesc') || document.querySelector('[data-i18n="freedom_desc"]');
  if (!el) return;

  let isTyping = false;
  let typeTimer = null;
  let hasScrolledIntoView = false;
  let cooldownTimer = null;

  function typeText(fullText, onComplete) {
    if (typeTimer) clearTimeout(typeTimer);
    isTyping = true;

    // Preserve height and prepare text + cursor
    el.innerHTML = '<span class="typewriter-text"></span><span class="typewriter-cursor"></span>';
    const textSpan = el.querySelector('.typewriter-text');
    const cursorSpan = el.querySelector('.typewriter-cursor');

    let charIndex = 0;
    const len = fullText.length;

    function nextChar() {
      if (!isTyping) return;
      if (charIndex < len) {
        textSpan.textContent += fullText.charAt(charIndex);
        const currentChar = fullText.charAt(charIndex);
        charIndex++;

        // Natural typing rhythm: slightly longer pause on punctuation
        let delay = 16;
        if (currentChar === ',' || currentChar === ';') {
          delay = 80;
        } else if (currentChar === '.' || currentChar === '!' || currentChar === '?') {
          delay = 130;
        } else if (Math.random() < 0.12) {
          delay = 28;
        }

        typeTimer = setTimeout(nextChar, delay);
      } else {
        isTyping = false;
        // Keep blinking cursor for 2.5 seconds then smoothly fade out
        if (cursorSpan) {
          setTimeout(() => {
            cursorSpan.classList.add('typewriter-cursor-fade');
          }, 2500);
        }
        if (onComplete) onComplete();
      }
    }

    nextChar();
  }

  function getTargetText() {
    const lang = localStorage.getItem('dream_drive_lang') || 'vi';
    const dict = (typeof translations !== 'undefined' && translations[lang]) ? translations[lang] : null;
    if (dict && dict.freedom_desc) {
      return dict.freedom_desc;
    }
    return el.getAttribute('data-fulltext') || el.textContent.trim();
  }

  function triggerTyping() {
    const text = getTargetText();
    el.setAttribute('data-fulltext', text);
    typeText(text);
  }

  // Hook for language switch: expose globally
  window.triggerTypewriterFreedomDesc = function () {
    triggerTyping();
  };

  // Replay typing when clicked
  el.classList.add('cursor-pointer');
  el.title = 'Nhấp để chạy lại hiệu ứng đánh chữ';
  el.addEventListener('click', () => {
    triggerTyping();
  });

  // Viewport IntersectionObserver
  const section3 = document.getElementById('about') || el.closest('section');
  if ('IntersectionObserver' in window && section3) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          if (!hasScrolledIntoView) {
            hasScrolledIntoView = true;
            triggerTyping();
            clearTimeout(cooldownTimer);
            cooldownTimer = setTimeout(() => {
              hasScrolledIntoView = false;
            }, 3000);
          }
        }
      });
    }, {
      threshold: 0.25
    });

    observer.observe(section3);
  } else {
    triggerTyping();
  }
}


// =========================================================================
// LUXURY MULTI-MEGA DROPDOWN CONTROLLER (ABOUT, SERVICES, CONSULTATION, BRANDS)
// =========================================================================
function initLuxuryNavDropdowns() {
  const configs = [
    { triggerId: 'brandsDropdownTrigger', menuId: 'brandsMegaMenu', chevronId: 'brandsChevronIcon' },
    { triggerId: 'aboutDropdownTrigger', menuId: 'aboutMegaMenu', chevronId: 'aboutChevronIcon' },
    { triggerId: 'servicesDropdownTrigger', menuId: 'servicesMegaMenu', chevronId: 'servicesChevronIcon' },
    { triggerId: 'consultDropdownTrigger', menuId: 'consultMegaMenu', chevronId: 'consultChevronIcon' }
  ];

  let closeTimer = null;

  function closeAllMenus() {
    configs.forEach(cfg => {
      const menu = document.getElementById(cfg.menuId);
      const trigger = document.getElementById(cfg.triggerId);
      const chevron = document.getElementById(cfg.chevronId);
      if (menu) menu.classList.remove('is-active');
      if (trigger) trigger.classList.remove('active-trigger');
      if (chevron) chevron.classList.remove('rotate-180');
    });
    const header = document.querySelector('header.sticky-nav');
    if (header) header.classList.remove('mega-menu-open');
  }

  function openSpecificMenu(targetMenuId) {
    clearTimeout(closeTimer);
    configs.forEach(cfg => {
      const menu = document.getElementById(cfg.menuId);
      const trigger = document.getElementById(cfg.triggerId);
      const chevron = document.getElementById(cfg.chevronId);
      if (cfg.menuId === targetMenuId) {
        if (menu) menu.classList.add('is-active');
        if (trigger) trigger.classList.add('active-trigger');
        if (chevron) chevron.classList.add('rotate-180');
      } else {
        if (menu) menu.classList.remove('is-active');
        if (trigger) trigger.classList.remove('active-trigger');
        if (chevron) chevron.classList.remove('rotate-180');
      }
    });
    const header = document.querySelector('header.sticky-nav');
    if (header) header.classList.add('mega-menu-open');
  }

  configs.forEach(cfg => {
    const trigger = document.getElementById(cfg.triggerId);
    const menu = document.getElementById(cfg.menuId);
    const chevron = document.getElementById(cfg.chevronId);
    if (!trigger || !menu) return;

    trigger.addEventListener('mouseenter', () => openSpecificMenu(cfg.menuId));
    trigger.addEventListener('mouseleave', () => {
      closeTimer = setTimeout(closeAllMenus, 200);
    });

    menu.addEventListener('mouseenter', () => {
      clearTimeout(closeTimer);
    });
    menu.addEventListener('mouseleave', () => {
      closeTimer = setTimeout(closeAllMenus, 200);
    });

    trigger.addEventListener('click', (e) => {
      if (window.innerWidth < 1024 || (chevron && e.target.closest('#' + cfg.chevronId))) {
        e.preventDefault();
        if (menu.classList.contains('is-active')) {
          closeAllMenus();
        } else {
          openSpecificMenu(cfg.menuId);
        }
      }
    });
  });

  document.addEventListener('click', (e) => {
    const isInsideAnyTrigger = configs.some(cfg => {
      const t = document.getElementById(cfg.triggerId);
      return t && t.contains(e.target);
    });
    const isInsideAnyMenu = configs.some(cfg => {
      const m = document.getElementById(cfg.menuId);
      return m && m.contains(e.target);
    });
    if (!isInsideAnyTrigger && !isInsideAnyMenu) {
      closeAllMenus();
    }
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeAllMenus();
  });
}

// =========================================================================
// CONSULTATION & VIP ADVISORY MODAL CONTROLLER
// =========================================================================
function normalizeConsultVietnamPhone(rawPhone) {
  if (window.CarifAuth && typeof window.CarifAuth.normalizeVietnamPhone === 'function') {
    return window.CarifAuth.normalizeVietnamPhone(rawPhone);
  }
  const cleaned = String(rawPhone || '').trim().replace(/[\s.\-()]+/g, '');
  if (!cleaned || cleaned === '0000000000' || /^(\+?84|0)?0{6,}$/.test(cleaned)) {
    throw new Error('Số điện thoại Việt Nam không hợp lệ (VD: 0901234567 hoặc +84901234567).');
  }
  const match = cleaned.match(/^(?:\+?84|0)([35789]\d{8}|2\d{9})$/);
  if (!match) {
    throw new Error('Số điện thoại Việt Nam không hợp lệ (VD: 0901234567 hoặc +84901234567).');
  }
  return '+84' + match[1];
}

const CONSULT_CAR_SPECS_MAP = {
  'porsche-911-gt3': { name: 'Porsche 911 GT3 (992)', brand: 'Porsche Motorsport', price: '17.990.000.000 đ', specs: '502 HP • 0-100: 3.4s • 9,000 RPM Flat-6', img: './assets/images/porsche/Porches911 GT3.png' },
  'porsche-911-dakar': { name: 'Porsche 911 Dakar', brand: 'Porsche Motorsport', price: '16.290.000.000 đ', specs: '473 HP • 0-100: 3.4s • All-Terrain Rallye', img: './assets/images/porsche/Porsche-911-Dakar.png' },
  'porsche-718-cayman-gt4': { name: 'Porsche 718 Cayman GTS / GT4', brand: 'Porsche Motorsport', price: '4.850.000.000 đ', specs: '400 HP • 0-100: 4.0s • 4.0L Mid-Engine', img: './assets/images/porsche/Porsche_718.png' },
  'porsche-taycan-turbo-s': { name: 'Porsche Taycan Turbo S', brand: 'Porsche Motorsport', price: '9.550.000.000 đ', specs: '750 HP • 0-100: 2.8s • 800V Electric', img: './assets/images/porsche/Porches Taycan.png' },
  'porsche-panamera-gts': { name: 'Porsche Panamera GTS', brand: 'Porsche Motorsport', price: '8.920.000.000 đ', specs: '473 HP • 0-100: 3.9s • 4.0L V8 Twin-Turbo', img: './assets/images/porsche/Porsche_Panamera.png' },
  'porsche-macan-gts': { name: 'Porsche Macan GTS', brand: 'Porsche Motorsport', price: '4.750.000.000 đ', specs: '434 HP • 0-100: 4.3s • 2.9L V6 Biturbo', img: './assets/images/porsche/Porsche_Macan.png' },
  'porsche-cayenne-turbo-gt': { name: 'Porsche Cayenne Turbo GT', brand: 'Porsche Motorsport', price: '14.360.000.000 đ', specs: '650 HP • 0-100: 3.3s • Super SUV', img: './assets/images/porsche/Porsche_Cayenne.png' },
  'bmw-xm-2026': { name: 'BMW XM (2026)', brand: 'BMW M Power', price: '10.990.000.000 đ', specs: '653 HP • V8 4.4L M Hybrid • 800 Nm', img: './assets/images/showroom/bmw_xm_label_red.png' },
  'bmw-m4-competition': { name: 'BMW M4 Competition Coupe', brand: 'BMW M Power', price: '5.699.000.000 đ', specs: '510 HP • 0-100: 3.5s • S58 M TwinPower', img: './assets/images/showroom/bmw_m4_competition.png' },
  'bmw-330i-m-sport': { name: 'BMW 3 Series Sedan (330i M Sport)', brand: 'BMW Luxury', price: '2.199.000.000 đ', specs: '258 HP • 0-100: 5.8s • TwinPower Turbo', img: './assets/images/bmw/2021-BMW-3-Series-hero.png' },
  'bmw-x7-m60i': { name: 'BMW X7 M60i xDrive (2026)', brand: 'BMW Luxury SAV', price: '8.990.000.000 đ', specs: '530 HP • 0-100: 4.7s • V8 Mild-Hybrid', img: './assets/images/bmw/2026-bmw-x7-m60i.png' },
  'bmw-m5-competition': { name: 'BMW M5 Competition (2024)', brand: 'BMW M Power', price: '11.990.000.000 đ', specs: '625 HP • 0-100: 3.3s • V8 M xDrive', img: './assets/images/bmw/BMW M5.png' },
  'bmw-m2-coupe': { name: 'BMW M2 Coupe (2024)', brand: 'BMW M Power', price: '3.899.000.000 đ', specs: '460 HP • 0-100: 4.1s • S58 RWD', img: './assets/images/bmw/BMW M2.png' }
};

function resolveCarSlugFromName(carName) {
  const s = String(carName || '').toLowerCase();
  if (s.includes('dakar')) return 'porsche-911-dakar';
  if (s.includes('taycan')) return 'porsche-taycan-turbo-s';
  if (s.includes('718') || s.includes('cayman') || s.includes('boxster')) return 'porsche-718-cayman-gt4';
  if (s.includes('panamera')) return 'porsche-panamera-gts';
  if (s.includes('macan')) return 'porsche-macan-gts';
  if (s.includes('cayenne')) return 'porsche-cayenne-turbo-gt';
  if (s.includes('xm')) return 'bmw-xm-2026';
  if (s.includes('m4')) return 'bmw-m4-competition';
  if (s.includes('330i') || s.includes('3 series')) return 'bmw-330i-m-sport';
  if (s.includes('x7')) return 'bmw-x7-m60i';
  if (s.includes('m5')) return 'bmw-m5-competition';
  if (s.includes('m2')) return 'bmw-m2-coupe';
  return 'porsche-911-gt3';
}

function syncConsultPreviewCard(slugOrName) {
  const slug = CONSULT_CAR_SPECS_MAP[slugOrName] ? slugOrName : resolveCarSlugFromName(slugOrName);
  const info = CONSULT_CAR_SPECS_MAP[slug] || CONSULT_CAR_SPECS_MAP['porsche-911-gt3'];
  const slugEl = document.getElementById('consultCarSlug');
  const roEl = document.getElementById('consultCarReadonly');
  const imgEl = document.getElementById('consultPreviewImg');
  const brandEl = document.getElementById('consultPreviewBrand');
  const titleEl = document.getElementById('consultPreviewTitle');
  const specsEl = document.getElementById('consultPreviewSpecs');
  const priceEl = document.getElementById('consultPreviewPrice');

  if (slugEl) slugEl.value = slug;
  if (roEl) roEl.value = info.name;
  if (imgEl) { imgEl.src = info.img; imgEl.alt = info.name; }
  if (brandEl) brandEl.textContent = info.brand;
  if (titleEl) titleEl.textContent = info.name;
  if (specsEl) specsEl.textContent = info.specs;
  if (priceEl) priceEl.textContent = info.price;
}

window.syncConsultPreviewFromSelect = function (val) {
  syncConsultPreviewCard(val);
};

function getOrCreateConsultPhonePrompt(modal) {
  let promptEl = document.getElementById('consultPhonePrompt');
  if (!promptEl && modal) {
    const form = modal.querySelector('form');
    const nameEl = document.getElementById('consultName');
    const gridRow = nameEl ? nameEl.closest('.grid') : null;
    if (form && gridRow) {
      promptEl = document.createElement('div');
      promptEl.id = 'consultPhonePrompt';
      promptEl.className = 'hidden p-3 rounded-xl bg-amber-500/10 border border-amber-500/30 text-amber-700 dark:text-amber-300 text-[11px] font-semibold leading-relaxed';
      form.insertBefore(promptEl, gridRow);
    }
  }
  return promptEl;
}

function notifyConsultToast(msg, durationMs = 3200) {
  if (typeof showToast === 'function') {
    showToast(msg);
  } else if (window.CarifAuth && typeof window.CarifAuth.toast === 'function') {
    window.CarifAuth.toast(msg);
  } else {
    let toast = document.getElementById('carifAppToast');
    if (!toast) {
      toast = document.createElement('div');
      toast.id = 'carifAppToast';
      toast.className = 'fixed bottom-6 right-6 z-[1200] px-5 py-3 rounded-2xl bg-black dark:bg-white text-white dark:text-black text-xs font-bold shadow-2xl border border-black/10 dark:border-white/15 transform translate-y-10 opacity-0 transition-all duration-300 pointer-events-none';
      document.body.appendChild(toast);
    }
    toast.textContent = msg;
    toast.classList.remove('translate-y-10', 'opacity-0');
    setTimeout(() => toast.classList.add('translate-y-10', 'opacity-0'), durationMs);
  }
}

function openConsultationModal(presetType = 'quote', carName = '', explicitSlug = '') {
  const modal = document.getElementById('consultationModal');
  if (!modal) return;

  const topicSelect = document.getElementById('consultTopicSelect');
  if (topicSelect && presetType) {
    topicSelect.value = presetType;
  }

  ensureDealerConsultationFields(modal);

  const carSelect = document.getElementById('consultCarSelect');
  const carReadonly = document.getElementById('consultCarReadonly');
  const chosenSlug = explicitSlug || (carName ? resolveCarSlugFromName(carName) : 'porsche-911-gt3');
  syncConsultPreviewCard(chosenSlug);

  if (carName || explicitSlug) {
    if (carReadonly) {
      carReadonly.classList.remove('hidden');
      carReadonly.value = (CONSULT_CAR_SPECS_MAP[chosenSlug] && CONSULT_CAR_SPECS_MAP[chosenSlug].name) || carName;
    }
    if (carSelect) {
      carSelect.classList.add('hidden');
      carSelect.value = (CONSULT_CAR_SPECS_MAP[chosenSlug] && CONSULT_CAR_SPECS_MAP[chosenSlug].name) || carName;
    }
  } else {
    if (carReadonly) carReadonly.classList.add('hidden');
    if (carSelect) {
      carSelect.classList.remove('hidden');
      if (carSelect.value) syncConsultPreviewCard(carSelect.value);
    }
  }

  const dateEl = document.getElementById('consultDate');
  if (dateEl) {
    const tomorrow = new Date(Date.now() + 86400000).toISOString().split('T')[0];
    dateEl.min = new Date().toISOString().split('T')[0];
    if (!dateEl.value) dateEl.value = tomorrow;
  }

  const nameEl = document.getElementById('consultName');
  const phoneEl = document.getElementById('consultPhone');
  const emailEl = document.getElementById('consultEmail');
  const promptEl = getOrCreateConsultPhonePrompt(modal);
  const currentUser = window.CarifAuth && typeof window.CarifAuth.getUser === 'function'
    ? window.CarifAuth.getUser()
    : null;

  if (currentUser) {
    if (nameEl && (!nameEl.value.trim() || nameEl.value === 'Khách hàng VIP')) {
      nameEl.value = currentUser.fullName || currentUser.name || '';
    }
    if (emailEl && currentUser.email && !emailEl.value.trim()) {
      emailEl.value = currentUser.email;
    }
    const rawUserPhone = String(currentUser.phone || '').trim();
    const hasPhone = Boolean(rawUserPhone && rawUserPhone !== '0000000000');
    if (hasPhone) {
      if (phoneEl) {
        phoneEl.value = rawUserPhone;
        phoneEl.classList.remove('ring-2', 'ring-amber-400', 'border-amber-500');
      }
      if (promptEl) promptEl.classList.add('hidden');
    } else {
      if (phoneEl) {
        phoneEl.value = '';
        phoneEl.placeholder = 'Nhập SĐT thật (VD: 0901234567)';
        phoneEl.classList.add('ring-2', 'ring-amber-400', 'border-amber-500');
      }
      if (promptEl) {
        promptEl.textContent = `Tài khoản Google (${currentUser.email}) chưa có số điện thoại. Vui lòng nhập SĐT thật (tự chuẩn hóa +84) để xác nhận lịch hẹn và lưu vào hồ sơ.`;
        promptEl.classList.remove('hidden');
      }
    }
  } else {
    if (phoneEl) phoneEl.classList.remove('ring-2', 'ring-amber-400', 'border-amber-500');
    if (promptEl) promptEl.classList.add('hidden');
  }

  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
}

function closeConsultationModal() {
  const modal = document.getElementById('consultationModal');
  if (modal) {
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }
}

async function handleConsultationSubmit(e) {
  if (e) e.preventDefault();
  const modal = document.getElementById('consultationModal');
  const nameEl = document.getElementById('consultName');
  const phoneEl = document.getElementById('consultPhone');
  const emailEl = document.getElementById('consultEmail');
  const dateEl = document.getElementById('consultDate');
  const showroomEl = document.getElementById('consultShowroom');
  const submitBtn = document.getElementById('consultSubmitBtn');
  const submitTextEl = document.getElementById('consultSubmitBtnText');
  const promptEl = getOrCreateConsultPhonePrompt(modal);

  const name = (nameEl?.value || '').trim();
  const rawPhone = (phoneEl?.value || '').trim();
  const email = (emailEl?.value || '').trim().toLowerCase();
  const topic = document.getElementById('consultTopicSelect')?.value || 'quote';
  const roCarName = (document.getElementById('consultCarReadonly')?.value || '').trim();
  const selCarName = (document.getElementById('consultCarSelect')?.value || '').trim();
  const carName = roCarName || selCarName || 'Porsche 911 GT3 (992)';
  const modelSlug = (document.getElementById('consultCarSlug')?.value || '').trim() || resolveCarSlugFromName(carName);
  const appointmentDate = dateEl?.value || new Date(Date.now() + 86400000).toISOString().split('T')[0];
  const showroom = showroomEl?.value || 'CAR:IF Đà Nẵng – 158 Nguyễn Văn Linh';
  const notes = document.getElementById('consultNotes')?.value || '';

  if (promptEl) promptEl.classList.add('hidden');

  if (!name) {
    const nameErr = 'Vui lòng nhập họ và tên khách hàng.';
    if (promptEl) {
      promptEl.textContent = nameErr;
      promptEl.classList.remove('hidden');
    }
    notifyConsultToast(nameErr, 3600);
    if (nameEl) nameEl.focus();
    return;
  }

  let normalizedPhone;
  try {
    normalizedPhone = normalizeConsultVietnamPhone(rawPhone);
  } catch (phoneErr) {
    if (promptEl) {
      promptEl.textContent = phoneErr.message;
      promptEl.classList.remove('hidden');
    }
    notifyConsultToast(phoneErr.message, 3800);
    if (phoneEl) phoneEl.focus();
    return;
  }

  if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
    const emailErr = 'Vui lòng nhập địa chỉ Gmail / Email hợp lệ để nhận bảng báo giá.';
    if (promptEl) {
      promptEl.textContent = emailErr;
      promptEl.classList.remove('hidden');
    }
    notifyConsultToast(emailErr, 3800);
    if (emailEl) emailEl.focus();
    return;
  }

  if (submitBtn) submitBtn.disabled = true;
  if (submitTextEl) submitTextEl.textContent = 'Đang gửi báo giá & lưu lịch hẹn...';

  try {
    const res = await window.CarifAuth.submitDealerAppointment({
      carName,
      modelSlug,
      customerName: name,
      customerPhone: normalizedPhone,
      customerEmail: email,
      appointmentDate,
      showroom,
      notes: notes ? `[${topic}] ${notes}` : `[${topic}] Hẹn xem xe & nhận báo giá`
    });

    if (phoneEl) phoneEl.classList.remove('ring-2', 'ring-amber-400', 'border-amber-500');
    if (promptEl) promptEl.classList.add('hidden');
    closeConsultationModal();
    notifyConsultToast(
      `✓ Đã đặt lịch (${res.bookingCode}) & gửi báo giá lăn bánh ${carName} tới ${email}!`,
      4500
    );
  } catch (err) {
    const msg = (err && err.message) || 'Không thể kết nối máy chủ để gửi lịch hẹn. Vui lòng thử lại.';
    if (promptEl) {
      promptEl.textContent = msg;
      promptEl.classList.remove('hidden');
    }
    notifyConsultToast(msg, 4200);
  } finally {
    if (submitBtn) submitBtn.disabled = false;
    if (submitTextEl) submitTextEl.textContent = 'Gửi Yêu Cầu Báo Giá & Đặt Lịch Hẹn';
  }
}

/**
 * Ensures subpage mega-menu consultation modals include Email, Date, Showroom,
 * and Google-phone alert elements before prefill/submit runs.
 */
function ensureDealerConsultationFields(modal) {
  if (!modal) return;
  const form = modal.querySelector('form');
  if (!form) return;

  // Đồng bộ tiêu đề & nút gửi chuẩn Báo giá & Hẹn xem xe tại đại lý cho các trang con
  const titleSpan = modal.querySelector('h3 [data-i18n="modal_consult_title"]');
  if (titleSpan && titleSpan.textContent.includes('Tư Vấn VIP')) {
    titleSpan.textContent = 'Nhận Báo Giá & Hẹn Xem Xe Tại Đại Lý';
  }
  const submitBtn = modal.querySelector('button[type="submit"]');
  if (submitBtn) {
    if (!submitBtn.id) submitBtn.id = 'consultSubmitBtn';
    const btnSpan = submitBtn.querySelector('span[data-i18n="modal_btn_submit"]') || submitBtn.querySelector('span');
    if (btnSpan) {
      if (!btnSpan.id) btnSpan.id = 'consultSubmitBtnText';
      if (btnSpan.textContent.includes('Cố Vấn VIP')) {
        btnSpan.textContent = 'Gửi Yêu Cầu Báo Giá & Đặt Lịch Hẹn';
      }
    }
  }

  const carSelect = modal.querySelector('#consultCarSelect');
  if (carSelect && !modal.querySelector('#consultCarSlug')) {
    const slugHidden = document.createElement('input');
    slugHidden.type = 'hidden';
    slugHidden.id = 'consultCarSlug';
    carSelect.parentElement.appendChild(slugHidden);

    const roInput = document.createElement('input');
    roInput.type = 'text';
    roInput.id = 'consultCarReadonly';
    roInput.readOnly = true;
    roInput.className = 'hidden w-full px-4 py-2.5 rounded-xl border border-neutral-200 dark:border-neutral-700 bg-neutral-100 dark:bg-neutral-800/80 text-black dark:text-white font-bold cursor-not-allowed';
    carSelect.parentElement.insertBefore(roInput, carSelect);

    carSelect.addEventListener('change', () => syncConsultPreviewCard(carSelect.value));
  }

  const notesEl = modal.querySelector('#consultNotes');
  const notesWrap = notesEl ? notesEl.closest('div') : null;
  const insertTarget = notesWrap && notesWrap.parentElement === form ? notesWrap : form.lastElementChild;

  if (!modal.querySelector('#consultPhonePrompt')) {
    const promptDiv = document.createElement('div');
    promptDiv.id = 'consultPhonePrompt';
    promptDiv.className = 'hidden p-3 rounded-xl bg-amber-500/10 border border-amber-500/30 text-amber-700 dark:text-amber-300 text-[11px] font-semibold leading-relaxed';
    if (insertTarget) form.insertBefore(promptDiv, insertTarget);
  }

  if (!modal.querySelector('#consultEmail') || !modal.querySelector('#consultDate')) {
    const row = document.createElement('div');
    row.className = 'grid grid-cols-1 sm:grid-cols-2 gap-3';
    row.innerHTML = `
      <div>
        <label class="block font-bold text-neutral-700 dark:text-neutral-300 mb-1">Email Nhận Báo Giá *</label>
        <input type="email" id="consultEmail" required placeholder="khachhang@gmail.com"
          class="w-full px-4 py-2.5 rounded-xl border border-neutral-200 dark:border-neutral-700 bg-neutral-50 dark:bg-neutral-900 text-black dark:text-white font-medium focus:outline-none focus:border-blue-500">
      </div>
      <div>
        <label class="block font-bold text-neutral-700 dark:text-neutral-300 mb-1">Ngày Dự Kiến Đến Xem Xe *</label>
        <input type="date" id="consultDate" required
          class="w-full px-4 py-2.5 rounded-xl border border-neutral-200 dark:border-neutral-700 bg-neutral-50 dark:bg-neutral-900 text-black dark:text-white font-medium focus:outline-none focus:border-blue-500">
      </div>
    `;
    if (insertTarget) form.insertBefore(row, insertTarget);
  }

  if (!modal.querySelector('#consultShowroom')) {
    const showroomDiv = document.createElement('div');
    showroomDiv.innerHTML = `
      <label class="block font-bold text-neutral-700 dark:text-neutral-300 mb-1">Chọn Đại Lý / Showroom Đón Tiếp *</label>
      <select id="consultShowroom" required
        class="w-full px-4 py-2.5 rounded-xl border border-neutral-200 dark:border-neutral-700 bg-neutral-50 dark:bg-neutral-900 text-black dark:text-white font-medium focus:outline-none focus:border-blue-500">
        <option value="CAR:IF Đà Nẵng – 158 Nguyễn Văn Linh">CAR:IF Đà Nẵng – 158 Nguyễn Văn Linh</option>
        <option value="CAR:IF Hà Nội – Tràng Tiền">CAR:IF Hà Nội – Tràng Tiền</option>
        <option value="CAR:IF TP.HCM – Nguyễn Huệ">CAR:IF TP.HCM – Nguyễn Huệ</option>
      </select>
    `;
    if (insertTarget) form.insertBefore(showroomDiv, insertTarget);
  }
}

// =========================================================================
// LOAN & OWNERSHIP CALCULATOR MODAL
// =========================================================================
function openLoanCalculatorModal(defaultPrice = 17990000000) {
  const modal = document.getElementById('loanCalcModal');
  if (!modal) return;
  const priceInput = document.getElementById('calcCarPrice');
  if (priceInput && defaultPrice) {
    priceInput.value = defaultPrice;
  }
  calculateLoan();
  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
}

function closeLoanCalculatorModal() {
  const modal = document.getElementById('loanCalcModal');
  if (modal) {
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }
}

function calculateLoan() {
  const priceEl = document.getElementById('calcCarPrice');
  const downPayPercentEl = document.getElementById('calcDownPercent');
  const termMonthsEl = document.getElementById('calcTermMonths');
  const interestRateEl = document.getElementById('calcInterestRate');

  if (!priceEl) return;
  const carPrice = parseFloat(priceEl.value) || 0;
  const downPercent = parseFloat(downPayPercentEl?.value || 30);
  const termMonths = parseInt(termMonthsEl?.value || 60, 10);
  const annualRate = parseFloat(interestRateEl?.value || 7.5);

  const downPayment = carPrice * (downPercent / 100);
  const loanAmount = carPrice - downPayment;

  const monthlyRate = (annualRate / 100) / 12;
  let monthlyPayment = 0;
  if (monthlyRate > 0) {
    monthlyPayment = (loanAmount * monthlyRate * Math.pow(1 + monthlyRate, termMonths)) / (Math.pow(1 + monthlyRate, termMonths) - 1);
  } else {
    monthlyPayment = loanAmount / termMonths;
  }

  const regTax = carPrice * 0.10;
  const totalUpfront = downPayment + regTax + 20000000;

  const fmt = (num) => Math.round(num).toLocaleString('vi-VN') + ' đ';

  if (document.getElementById('calcResLoanAmount')) document.getElementById('calcResLoanAmount').textContent = fmt(loanAmount);
  if (document.getElementById('calcResDownPayment')) document.getElementById('calcResDownPayment').textContent = fmt(downPayment);
  if (document.getElementById('calcResMonthlyPayment')) document.getElementById('calcResMonthlyPayment').textContent = fmt(monthlyPayment);
  if (document.getElementById('calcResTotalUpfront')) document.getElementById('calcResTotalUpfront').textContent = fmt(totalUpfront);
}

// Make globally accessible
// =========================================================================
// GLOBAL HEADER SEARCH MODAL CONTROLLER (ALL PUBLIC PAGES)
// =========================================================================
const GLOBAL_SEARCH_CATALOG = [
  { name: 'Porsche 911 GT3 (992)', brand: 'Porsche', tag: '502 HP • 9.000 RPM Flat-6', price: '17,990,000,000 VNĐ', img: './assets/images/porsche/Porches911 GT3.png', url: 'detail_porsche_911_gt3.html' },
  { name: 'Porsche 911 Dakar', brand: 'Porsche', tag: '473 HP • All-Terrain Rallye', price: '16,290,000,000 VNĐ', img: './assets/images/porsche/Porsche-911-Dakar.png', url: 'detail_porsche_911_dakar.html' },
  { name: 'Porsche 718 Cayman GT4', brand: 'Porsche', tag: '414 HP • 4.0L Mid-Engine', price: '4,850,000,000 VNĐ', img: './assets/images/porsche/Porsche_718.png', url: 'detail_porsche_718.html' },
  { name: 'Porsche Taycan Turbo S', brand: 'Porsche', tag: '750 HP • 800V Electric', price: '9,550,000,000 VNĐ', img: './assets/images/porsche/Porches Taycan.png', url: 'detail_porsche_taycan.html' },
  { name: 'Porsche Panamera Turbo E-Hybrid', brand: 'Porsche', tag: '670 HP • V8 E-Hybrid', price: '8,990,000,000 VNĐ', img: './assets/images/porsche/Porsche_Panamera.png', url: 'detail_porsche_panamera.html' },
  { name: 'Porsche Macan GTS', brand: 'Porsche', tag: '434 HP • 2.9L V6 Biturbo', price: '4,490,000,000 VNĐ', img: './assets/images/porsche/Porsche_Macan.png', url: 'detail_porsche_macan.html' },
  { name: 'Porsche Cayenne Turbo GT', brand: 'Porsche', tag: '650 HP • Super SUV', price: '13,250,000,000 VNĐ', img: './assets/images/porsche/Porsche_Cayenne.png', url: 'detail_porsche_cayenne.html' },
  { name: 'BMW M4 Competition Coupe (2025)', brand: 'BMW', tag: '510 HP • S58 M xDrive', price: '5,699,000,000 VNĐ', img: './assets/images/bmw/2025-bmw-4-series-m4-coupe-model-trim-8852744b0ed8-600x300.png', url: 'detail_bmw_m4.html' },
  { name: 'BMW XM (2026)', brand: 'BMW', tag: '748 HP • V8 M Hybrid', price: '10,990,000,000 VNĐ', img: './assets/images/bmw/2023 BMW XM.png', url: 'detail_bmw_xm.html' },
  { name: 'BMW 3 Series Sedan (330i M Sport)', brand: 'BMW', tag: '258 HP • M Sport', price: '2,199,000,000 VNĐ', img: './assets/images/bmw/2021-BMW-3-Series-hero.png', url: 'detail_bmw_3.html' },
  { name: 'BMW X7 M60i xDrive (2026)', brand: 'BMW', tag: '530 HP • 7-Seat Flagship', price: '8,990,000,000 VNĐ', img: './assets/images/bmw/2026-bmw-x7-m60i.png', url: 'detail_bmw_x7.html' },
  { name: 'BMW M5 Competition (2024)', brand: 'BMW', tag: '625 HP • 4.4L V8 Bi-Turbo', price: '11,990,000,000 VNĐ', img: './assets/images/bmw/BMW M5.png', url: 'detail_bmw_m5.html' },
  { name: 'BMW M2 Coupe (2024)', brand: 'BMW', tag: '460 HP • Rear-Wheel Drive', price: '3,899,000,000 VNĐ', img: './assets/images/bmw/BMW M2.png', url: 'detail_bmw_m2.html' }
];

function initGlobalHeaderSearch() {
  const searchBtns = document.querySelectorAll('header.sticky-nav button[aria-label="Search"]');
  if (!searchBtns.length) return;

  let modal = document.getElementById('globalSearchModal');
  if (!modal) {
    modal = document.createElement('div');
    modal.id = 'globalSearchModal';
    modal.className = 'hidden fixed inset-0 z-[1150] bg-black/75 backdrop-blur-md flex items-start justify-center pt-16 sm:pt-24 p-4';
    modal.innerHTML = `
      <div class="w-full max-w-2xl bg-white dark:bg-[#12141C] border border-neutral-200 dark:border-white/15 rounded-3xl shadow-2xl overflow-hidden">
        <div class="p-4 border-b border-neutral-200 dark:border-white/10 flex items-center gap-3">
          <svg class="w-5 h-5 text-neutral-400 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path>
          </svg>
          <input type="text" id="globalHeaderSearchInput" placeholder="Tìm kiếm siêu xe Porsche, BMW, mã động cơ hoặc công suất..."
            class="flex-1 bg-transparent text-sm font-medium text-black dark:text-white placeholder-neutral-400 focus:outline-none">
          <button type="button" id="globalHeaderSearchCloseBtn" aria-label="Close Search"
            class="w-8 h-8 rounded-full bg-neutral-100 dark:bg-white/10 text-neutral-500 hover:text-black dark:hover:text-white flex items-center justify-center text-xs font-bold cursor-pointer">✕</button>
        </div>
        <div id="globalHeaderSearchResults" class="max-h-[60vh] overflow-y-auto p-3 space-y-1.5"></div>
        <div class="px-4 py-2.5 bg-neutral-50 dark:bg-white/5 border-t border-neutral-200 dark:border-white/10 flex items-center justify-between text-[11px] text-neutral-500">
          <span>Chọn mẫu xe để mở trang Showcase 3D</span>
          <a href="fleet.html" class="font-bold text-black dark:text-white hover:underline">Xem toàn bộ đội xe →</a>
        </div>
      </div>
    `;
    document.body.appendChild(modal);
  }

  const input = document.getElementById('globalHeaderSearchInput');
  const resultsEl = document.getElementById('globalHeaderSearchResults');
  const closeBtn = document.getElementById('globalHeaderSearchCloseBtn');

  function renderResults(q) {
    const query = (q || '').trim().toLowerCase();
    const matches = GLOBAL_SEARCH_CATALOG.filter(c =>
      !query || c.name.toLowerCase().includes(query) || c.brand.toLowerCase().includes(query) || c.tag.toLowerCase().includes(query)
    );
    if (!matches.length) {
      resultsEl.innerHTML = `<div class="p-6 text-center text-xs text-neutral-500">Không tìm thấy mẫu xe phù hợp cho "${q}". <a href="fleet.html" class="font-bold underline ml-1">Mở danh mục đầy đủ</a></div>`;
      return;
    }
    resultsEl.innerHTML = matches.map(c => `
      <a href="${c.url}" class="flex items-center justify-between gap-3 p-2.5 rounded-2xl hover:bg-neutral-100 dark:hover:bg-white/10 transition group">
        <div class="flex items-center gap-3 min-w-0">
          <div class="w-16 h-10 rounded-xl bg-neutral-100 dark:bg-black/40 flex items-center justify-center p-1 shrink-0">
            <img src="${c.img}" alt="${c.name}" class="max-h-full max-w-full object-contain">
          </div>
          <div class="min-w-0">
            <div class="text-xs font-bold text-black dark:text-white truncate group-hover:text-blue-600 dark:group-hover:text-blue-400 transition">${c.name}</div>
            <div class="text-[11px] text-neutral-500 dark:text-neutral-400 truncate">${c.tag}</div>
          </div>
        </div>
        <span class="text-xs font-mono font-bold text-black dark:text-white whitespace-nowrap">${c.price}</span>
      </a>
    `).join('');
  }

  function openSearch() {
    const isEn = (localStorage.getItem('dream_drive_lang') || 'vi') === 'en';
    if (input) {
      input.placeholder = isEn ? 'Search Porsche or BMW models, engine, horsepower...' : 'Tìm kiếm siêu xe Porsche, BMW, mã động cơ hoặc công suất...';
      input.value = '';
    }
    renderResults('');
    modal.classList.remove('hidden');
    document.body.style.overflow = 'hidden';
    setTimeout(() => input && input.focus(), 40);
  }

  function closeSearch() {
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }

  searchBtns.forEach(btn => {
    btn.addEventListener('click', openSearch);
  });
  if (closeBtn) closeBtn.addEventListener('click', closeSearch);
  modal.addEventListener('click', (e) => {
    if (e.target === modal) closeSearch();
  });
  if (input) {
    input.addEventListener('input', (e) => renderResults(e.target.value));
    input.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        const firstLink = resultsEl.querySelector('a');
        if (firstLink) window.location.href = firstLink.getAttribute('href');
      }
    });
  }
  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !modal.classList.contains('hidden')) {
      closeSearch();
    }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k' && !document.getElementById('globalSearchInput')) {
      e.preventDefault();
      openSearch();
    }
  });
}

window.openConsultationModal = openConsultationModal;
window.closeConsultationModal = closeConsultationModal;
window.handleConsultationSubmit = handleConsultationSubmit;
window.openLoanCalculatorModal = openLoanCalculatorModal;
window.closeLoanCalculatorModal = closeLoanCalculatorModal;
window.calculateLoan = calculateLoan;
window.initLuxuryNavDropdowns = initLuxuryNavDropdowns;
