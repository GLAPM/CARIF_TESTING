-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: car_showroom
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `orders_deposits`
--

DROP TABLE IF EXISTS `orders_deposits`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `orders_deposits` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `order_code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `car_id` bigint NOT NULL,
  `sales_rep_id` bigint DEFAULT NULL,
  `branch_id` bigint DEFAULT NULL,
  `customer_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone_number` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `deposit_amount` bigint NOT NULL,
  `total_price` bigint NOT NULL,
  `payment_method` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `payment_status` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT 'UNPAID',
  `contract_status` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT 'DRAFT',
  `notes` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `order_code` (`order_code`),
  KEY `fk_order_car` (`car_id`),
  KEY `fk_order_sales_rep` (`sales_rep_id`),
  KEY `fk_order_branch` (`branch_id`),
  KEY `idx_orders_code` (`order_code`),
  KEY `idx_orders_pay_status` (`payment_status`),
  CONSTRAINT `fk_order_branch` FOREIGN KEY (`branch_id`) REFERENCES `showroom_branches` (`id`) ON DELETE SET NULL,
  CONSTRAINT `fk_order_car` FOREIGN KEY (`car_id`) REFERENCES `cars` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `fk_order_sales_rep` FOREIGN KEY (`sales_rep_id`) REFERENCES `sales_reps` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `orders_deposits`
--

LOCK TABLES `orders_deposits` WRITE;
/*!40000 ALTER TABLE `orders_deposits` DISABLE KEYS */;
INSERT INTO `orders_deposits` VALUES (1,'DEP-202611-C63S-001',1,3,1,'Doãn Quốc Đam','0901234567','dam.doan@cinema.vn',500000000,5290000000,'BANK_TRANSFER','PAID','SIGNED','Hợp đồng đặt cọc giữ chỗ xe Mercedes-AMG C 63 S Coupe màu Solarbeam Gold. Dự kiến giao xe ngày 28/11/2026.','2026-11-04 17:38:16'),(2,'DEP-202611-MYB-002',2,1,1,'Tập Đoàn Bất Động Sản Khang Điền','0918889999','contact@khangdien.vn',1000000000,8199000000,'ESCROW_VIP','PARTIAL','SIGNED','Đặt cọc lô xe VIP phục vụ đưa đón nguyên thủ và lãnh đạo cấp cao. Đã thanh toán 1 tỷ VNĐ qua tài khoản Escrow.','2026-11-04 17:38:16');
/*!40000 ALTER TABLE `orders_deposits` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `test_drive_bookings`
--

DROP TABLE IF EXISTS `test_drive_bookings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `test_drive_bookings` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `car_id` bigint NOT NULL,
  `sales_rep_id` bigint DEFAULT NULL,
  `branch_id` bigint DEFAULT NULL,
  `customer_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone_number` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `preferred_date` date NOT NULL,
  `preferred_time` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT '10:00',
  `location_type` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT 'AT_SHOWROOM',
  `driver_license_no` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `notes` text COLLATE utf8mb4_unicode_ci,
  `status` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT 'PENDING',
  `ip_address` varchar(45) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `fk_booking_car` (`car_id`),
  KEY `fk_booking_sales_rep` (`sales_rep_id`),
  KEY `fk_booking_branch` (`branch_id`),
  KEY `idx_bookings_date` (`preferred_date`),
  KEY `idx_bookings_status` (`status`),
  CONSTRAINT `fk_booking_branch` FOREIGN KEY (`branch_id`) REFERENCES `showroom_branches` (`id`) ON DELETE SET NULL,
  CONSTRAINT `fk_booking_car` FOREIGN KEY (`car_id`) REFERENCES `cars` (`id`) ON DELETE CASCADE,
  CONSTRAINT `fk_booking_sales_rep` FOREIGN KEY (`sales_rep_id`) REFERENCES `sales_reps` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `test_drive_bookings`
--

LOCK TABLES `test_drive_bookings` WRITE;
/*!40000 ALTER TABLE `test_drive_bookings` DISABLE KEYS */;
INSERT INTO `test_drive_bookings` VALUES (1,1,3,1,'Doãn Quốc Đam','0901234567','dam.doan@cinema.vn','2026-11-15','09:30','AT_SHOWROOM','B2-010293847592','Trải nghiệm chế độ lái Race Mode và hệ thống xả thể thao AMG Performance.','CONFIRMED','127.0.0.1','2026-11-04 17:38:16'),(2,2,1,2,'Bà Mai Thị Liên','0918889999','lien.mai@pharma.vn','2026-11-20','15:00','HOME_DELIVERY','B1-079182736451','Mang xe Maybach đến khu đô thị Phú Mỹ Hưng để khảo sát ghế thương gia cho Chủ tịch HĐQT.','CONFIRMED','127.0.0.1','2026-11-04 17:38:16'),(3,3,2,1,'Trần Tuấn Kiệt','0938887777','kiet.tran@racing.com','2026-11-25','08:00','PRIVATE_TRACK','C-001298374652','Đăng ký lái thử Porsche GT3 RS tại đường đua khép kín F1 Mỹ Đình.','PENDING','113.160.88.90','2026-11-04 17:38:16');
/*!40000 ALTER TABLE `test_drive_bookings` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `leads_consultation`
--

DROP TABLE IF EXISTS `leads_consultation`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `leads_consultation` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `car_id` bigint NOT NULL,
  `sales_rep_id` bigint DEFAULT NULL,
  `customer_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone_number` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `province` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `payment_plan` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT 'CASH',
  `notes` text COLLATE utf8mb4_unicode_ci,
  `status` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT 'NEW',
  `ip_address` varchar(45) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `fk_lead_sales_rep` (`sales_rep_id`),
  KEY `idx_leads_car` (`car_id`),
  KEY `idx_leads_status` (`status`),
  KEY `idx_leads_phone` (`phone_number`),
  CONSTRAINT `fk_lead_car` FOREIGN KEY (`car_id`) REFERENCES `cars` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `fk_lead_sales_rep` FOREIGN KEY (`sales_rep_id`) REFERENCES `sales_reps` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `leads_consultation`
--

LOCK TABLES `leads_consultation` WRITE;
/*!40000 ALTER TABLE `leads_consultation` DISABLE KEYS */;
INSERT INTO `leads_consultation` VALUES (1,2,1,'Nguyễn Đức Anh','0988776655','ducanh.nguyen@corporation.vn','Hà Nội','LEASE','Cần tư vấn gói khấu trừ thuế doanh nghiệp 180 triệu/tháng và giao xe tận biệt thự Ciputra.','QUOTED','113.190.234.12','2026-11-04 17:38:16'),(2,3,2,'Phạm Hoàng Nam','0903334444','nam.pham@supercars-club.vn','TP. Hồ Chí Minh','CASH','Tư vấn gói trang bị Weissach Package và lịch bàn giao sớm nhất trong quý này.','CONTACTED','14.161.42.88','2026-11-04 17:38:16'),(3,1,3,'Vũ Thị Bích Ngọc','0919998877','bichngoc.vu@invest.com','Đà Nẵng','INSTALLMENT','Quan tâm màu sơn Solarbeam Gold và thủ tục trả góp ngân hàng 70% giá trị xe.','NEW','118.69.182.5','2026-11-04 17:38:16'),(4,4,3,'Trương Quốc Bảo','0972223344','bao.truong@techgroup.vn','Hải Phòng','CASH','Yêu cầu báo giá lăn bánh trọn gói biển số Hải Phòng cho BMW M4 Competition.','NEW','27.72.101.45','2026-11-04 17:38:16');
/*!40000 ALTER TABLE `leads_consultation` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `car_inventory`
--

DROP TABLE IF EXISTS `car_inventory`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `car_inventory` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `car_id` bigint NOT NULL,
  `branch_id` bigint NOT NULL,
  `vin_number` varchar(17) COLLATE utf8mb4_unicode_ci NOT NULL,
  `exterior_color` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `interior_color` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `production_year` int NOT NULL,
  `mileage_km` int DEFAULT '0',
  `status` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT 'IN_STOCK',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `vin_number` (`vin_number`),
  KEY `fk_inv_car` (`car_id`),
  KEY `fk_inv_branch` (`branch_id`),
  KEY `idx_inventory_vin` (`vin_number`),
  KEY `idx_inventory_status` (`status`),
  CONSTRAINT `fk_inv_branch` FOREIGN KEY (`branch_id`) REFERENCES `showroom_branches` (`id`) ON DELETE RESTRICT,
  CONSTRAINT `fk_inv_car` FOREIGN KEY (`car_id`) REFERENCES `cars` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `car_inventory`
--

LOCK TABLES `car_inventory` WRITE;
/*!40000 ALTER TABLE `car_inventory` DISABLE KEYS */;
INSERT INTO `car_inventory` VALUES (1,1,1,'WDD2053871F982310','Solarbeam Gold Metallic','Black Nappa AMG Carbon',2023,15,'DISPLAY_ONLY','2026-11-04 17:38:16'),(2,1,2,'WDD2053871F982311','Obsidian Black Metallic','Red Pepper Nappa Leather',2023,20,'IN_STOCK','2026-11-04 17:38:16'),(3,2,1,'WDD2231761A094821','Obsidian Black Maybach','Macchiato Beige Exclusive Nappa',2024,8,'RESERVED','2026-11-04 17:38:16'),(4,2,2,'WDD2231761A094822','Kalahari Gold Metallic','Sienna Brown Maybach Exclusive',2024,12,'IN_STOCK','2026-11-04 17:38:16'),(5,3,1,'WP0AF2A97RS298104','Ice Grey Metallic','Weissach Clubsport Carbon',2024,5,'IN_STOCK','2026-11-04 17:38:16'),(6,4,2,'WBS43AY02RFP84912','Isle of Man Green Metallic','Kyalami Orange / Black Merino Leather',2024,18,'IN_STOCK','2026-11-04 17:38:16');
/*!40000 ALTER TABLE `car_inventory` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `car_colors`
--

DROP TABLE IF EXISTS `car_colors`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `car_colors` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `car_id` bigint NOT NULL,
  `color_name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `hex_code` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL,
  `side_image_url` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_colors_car` (`car_id`),
  CONSTRAINT `fk_color_car` FOREIGN KEY (`car_id`) REFERENCES `cars` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `car_colors`
--

LOCK TABLES `car_colors` WRITE;
/*!40000 ALTER TABLE `car_colors` DISABLE KEYS */;
INSERT INTO `car_colors` VALUES (1,1,'Solarbeam Gold Metallic','#dfaf76','cac-loai-xe/mercedes_c63_stage.png'),(2,1,'Jupiter Red Magno','#dc2626','cac-loai-xe/mercedes_c63_stage.png'),(3,1,'Brilliant Blue Metallic','#2563eb','cac-loai-xe/mercedes_c63_stage.png'),(4,1,'Obsidian Black Metallic','#000000','cac-loai-xe/mercedes_c63_stage.png'),(5,2,'Obsidian Black Maybach','#000000','cac-loai-xe/maybach_s400.png'),(6,2,'Kalahari Gold Metallic','#e5c07b','cac-loai-xe/maybach_s400.png'),(7,2,'High-Tech Silver','#d1d5db','cac-loai-xe/maybach_s400.png'),(8,2,'Nautic Blue Metallic','#1e3a8a','cac-loai-xe/maybach_s400.png'),(9,3,'Ice Grey Metallic','#d1d5db','cac-loai-xe/porsche_stage.png'),(10,3,'Guards Red Racing','#dc2626','cac-loai-xe/porsche_stage.png'),(11,3,'Shark Blue Track','#0284c7','cac-loai-xe/porsche_stage.png'),(12,3,'Python Green GT','#16a34a','cac-loai-xe/porsche_stage.png'),(13,4,'Isle of Man Green Metallic','#15803d','cac-loai-xe/bmw_m4.png'),(14,4,'Sao Paulo Yellow','#eab308','cac-loai-xe/bmw_m4.png'),(15,4,'Toronto Red Metallic','#dc2626','cac-loai-xe/bmw_m4.png'),(16,4,'Black Sapphire Metallic','#000000','cac-loai-xe/bmw_m4.png');
/*!40000 ALTER TABLE `car_colors` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `car_gallery`
--

DROP TABLE IF EXISTS `car_gallery`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `car_gallery` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `caption` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `image_url` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `car_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `FK4bku9mi3bide9qqxbnnw91i08` (`car_id`),
  CONSTRAINT `FK4bku9mi3bide9qqxbnnw91i08` FOREIGN KEY (`car_id`) REFERENCES `cars` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `car_gallery`
--

LOCK TABLES `car_gallery` WRITE;
/*!40000 ALTER TABLE `car_gallery` DISABLE KEYS */;
/*!40000 ALTER TABLE `car_gallery` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `car_hotspots`
--

DROP TABLE IF EXISTS `car_hotspots`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `car_hotspots` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `car_id` bigint NOT NULL,
  `title` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `pos_x_percent` float NOT NULL,
  `pos_y_percent` float NOT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_hotspots_car` (`car_id`),
  CONSTRAINT `fk_hotspot_car` FOREIGN KEY (`car_id`) REFERENCES `cars` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `car_hotspots`
--

LOCK TABLES `car_hotspots` WRITE;
/*!40000 ALTER TABLE `car_hotspots` DISABLE KEYS */;
INSERT INTO `car_hotspots` VALUES (1,1,'Panorama Roof','Cửa sổ trời toàn cảnh panorama cách nhiệt chống 99.8% tia cực tím mang lại ánh sáng ngập tràn khoang lái.',48,22),(2,1,'AMG Night Pack','Gói ngoại thất đen bóng AMG Night Package cá tính, viền cửa sổ và ốp gương chiếu hậu sợi carbon.',27,47),(3,1,'AMG Body Styl','Body kit khí động học AMG mở rộng thân xe, hốc gió làm mát phanh và thanh nẹp sườn hạ thấp trọng tâm.',48,58),(4,1,'Pure Perform','Hệ thống phanh gốm Carbon-Ceramic 6 piston siêu nhẹ, đĩa phanh đục lỗ tản nhiệt kích thước lớn 402mm.',74,65),(5,2,'Maybach Grille','Lưới tản nhiệt mạ chrome sáng bóng với các nan dọc thanh lịch mang đậm phong thái chủ tịch.',88,48),(6,2,'First-Class Suite','Khoang hành khách thương gia với ghế ngả 43.5 độ bọc da Nappa cao cấp và bệ đỡ bắp chân sưởi ấm.',42,32),(7,2,'Monoblock Wheels','Mâm đúc hợp kim Maybach Monoblock 20-inch đánh bóng thủ công với logo hai chữ M huyền thoại.',22,70),(8,2,'Acoustic Comfort','Kính cách âm hai lớp phản xạ hồng ngoại và hệ thống khử tiếng ồn chủ động Burmester 4D.',62,30),(9,3,'Active DRS Wing','Cánh gió carbon 2 tầng chủ động với van DRS thủy lực điều chỉnh góc nghiêng theo thời gian thực.',15,20),(10,3,'Carbon Hood Vents','Nắp ca-pô carbon tích hợp khe thoát gió làm mát két nước trung tâm và dẫn hướng luồng khí.',78,42),(11,3,'Center-Lock Wheels','Mâm rèn hợp kim Magie khóa tâm đơn kiểu xe đua giải Le Mans siêu nhẹ và bền bỉ.',24,72),(12,3,'Weissach Roof','Mui xe làm từ sợi carbon trần phủ bóng giúp cắt giảm trọng lượng và hạ thấp trọng tâm xe.',50,18),(13,4,'Carbon M Roof','Nóc xe sợi carbon gia cường CFRP siêu nhẹ tối ưu trọng tâm khí động học khi vào cua tốc độ cao.',47,22),(14,4,'M Kidney Grille','Lưới tản nhiệt đôi M không khung thẳng đứng tối đa hóa luồng khí nạp làm mát động cơ Biturbo.',88,54),(15,4,'M Compound Brakes','Hệ thống phanh hiệu năng cao M 6-piston với kẹp phanh sơn đỏ thể thao và đĩa phanh hợp kim tản nhiệt kép.',76,66),(16,4,'M Quad Exhausts','Hệ thống ống xả kép 4 họng mạ chrome đen thể thao với van bướm điều khiển điện tử cho âm thanh gầm vang.',16,65);
/*!40000 ALTER TABLE `car_hotspots` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cars`
--

DROP TABLE IF EXISTS `cars`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cars` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `slug` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `brand_id` bigint NOT NULL,
  `model` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `year` int NOT NULL,
  `price` bigint NOT NULL,
  `category` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `badge_title` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `badge_subtitle` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `hero_image` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `seats` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT '4 Chỗ VIP',
  `acceleration` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `horsepower` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `top_speed` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `engine` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `transmission` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `slug` (`slug`),
  KEY `idx_cars_slug` (`slug`),
  KEY `idx_cars_brand` (`brand_id`),
  CONSTRAINT `fk_car_brand` FOREIGN KEY (`brand_id`) REFERENCES `brands` (`id`) ON DELETE RESTRICT
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cars`
--

LOCK TABLES `cars` WRITE;
/*!40000 ALTER TABLE `cars` DISABLE KEYS */;
INSERT INTO `cars` VALUES (1,'mercedes-c63-amg',1,'AMG C 63 S Coupe',2023,5290000000,'Coupe','COUPE HIỆU NĂNG CAO','AMG PERFORMANCE','cac-loai-xe/mercedes_c63_stage.png','4 Chỗ VIP','3.7s','503 HP','290 km/h','Handcrafted AMG 4.0L V8 biturbo','AMG SPEEDSHIFT MCT 9-speed','A handcrafted 503-hp biturbo V8 unleashes a 516-lb-ft torrent of torque. Aggressive AMG widebody styling envelops advanced track-honed technologies, dynamic engine mounts, and electronically controlled limited-slip differential for unsurpassed high-speed cornering agility.','2026-11-04 17:38:16'),(2,'maybach-s450',2,'S450 4MATIC',2024,8199000000,'Sedan','SEDAN CHỦ TỊCH','BESPOKE THEO YÊU CẦU','cac-loai-xe/maybach_s400.png','4 Chỗ VIP First-Class','4.9s','367 HP','250 km/h','3.0L V6 Biturbo EQ Boost Mild-Hybrid','9G-TRONIC 9-Speed First-Class','The pinnacle of German luxury craftsmanship. Equipped with a refined 3.0-liter inline-6 biturbo engine with 48V mild hybrid EQ Boost, AIRMATIC suspension, and executive rear suites reclined at 43.5 degrees featuring Burmester High-End 4D surround sound and champagne refrigeration.','2026-11-04 17:38:16'),(3,'porsche-911-gt3-rs',3,'911 GT3 RS (992)',2024,17990000000,'Hypercar','XE ĐUA ĐƯỜNG PHỐ','WEISSACH PACKAGE','cac-loai-xe/porsche_stage.png','2 Chỗ Đua Carbon','3.2s','525 HP','296 km/h','4.0L Naturally Aspirated Boxer 6-Cylinder','7-Speed Dual-Clutch PDK','A purebred motorsport homologation legal for the road. Features a high-revving 4.0-liter naturally aspirated flat-six engine screaming up to 9,000 RPM, connected to an F1-derived Drag Reduction System (DRS) generating up to 860 kg of active downforce at track speed.','2026-11-04 17:38:16'),(4,'bmw-m4-competition',4,'M4 Competition Coupe',2024,5599000000,'Coupe','COUPE THỂ THAO','M PERFORMANCE','cac-loai-xe/bmw_m4.png','4 Chỗ Thể Thao','3.5s','503 HP','290 km/h','3.0L BMW M TwinPower Turbo Inline-6','8-Speed M Steptronic with Drivelogic','High-performance sports coupe precision-engineered with BMW M TwinPower Turbo inline 6-cylinder engine delivering 503 hp and 650 Nm of torque. Features carbon-fiber reinforced roof, active M Differential, and M Drive Professional with 10-stage traction control.','2026-11-04 17:38:16');
/*!40000 ALTER TABLE `cars` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sales_reps`
--

DROP TABLE IF EXISTS `sales_reps`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sales_reps` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `full_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `title` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT 'Chuyên Viên Tư Vấn Siêu Xe VIP',
  `email` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `avatar_url` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `rating` decimal(2,1) DEFAULT '5.0',
  `active` tinyint(1) DEFAULT '1',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `code` (`code`),
  UNIQUE KEY `email` (`email`),
  KEY `idx_sales_reps_code` (`code`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sales_reps`
--

LOCK TABLES `sales_reps` WRITE;
/*!40000 ALTER TABLE `sales_reps` DISABLE KEYS */;
INSERT INTO `sales_reps` VALUES (1,'SR-MAYBACH-01','Trần Đình Long','Giám Đốc Bán Hàng Phân Khúc Maybach & Bespoke','long.tran@luxprime.vn','0908889999','https://images.unsplash.com/photo-1560250097-0b93528c311a?w=400&auto=format&fit=crop&q=80',5.0,1,'2026-11-04 17:38:16'),(2,'SR-PORSCHE-02','Lê Hoàng Minh','Chuyên Viên Cao Cấp Porsche GT & Motorsport','minh.le@luxprime.vn','0912345678','https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=400&auto=format&fit=crop&q=80',4.9,1,'2026-11-04 17:38:16'),(3,'SR-BMW-03','Nguyễn Thùy Chi','Trưởng Nhóm Tư Vấn Khách Hàng Doanh Nghiệp (B2B)','chi.nguyen@luxprime.vn','0934567890','https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=400&auto=format&fit=crop&q=80',4.9,1,'2026-11-04 17:38:16');
/*!40000 ALTER TABLE `sales_reps` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `showroom_branches`
--

DROP TABLE IF EXISTS `showroom_branches`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `showroom_branches` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `address` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `hotline` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `operating_hours` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT '08:00 - 20:00 (Thứ 2 - Chủ Nhật)',
  `latitude` decimal(10,7) DEFAULT NULL,
  `longitude` decimal(10,7) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `code` (`code`),
  KEY `idx_branches_code` (`code`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `showroom_branches`
--

LOCK TABLES `showroom_branches` WRITE;
/*!40000 ALTER TABLE `showroom_branches` DISABLE KEYS */;
INSERT INTO `showroom_branches` VALUES (1,'HN-FLAGSHIP','LuxPrime Flagship Showroom Hà Nội','Số 01 Ngô Quyền, Phường Tràng Tiền, Quận Hoàn Kiếm, Hà Nội','1900 8888','08:00 - 21:00 (Thứ 2 - Chủ Nhật)',21.0255400,105.8561200,'2026-11-04 17:38:16'),(2,'HCM-SIGNATURE','LuxPrime Signature Lounge TP. Hồ Chí Minh','Số 208 Nguyễn Hữu Cảnh, Vinhomes Central Park, Quận Bình Thạnh, TP.HCM','1900 9999','08:00 - 21:00 (Thứ 2 - Chủ Nhật)',10.7951200,106.7218300,'2026-11-04 17:38:16');
/*!40000 ALTER TABLE `showroom_branches` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `audit_logs`
--

DROP TABLE IF EXISTS `audit_logs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `audit_logs` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `actor_username` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `action` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `target_entity` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `target_id` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `ip_address` varchar(45) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `user_agent` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `details` json DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_audit_actor` (`actor_username`),
  KEY `idx_audit_action` (`action`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `audit_logs`
--

LOCK TABLES `audit_logs` WRITE;
/*!40000 ALTER TABLE `audit_logs` DISABLE KEYS */;
INSERT INTO `audit_logs` VALUES (1,'admin','CREATE_ORDER','orders_deposits','1','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0.0.0','{\"customer\": \"Doãn Quốc Đam\", \"order_code\": \"DEP-202611-C63S-001\", \"deposit_amount\": 500000000}','2026-11-04 17:38:16'),(2,'admin','UPDATE_CAR_PRICE','cars','3','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0.0.0','{\"reason\": \"Điều chỉnh tỷ giá Euro và gói Weissach\", \"car_model\": \"Porsche 911 GT3 RS\", \"new_price\": 17990000000, \"old_price\": 17500000000}','2026-11-04 17:38:16'),(3,'SR-MAYBACH-01','EXPORT_LEADS','leads_consultation','ALL','14.161.42.88','Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Safari/605.1.15','{\"scope\": \"Q4_2026\", \"export_type\": \"EXCEL_VIP_LEADS\", \"record_count\": 4}','2026-11-04 17:38:16');
/*!40000 ALTER TABLE `audit_logs` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-04  4:14:51
