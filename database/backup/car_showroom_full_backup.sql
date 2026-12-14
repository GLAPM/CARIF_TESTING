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
-- Table structure for table `after_sales_care`
--

DROP TABLE IF EXISTS `after_sales_care`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `after_sales_care` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `order_id` bigint DEFAULT NULL,
  `vehicle_inventory_id` bigint DEFAULT NULL,
  `user_id` bigint DEFAULT NULL,
  `care_type` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_phone` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `car_label` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `milestone_or_gift` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `due_date` date NOT NULL,
  `estimated_fee_vnd` decimal(15,2) NOT NULL DEFAULT '0.00',
  `status` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'DUE',
  `notes` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_after_order` (`order_id`),
  KEY `idx_after_inventory` (`vehicle_inventory_id`),
  KEY `idx_after_user` (`user_id`),
  CONSTRAINT `fk_after_inventory` FOREIGN KEY (`vehicle_inventory_id`) REFERENCES `vehicle_inventory` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_after_order` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_after_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `after_sales_care`
--

LOCK TABLES `after_sales_care` WRITE;
/*!40000 ALTER TABLE `after_sales_care` DISABLE KEYS */;
INSERT INTO `after_sales_care` VALUES (1,3,10,NULL,'MAINTENANCE','Lê Văn Thịnh','0919223344','BMW M5 Competition (2024)','Bảo dưỡng mốc 5.000 km - Thay dầu M TwinPower & kiểm tra phanh','2026-12-05',18500000.00,'DUE','Nhắc lịch bảo dưỡng định kỳ lần đầu qua Zalo VIP.','2026-11-27 11:03:34'),(2,1,2,2,'BIRTHDAY','Nguyễn Thành Đạt','0988776655','Porsche 911 GT3 (992)','Lẵng hoa Lan Hồ Điệp CAR:IF & Voucher Detailing 15 triệu đ','2026-12-01',15000000.00,'BOOKED','Chuẩn bị quà sinh nhật VIP Platinum.','2026-11-27 11:03:34'),(3,2,5,NULL,'INSURANCE_RENEWAL','Ông Đỗ Minh Quân','0988112233','Porsche Cayenne Turbo GT','Gia hạn bảo hiểm vật chất thân vỏ Liberty 1.5%','2026-12-18',215400000.00,'CONTACTING','Chuyên viên đang gửi hợp đồng tái tục ưu đãi.','2026-11-27 11:03:34');
/*!40000 ALTER TABLE `after_sales_care` ENABLE KEYS */;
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

--
-- Table structure for table `brands`
--

DROP TABLE IF EXISTS `brands`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `brands` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `slug` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `country` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `logo_url` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'ACTIVE',
  `description` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_brands_name` (`name`),
  UNIQUE KEY `uk_brands_slug` (`slug`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `brands`
--

LOCK TABLES `brands` WRITE;
/*!40000 ALTER TABLE `brands` DISABLE KEYS */;
INSERT INTO `brands` VALUES (1,'Porsche','porsche','Đức (Stuttgart)','logo/porsche_logo.png','ACTIVE','Di sản 75 năm xe thể thao đường đua thuần chất từ Stuttgart-Zuffenhausen.','2026-11-27 11:03:34'),(2,'BMW','bmw','Đức (Munich)','logo/bmw_logo.svg','ACTIVE','Hiệu năng đỉnh cao BMW M Motorsport và dòng xe sang trọng BMW Luxury Class.','2026-11-27 11:03:34');
/*!40000 ALTER TABLE `brands` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `car_3d_configs`
--

DROP TABLE IF EXISTS `car_3d_configs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `car_3d_configs` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `car_model_id` bigint NOT NULL,
  `config_code` varchar(60) COLLATE utf8mb4_unicode_ci NOT NULL,
  `color_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `color_code` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL,
  `color_hex` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `wheel_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `caliper_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `interior_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `glb_model_path` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `paint_keyword` varchar(60) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'carpaint',
  `model_scale` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '100 100 100',
  `option_price_vnd` decimal(15,2) NOT NULL DEFAULT '0.00',
  `is_default` tinyint(1) NOT NULL DEFAULT '0',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_car_3d_configs_code` (`config_code`),
  KEY `idx_car_3d_model` (`car_model_id`),
  CONSTRAINT `fk_car_3d_model` FOREIGN KEY (`car_model_id`) REFERENCES `car_models` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `car_3d_configs`
--

LOCK TABLES `car_3d_configs` WRITE;
/*!40000 ALTER TABLE `car_3d_configs` DISABLE KEYS */;
INSERT INTO `car_3d_configs` VALUES (1,1,'CFG-911GT3-RED','Guards Red','84A','#D50000','Mâm 20/21\" GT3 Forged','Vàng Gốm PCCB','Race-Tex Đen Chỉ Đỏ','./Porsche/Porsche_3D/2023_porsche_911_gt3_rs_992.glb','carpaint','100 100 100',0.00,1),(2,1,'CFG-911GT3-SHK','Shark Blue','D5C','#0072CE','Mâm Dymag Carbon','Đỏ Racing Red','Race-Tex Đen Chỉ Xanh','./Porsche/Porsche_3D/2023_porsche_911_gt3_rs_992.glb','carpaint','100 100 100',240000000.00,0),(3,2,'CFG-911DAK-RAL','Roughroads White/Blue','RAL','#F4F4F6','Mâm Rallye 19/20\" White','Đen Anodized','Shadegreen Race-Tex','./Porsche/Porsche_3D/2023_porsche_911_dakar_rallye_design_package.glb','paint','100 100 100',0.00,1),(4,3,'CFG-718GT4-PYT','Python Green','3I','#00A859','Mâm 20\" 718 GT4 RS Forged','Vàng PCCB','Alcantara Đen Chỉ Vàng','./Porsche/Porsche_3D/porsche_718_cayman_gt4.glb','carpaint','100 100 100',0.00,1),(5,4,'CFG-TAYCAN-CAR','Carmine Red','0L','#931320','Mâm 21\" Mission E Design','Trắng PSCB','Club Leather Truffle Brown','./Porsche/Porsche_3D/porsche_taycan_turbo_s.glb','carpaint','100 100 100',0.00,1),(6,5,'CFG-PANAM-NBL','Night Blue Metallic','M5R','#0F1E38','Mâm 21\" Panamera Exclusive','Đỏ Carmine','Leather Saddle Brown','./Porsche/Porsche_3D/porsche_panamera_turbo.glb','carpaint','100 100 100',0.00,1),(7,6,'CFG-MACAN-BLU','Gentian Blue Metallic','1A','#0072CE','Mâm 21\" RS Spyder Black','Đỏ Tiêu Chuẩn','Race-Tex GTS Carmine','./Porsche/Porsche_3D/porsche_macan_gts.glb','body','100 100 100',0.00,1),(8,7,'CFG-CAYEN-GRY','Arctic Grey','M7K','#A6A9AA','Mâm 22\" GT Design Neodyme','Vàng PCCB','Alcantara GT Neodyme','./Porsche/Porsche_3D/porsche_cayenne_turbo_gt.glb','car','100 100 100',0.00,1),(9,8,'CFG-BMWM4-IOM','Isle of Man Green','C4G','#164E40','Mâm 19/20\" M Forged 826M','Đỏ M Compound','Merino Kyalami Orange','./BMW/BMW 3D/bmw_m4_competition.glb','body','100 100 100',0.00,1),(10,9,'CFG-BMWXM-CAP','Cape York / NightGold','C28','#4A605C','Mâm 23\" Star-Spoke 923M','Đỏ M Sport','Vintage Coffee Merino','./BMW/BMW 3D/2023_bmw_xm.glb','cape_york','0.035 0.035 0.035',0.00,1),(11,10,'CFG-BMW3-PRT','Portimao Blue Metallic','C31','#1C69D4','Mâm 18\" M Double-Spoke 848M','Xanh M Sport','Sensatec Black Đục Lỗ','./BMW/BMW 3D/bmw_3.glb','carpaint','100 100 100',0.00,1),(12,11,'CFG-BMWX7-CBK','Carbon Black Metallic','416','#121622','Mâm 22\" Individual V-Spoke','Xanh M Sport','Merino Tartufo Individual','./BMW/BMW 3D/bmw_x7_m60i.glb','body','1 1 1',0.00,1),(13,12,'CFG-BMWM5-MRB','Marina Bay Blue','C1K','#0B4C8F','Mâm 20\" M Y-Spoke 789M','Vàng M Carbon Ceramic','Full Merino Silverstone','./BMW/BMW 3D/bmw_m5_sedan.glb','paint','100 100 100',0.00,1),(14,13,'CFG-BMWM2-BLK','Black Sapphire Adro Kit','475','#1C1D21','Mâm 19/20\" M930 Jet Black','Đỏ M Compound','Vernasca Black Blue-Stitch','./BMW/BMW 3D/2023_bmw_m2_g87_adro_carbon_fiber_aero_body_kit.glb','paint','100 100 100',0.00,1);
/*!40000 ALTER TABLE `car_3d_configs` ENABLE KEYS */;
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
-- Table structure for table `car_models`
--

DROP TABLE IF EXISTS `car_models`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `car_models` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `brand_id` bigint NOT NULL,
  `slug` varchar(120) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `segment` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `model_year` int NOT NULL,
  `hero_image_url` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `detail_page` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `badge_label` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `description` text COLLATE utf8mb4_unicode_ci,
  `is_active` tinyint(1) NOT NULL DEFAULT '1',
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_car_models_slug` (`slug`),
  KEY `idx_car_models_brand` (`brand_id`),
  CONSTRAINT `fk_car_models_brand` FOREIGN KEY (`brand_id`) REFERENCES `brands` (`id`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `car_models`
--

LOCK TABLES `car_models` WRITE;
/*!40000 ALTER TABLE `car_models` DISABLE KEYS */;
INSERT INTO `car_models` VALUES (1,1,'porsche-911-gt3','Porsche 911 GT3 (992)','Track Coupe',2025,'Porsche/Porches911 GT3.png','detail_porsche_911_gt3.html','Track Icon','Động cơ Boxer 6 xi-lanh hút khí tự nhiên 9.000 RPM cùng cánh gió sau Swan-Neck tạo lực ép 385kg.',1,'2026-11-27 11:03:34'),(2,1,'porsche-911-dakar','Porsche 911 Dakar','All-Terrain Legend',2024,'Porsche/Porsche-911-Dakar.png','detail_porsche_911_dakar.html','Limited Edition','Phiên bản giới hạn 2.500 chiếc toàn cầu với hệ thống nâng gầm thủy lực +80mm và gói Rallye Design.',1,'2026-11-27 11:03:34'),(3,1,'porsche-718','Porsche 718 Cayman GT4 / GTS','Mid-Engine Sport',2024,'Porsche/Porsche_718.png','detail_porsche_718.html','Mid-Engine Purity','Cân bằng 50:50 động cơ đặt giữa Boxer 4.0L NA kết hợp treo thích ứng PASM.',1,'2026-11-27 11:03:34'),(4,1,'porsche-taycan','Porsche Taycan Turbo S','Electric Hyper-Tourer',2025,'Porsche/Porches Taycan.png','detail_porsche_taycan.html','800V E-Performance','Kiến trúc thuần điện 800V sản sinh 750 HP, sạc nhanh 5-80% trong 18 phút, phanh gốm PCCB.',1,'2026-11-27 11:03:34'),(5,1,'porsche-panamera','Porsche Panamera GTS / Turbo','Executive Saloon',2025,'Porsche/Porsche_Panamera.png','detail_porsche_panamera.html','Gran Turismo','Saloon 4 chỗ hạng sang trang bị động cơ V8 Twin-Turbo và treo khí nén 3 buồng.',1,'2026-11-27 11:03:34'),(6,1,'porsche-macan','Porsche Macan GTS','Compact Sport SUV',2025,'Porsche/Porsche_Macan.png','detail_porsche_macan.html','Dynamic SUV','SUV thể thao linh hoạt động cơ 2.9L Twin-Turbo V6 kết hợp phanh phủ gốm PSCB.',1,'2026-11-27 11:03:34'),(7,1,'porsche-cayenne','Porsche Cayenne Turbo GT','High-Performance SUV',2025,'Porsche/Porsche_Cayenne.png','detail_porsche_cayenne.html','Nurburgring Record','SUV thương mại nhanh nhất Nürburgring với động cơ V8 650 HP và ống xả Titanium.',1,'2026-11-27 11:03:34'),(8,2,'bmw-m4-competition','BMW M4 Competition Coupe (2025)','M Track Coupe',2025,'BMW/2025-bmw-4-series-m4-coupe-model-trim-8852744b0ed8-600x300.png','detail_bmw_m4.html','M Power Icon','Động cơ S58 3.0L Bi-Turbo 510 HP kết hợp hệ dẫn động M xDrive và chế độ Drift 2WD.',1,'2026-11-27 11:03:34'),(9,2,'bmw-xm-label-red','BMW XM (2026)','M Hybrid Luxury SUV',2026,'BMW/2023 BMW XM.png','detail_bmw_xm.html','M Hybrid Flagship','Siêu SUV M Hybrid kết hợp V8 4.4L và mô-tơ điện, khoang sau M Lounge trần xe lăng kính 3D.',1,'2026-11-27 11:03:34'),(10,2,'bmw-3-series','BMW 3 Series Sedan (330i M Sport)','Sports Sedan',2025,'BMW/2021-BMW-3-Series-hero.png','detail_bmw_3.html','THE 3 Legend','Sedan thể thao cân bằng 50:50 trang bị màn hình cong BMW Curved Display 14.9 inch.',1,'2026-11-27 11:03:34'),(11,2,'bmw-x7-m60i','BMW X7 M60i xDrive (2026)','7-Seater Luxury SUV',2026,'BMW/2026-bmw-x7-m60i.png','detail_bmw_x7.html','Flagship SAV','SUV 7 chỗ V8 4.4L Mild-Hybrid 48V, treo khí nén 2 cầu và cửa sổ trời Sky Lounge.',1,'2026-11-27 11:03:34'),(12,2,'bmw-m5-competition','BMW M5 Competition (2024)','Super Sedan',2024,'BMW/BMW M5.png','detail_bmw_m5.html','Executive M','Siêu sedan V8 4.4L Bi-Turbo 625 HP tăng tốc 0-100 km/h trong 3.2 giây.',1,'2026-11-27 11:03:34'),(13,2,'bmw-m2-coupe','BMW M2 Coupe (2024)','Compact M Coupe',2024,'BMW/BMW M2.png','detail_bmw_m2.html','Pure M Compact','Coupe cầu sau thuần chất động cơ I6 460 HP tích hợp gói carbon Adro Aero.',1,'2026-11-27 11:03:34');
/*!40000 ALTER TABLE `car_models` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `car_variants`
--

DROP TABLE IF EXISTS `car_variants`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `car_variants` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `car_model_id` bigint NOT NULL,
  `sku` varchar(60) COLLATE utf8mb4_unicode_ci NOT NULL,
  `variant_code` varchar(80) COLLATE utf8mb4_unicode_ci NOT NULL,
  `variant_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `price_vnd` decimal(15,2) NOT NULL,
  `engine_spec` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `horsepower` int NOT NULL,
  `torque_nm` int NOT NULL,
  `acceleration_sec` decimal(4,1) NOT NULL,
  `top_speed_kmh` int NOT NULL,
  `transmission` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `drivetrain` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `seats` int NOT NULL DEFAULT '4',
  `is_default` tinyint(1) NOT NULL DEFAULT '0',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_car_variants_sku` (`sku`),
  UNIQUE KEY `uk_car_variants_code` (`variant_code`),
  KEY `idx_car_variants_model` (`car_model_id`),
  CONSTRAINT `fk_car_variants_model` FOREIGN KEY (`car_model_id`) REFERENCES `car_models` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `car_variants`
--

LOCK TABLES `car_variants` WRITE;
/*!40000 ALTER TABLE `car_variants` DISABLE KEYS */;
INSERT INTO `car_variants` VALUES (1,1,'SKU-POR-911-GT3','porsche-911-gt3-std','911 GT3 RS (992) Weissach Track',17990000000.00,'4.0L NA Flat-6 (9,000 RPM)',525,465,3.2,296,'7-Speed PDK','RWD Rear-Axle Steering',2,1),(2,2,'SKU-POR-911-DAK','porsche-911-dakar-std','911 Dakar Rallye 1984 Package',16290000000.00,'3.0L Bi-Turbo Boxer-6',473,570,3.4,240,'8-Speed PDK Rallye','AWD + Lift 80mm',2,1),(3,3,'SKU-POR-718-GT4','porsche-718-gt4-std','718 Cayman GT4 RS / GTS 4.0',4850000000.00,'4.0L NA Boxer-6 Mid-Engine',400,420,4.0,288,'7-Speed PDK','RWD PTV Differential',2,1),(4,4,'SKU-POR-TYC-TUR','porsche-taycan-turbo-s','Taycan Turbo S (800V EV)',9550000000.00,'Dual Permanent Magnet EV 800V',750,1050,2.8,260,'2-Speed Rear EV','AWD PTV Plus',4,1),(5,5,'SKU-POR-PAN-GTS','porsche-panamera-gts','Panamera GTS V8',8920000000.00,'4.0L Twin-Turbo V8',473,620,3.9,300,'8-Speed PDK','AWD PTM',4,1),(6,6,'SKU-POR-MAC-GTS','porsche-macan-gts','Macan GTS Sport SUV',4750000000.00,'2.9L Twin-Turbo V6',434,550,4.3,272,'7-Speed PDK','AWD Air Suspension',5,1),(7,7,'SKU-POR-CAY-TUR','porsche-cayenne-turbo-gt','Cayenne Turbo GT',14360000000.00,'4.0L Bi-Turbo V8',650,850,3.3,305,'8-Speed Tiptronic S','AWD PCCB',4,1),(8,8,'SKU-BMW-M4-COMP','bmw-m4-xdrive','M4 Competition M xDrive',5699000000.00,'3.0L S58 M TwinPower I6',510,650,3.5,290,'8-Speed M Steptronic','M xDrive / 2WD Mode',4,1),(9,9,'SKU-BMW-XM-2026','bmw-xm-v8-hybrid','XM V8 M Hybrid (2026)',10990000000.00,'4.4L V8 M Hybrid',653,800,4.3,270,'8-Speed M Steptronic','M xDrive',5,1),(10,10,'SKU-BMW-330I-MS','bmw-330i-msport','330i M Sport LCI',2199000000.00,'2.0L B48 TwinPower Turbo',258,400,5.8,250,'8-Speed Steptronic Sport','RWD',5,1),(11,11,'SKU-BMW-X7-M60I','bmw-x7-m60i-std','X7 M60i xDrive (7 Seats)',8990000000.00,'4.4L V8 Mild-Hybrid 48V',530,750,4.7,250,'8-Speed Steptronic Sport','xDrive Adaptive Air',7,1),(12,12,'SKU-BMW-M5-COMP','bmw-m5-competition-std','M5 Competition Sedan',11990000000.00,'4.4L V8 M TwinPower Bi-Turbo',625,750,3.2,305,'8-Speed M Steptronic','M xDrive 2WD Drift',5,1),(13,13,'SKU-BMW-M2-G87','bmw-m2-coupe-std','M2 Coupe G87 Adro Carbon',3899000000.00,'3.0L S58 M TwinPower I6',460,550,4.1,285,'8-Speed M Steptronic','RWD Active M Diff',4,1);
/*!40000 ALTER TABLE `car_variants` ENABLE KEYS */;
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
-- Table structure for table `ip_blacklist`
--

DROP TABLE IF EXISTS `ip_blacklist`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `ip_blacklist` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `ip_address` varchar(45) COLLATE utf8mb4_unicode_ci NOT NULL,
  `reason` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `waf_rule` varchar(120) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'SOC Manual Block',
  `threat_score` int NOT NULL DEFAULT '90',
  `blocked_by` bigint DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL DEFAULT '1',
  `blocked_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `expires_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_ip_blacklist_ip` (`ip_address`),
  KEY `idx_blacklist_blocked_by` (`blocked_by`),
  CONSTRAINT `fk_blacklist_user` FOREIGN KEY (`blocked_by`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `ip_blacklist`
--

LOCK TABLES `ip_blacklist` WRITE;
/*!40000 ALTER TABLE `ip_blacklist` DISABLE KEYS */;
INSERT INTO `ip_blacklist` VALUES (1,'185.220.101.5','Tự động khóa: Tấn công Brute-Force vượt ngưỡng 5 lần đăng nhập sai liên tiếp','SOC Auto-Ban: T1110.001 Velocity',94,1,1,'2026-11-27 18:03:34',NULL),(2,'194.26.29.112','Tự động khóa: Quét lỗ hổng Path Traversal trên API quản trị','WAF Rule #401: Path Traversal',88,1,1,'2026-11-27 18:03:34',NULL);
/*!40000 ALTER TABLE `ip_blacklist` ENABLE KEYS */;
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
-- Table structure for table `leads_opportunities`
--

DROP TABLE IF EXISTS `leads_opportunities`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `leads_opportunities` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint DEFAULT NULL,
  `car_model_id` bigint NOT NULL,
  `assigned_admin_id` bigint DEFAULT NULL,
  `customer_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_phone` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_email` varchar(150) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `expected_budget_vnd` decimal(15,2) NOT NULL,
  `stage` varchar(25) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'NEW',
  `source` varchar(80) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'WEBSITE',
  `notes` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_leads_user` (`user_id`),
  KEY `idx_leads_model` (`car_model_id`),
  KEY `idx_leads_admin` (`assigned_admin_id`),
  KEY `idx_leads_stage` (`stage`),
  CONSTRAINT `fk_leads_admin` FOREIGN KEY (`assigned_admin_id`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_leads_model` FOREIGN KEY (`car_model_id`) REFERENCES `car_models` (`id`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_leads_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `leads_opportunities`
--

LOCK TABLES `leads_opportunities` WRITE;
/*!40000 ALTER TABLE `leads_opportunities` DISABLE KEYS */;
INSERT INTO `leads_opportunities` VALUES (1,2,1,1,'Nguyễn Thành Đạt','0988776655','customer@carif.vn',17990000000.00,'DEPOSIT_WAIT','3D_CONFIGURATOR','Đã chốt cấu hình 911 GT3 RS màu Guards Red, chờ đối soát cọc.','2026-11-27 11:03:34'),(2,NULL,9,1,'Ông Đặng Hoàng Nam','0912999888','nam.dh@capital.vn',10990000000.00,'NEW','WEBSITE','Quan tâm khấu trừ thuế doanh nghiệp cho BMW XM (2026).','2026-11-27 11:03:34'),(3,NULL,4,1,'Bùi Tuấn Anh (TechCorp)','0903888777','tuananh@techcorp.vn',9550000000.00,'CONSULTED','WEBSITE','Hỏi về gói lắp trạm sạc Porsche Wallbox tại biệt thự Thảo Điền.','2026-11-27 11:03:34'),(4,NULL,8,1,'Ngô Đức Thắng','0983112233','thang.nd@vip.vn',5699000000.00,'TEST_DRIVE','SHOWROOM_VIP','Đặt lịch trải nghiệm BMW M4 Competition màu Isle of Man Green.','2026-11-27 11:03:34');
/*!40000 ALTER TABLE `leads_opportunities` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `orders`
--

DROP TABLE IF EXISTS `orders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `orders` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `order_code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` bigint DEFAULT NULL,
  `vehicle_inventory_id` bigint NOT NULL,
  `quotation_id` bigint DEFAULT NULL,
  `processed_by` bigint DEFAULT NULL,
  `customer_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_phone` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_email` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_id_card` varchar(30) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `customer_address` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `payment_type` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'DEPOSIT',
  `total_price_vnd` decimal(15,2) NOT NULL,
  `deposit_amount_vnd` decimal(15,2) NOT NULL,
  `paid_amount_vnd` decimal(15,2) NOT NULL DEFAULT '0.00',
  `payment_method` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `payment_status` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'PENDING',
  `delivery_status` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'PENDING',
  `transaction_ref` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `notes` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_orders_code` (`order_code`),
  KEY `idx_orders_user` (`user_id`),
  KEY `idx_orders_inventory` (`vehicle_inventory_id`),
  KEY `idx_orders_quotation` (`quotation_id`),
  KEY `idx_orders_processor` (`processed_by`),
  KEY `idx_orders_status` (`payment_status`,`delivery_status`),
  CONSTRAINT `fk_orders_inventory` FOREIGN KEY (`vehicle_inventory_id`) REFERENCES `vehicle_inventory` (`id`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_orders_processor` FOREIGN KEY (`processed_by`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_orders_quotation` FOREIGN KEY (`quotation_id`) REFERENCES `quotations` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_orders_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `orders`
--

LOCK TABLES `orders` WRITE;
/*!40000 ALTER TABLE `orders` DISABLE KEYS */;
INSERT INTO `orders` VALUES (1,'DH-2026-9042',2,2,1,1,'Nguyễn Thành Đạt','0988776655','customer@carif.vn','079089028811','Khu Đô Thị Sala, TP. Thủ Đức, TP.HCM','DEPOSIT',17990000000.00,1500000000.00,1500000000.00,'BANK_TRANSFER','PARTIAL_PAID','PREPARING','VCB-TXN-88219','Đã nhận cọc 1.5 Tỷ giữ VIN WP0AB2A97RS187001, tặng gói phủ Ceramic 9H.','2026-11-27 11:03:34'),(2,'DH-2026-9041',NULL,5,NULL,1,'Ông Đỗ Minh Quân','0988112233','quan.do@capital.vn','001088019922','Biệt Thự 18 Chateau, Phú Mỹ Hưng, Quận 7, TP.HCM','DEPOSIT',14360000000.00,1000000000.00,1000000000.00,'NAPAS_QR','PARTIAL_PAID','PENDING','NPS-QR-77310','Giữ suất Porsche Cayenne Turbo GT giao trong tháng 12.','2026-11-27 11:03:34'),(3,'DH-2026-9040',NULL,10,NULL,1,'Lê Văn Thịnh','0919223344','thinh.lv@holding.vn','001082011223','Vinhomes Riverside, Long Biên, Hà Nội','FULL_PAYMENT',11990000000.00,11990000000.00,11990000000.00,'BANK_TRANSFER','PAID','DELIVERED','TCB-FULL-55201','Đã tất toán 100% và bàn giao xe kín tận nhà.','2026-11-27 11:03:34');
/*!40000 ALTER TABLE `orders` ENABLE KEYS */;
UNLOCK TABLES;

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
-- Table structure for table `quotations`
--

DROP TABLE IF EXISTS `quotations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `quotations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `quote_code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` bigint DEFAULT NULL,
  `car_variant_id` bigint NOT NULL,
  `car_3d_config_id` bigint DEFAULT NULL,
  `created_by` bigint DEFAULT NULL,
  `customer_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_phone` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `province_code` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'TPHCM',
  `base_price_vnd` decimal(15,2) NOT NULL,
  `registration_tax_vnd` decimal(15,2) NOT NULL,
  `plate_fee_vnd` decimal(15,2) NOT NULL,
  `addons_total_vnd` decimal(15,2) NOT NULL DEFAULT '0.00',
  `discount_vnd` decimal(15,2) NOT NULL DEFAULT '0.00',
  `grand_total_vnd` decimal(15,2) NOT NULL,
  `status` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'SENT',
  `valid_until` date DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_quotations_code` (`quote_code`),
  KEY `idx_quote_user` (`user_id`),
  KEY `idx_quote_variant` (`car_variant_id`),
  KEY `idx_quote_cfg` (`car_3d_config_id`),
  KEY `idx_quote_creator` (`created_by`),
  CONSTRAINT `fk_quote_config` FOREIGN KEY (`car_3d_config_id`) REFERENCES `car_3d_configs` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_quote_creator` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_quote_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_quote_variant` FOREIGN KEY (`car_variant_id`) REFERENCES `car_variants` (`id`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `quotations`
--

LOCK TABLES `quotations` WRITE;
/*!40000 ALTER TABLE `quotations` DISABLE KEYS */;
INSERT INTO `quotations` VALUES (1,'BG-2026-POR-9901',2,1,1,1,'Nguyễn Thành Đạt','0988776655','TPHCM',17990000000.00,1799000000.00,20000000.00,339850000.00,0.00,20148850000.00,'ACCEPTED','2026-12-15','2026-11-27 11:03:34'),(2,'BG-2026-BMW-8802',NULL,8,9,1,'Ngô Đức Thắng','0983112233','HANOI',5699000000.00,683880000.00,20000000.00,155485000.00,50000000.00,6508365000.00,'SENT','2026-12-20','2026-11-27 11:03:34');
/*!40000 ALTER TABLE `quotations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `roles`
--

DROP TABLE IF EXISTS `roles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `roles` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_roles_code` (`code`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `roles`
--

LOCK TABLES `roles` WRITE;
/*!40000 ALTER TABLE `roles` DISABLE KEYS */;
INSERT INTO `roles` VALUES (1,'CUSTOMER','Khách hàng Showroom','Người dùng thường truy cập trang công khai, cấu hình xe 3D và hồ sơ cá nhân. Bị chặn HTTP 403 khi truy cập /admin.','2026-11-27 11:03:34'),(2,'SUPER_ADMIN','Super Admin & SOC Root','Quản trị tối cao (ẩn danh) - Toàn quyền vận hành CRM, Kho VIN, Cấu hình 3D, Đơn cọc, Tài chính, Phân quyền và SOC SIEM.','2026-11-27 11:03:34'),(3,'SALES_CONSULTANT','Chuyên Viên Sales VIP','Chỉ truy cập phân hệ CRM (Cơ hội & Pipeline, Lịch lái thử, Báo giá lăn bánh, Đơn hàng, Khách hàng, Chăm sóc sau bán). Bị chặn 403 ở Kho VIN & SOC.','2026-11-27 11:44:29'),(4,'INVENTORY_MANAGER','Quản Lý Kho VIN','Chỉ truy cập Kho xe VIN, Cấu hình 3D và Danh mục thương hiệu. Bị chặn 403 ở Đơn hàng tài chính & SOC.','2026-11-27 11:44:29');
/*!40000 ALTER TABLE `roles` ENABLE KEYS */;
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
-- Table structure for table `security_events`
--

DROP TABLE IF EXISTS `security_events`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `security_events` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `event_code` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` bigint DEFAULT NULL,
  `actor_email` varchar(150) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `event_type` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL,
  `mitre_technique` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `threat_score` int NOT NULL,
  `severity` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` varchar(25) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'DETECTED',
  `ip_address` varchar(45) COLLATE utf8mb4_unicode_ci NOT NULL,
  `geo_location` varchar(150) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `isp_asn` varchar(150) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `endpoint` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_agent` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `raw_payload` json DEFAULT NULL,
  `resolution_note` text COLLATE utf8mb4_unicode_ci,
  `resolved_by` bigint DEFAULT NULL,
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `resolved_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_security_events_code` (`event_code`),
  KEY `idx_sec_user_id` (`user_id`),
  KEY `idx_sec_resolved_by` (`resolved_by`),
  KEY `idx_sec_ip_created` (`ip_address`,`created_at`),
  KEY `idx_sec_sev_status` (`severity`,`status`),
  CONSTRAINT `fk_sec_events_resolver` FOREIGN KEY (`resolved_by`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_sec_events_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `security_events`
--

LOCK TABLES `security_events` WRITE;
/*!40000 ALTER TABLE `security_events` DISABLE KEYS */;
INSERT INTO `security_events` VALUES (1,'SEC-2026-0001',NULL,'admin.soc@carif.vn','BRUTE_FORCE','T1110.001',94,'CRITICAL','CONTAINED','185.220.101.5','Frankfurt, Đức (Tor Exit Node)','AS205100 F3 Netze e.V.','/api/auth/login','Hydra/9.5 Automated Dictionary Bot','{\"rule\": \"AUTH_VELOCITY_LIMIT\", \"attempts\": 5, \"windowSec\": 14}','Tự động chặn IP vào ip_blacklist và bảo vệ tài khoản Super Admin.',NULL,'2026-11-27 18:03:34',NULL),(2,'SEC-2026-0002',2,'customer@carif.vn','FORBIDDEN_403','T1078',78,'HIGH','DETECTED','14.162.140.89','TP. Hồ Chí Minh, VN','AS7552 Viettel Group','/api/admin/overview','Mozilla/5.0 Chrome/125.0 Windows NT','{\"role\": \"CUSTOMER\", \"httpStatus\": 403, \"requiredRole\": \"SUPER_ADMIN\"}','Tài khoản CUSTOMER cố gắng truy cập trái phép khu vực Back-Office.',NULL,'2026-11-27 18:03:34',NULL),(3,'SEC-2026-0003',NULL,'anonymous','PATH_TRAVERSAL','T1190',88,'HIGH','CONTAINED','194.26.29.112','Moscow, Russia (VPS)','AS49870 Alsycon B.V.','/api/admin/inventory?vin=../../etc/passwd','python-requests/2.31.0','{\"wafRule\": \"WAF-401\", \"signature\": \"DOT_DOT_SLASH\"}','WAF chặn request rà quét lỗ hổng và đưa IP vào danh sách đen.',NULL,'2026-11-27 18:03:34',NULL),(4,'SEC-2026-0004',1,'admin.soc@carif.vn','AUTH_SUCCESS','T1078.003',5,'INFO','RESOLVED','127.0.0.1','Localhost / Nội bộ Showroom','Loopback Interface','/api/auth/login','Mozilla/5.0 Edge/125.0 Windows NT','{\"role\": \"SUPER_ADMIN\", \"mfaVerified\": true}','Phiên đăng nhập hợp lệ của Super Admin Trương Thiên Lộc.',NULL,'2026-11-27 18:03:34',NULL),(5,'SEC-2026-5404',NULL,'admin@carif.vn','FORBIDDEN_403','T1078',78,'HIGH','DETECTED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/admin.html','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"ADMIN\", \"httpStatus\": 403, \"clientGuard\": true, \"requiredRole\": \"SUPER_ADMIN\"}','Tài khoản quyền ADMIN cố tình truy cập trái phép trang quản trị Back-Office.',NULL,'2026-11-27 18:19:38',NULL),(6,'SEC-2026-4788',NULL,'admin@carif.vn','BRUTE_FORCE','T1110.001',55,'MEDIUM','DETECTED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"email\": \"admin@carif.vn\", \"reason\": \"ACCOUNT_NOT_FOUND\"}','Thử đăng nhập với tài khoản không tồn tại.',NULL,'2026-11-27 18:28:57',NULL),(7,'SEC-2026-4342',1,'admin.soc@carif.vn','BRUTE_FORCE','T1110.001',45,'MEDIUM','DETECTED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"attempts\": 1, \"autoLocked\": false, \"maxAllowed\": 5}','Đăng nhập sai mật khẩu (1/5).',NULL,'2026-11-27 18:29:24',NULL),(8,'SEC-2026-8310',NULL,'sales@carif.vn','BRUTE_FORCE','T1110.001',55,'MEDIUM','DETECTED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"email\": \"sales@carif.vn\", \"reason\": \"ACCOUNT_NOT_FOUND\"}','Thử đăng nhập với tài khoản không tồn tại.',NULL,'2026-11-27 18:31:00',NULL),(9,'SEC-2026-9886',1,'admin.soc@carif.vn','BRUTE_FORCE','T1110.001',55,'MEDIUM','DETECTED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"attempts\": 2, \"autoLocked\": false, \"maxAllowed\": 5}','Đăng nhập sai mật khẩu (2/5).',NULL,'2026-11-27 18:32:53',NULL),(10,'SEC-2026-2903',1,'admin.soc@carif.vn','AUTH_SUCCESS','T1078.003',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"SUPER_ADMIN\", \"authType\": \"PASSWORD_BCRYPT\"}','Đăng nhập thành công.',NULL,'2026-11-27 18:45:10','2026-11-27 18:45:10'),(11,'SEC-2026-5625',5,'truongthienloc610@gmail.com','GOOGLE_OAUTH_REGISTER','T1078.004',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/google','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"CUSTOMER\", \"newUser\": true, \"authType\": \"GOOGLE_OAUTH2\"}','Tự động đăng ký tài khoản CUSTOMER và đăng nhập qua Google OAuth.',NULL,'2026-11-28 03:09:33','2026-11-28 03:09:33'),(12,'SEC-2026-9350',1,'admin.soc@carif.vn','AUTH_SUCCESS','T1078.003',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"SUPER_ADMIN\", \"authType\": \"PASSWORD_BCRYPT\"}','Đăng nhập thành công.',NULL,'2026-11-28 03:10:06','2026-11-28 03:10:06'),(13,'SEC-2026-1851',6,'loctttd001471@gmail.com','GOOGLE_OAUTH_REGISTER','T1078.004',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/google','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"CUSTOMER\", \"newUser\": true, \"authType\": \"GOOGLE_OAUTH2\"}','Tự động đăng ký tài khoản CUSTOMER và đăng nhập qua Google OAuth.',NULL,'2026-11-28 03:25:01','2026-11-28 03:25:01'),(14,'SEC-2026-6662',1,'admin.soc@carif.vn','AUTH_SUCCESS','T1078.003',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"SUPER_ADMIN\", \"authType\": \"PASSWORD_BCRYPT\"}','Đăng nhập thành công.',NULL,'2026-11-28 12:33:08','2026-11-28 12:33:08'),(15,'SEC-2026-7060',5,'truongthienloc610@gmail.com','AUTH_SUCCESS','T1078.004',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/google','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"CUSTOMER\", \"newUser\": false, \"authType\": \"GOOGLE_OAUTH2\"}','Đăng nhập thành công qua Google OAuth.',NULL,'2026-11-28 12:34:46','2026-11-28 12:34:46'),(16,'SEC-2026-4727',3,'sales@carif.vn','AUTH_SUCCESS','T1078.003',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"SALES_CONSULTANT\", \"authType\": \"PASSWORD_BCRYPT\"}','Đăng nhập thành công.',NULL,'2026-11-28 12:35:00','2026-11-28 12:35:00'),(17,'SEC-2026-9253',NULL,'\'','BRUTE_FORCE','T1110.001',55,'MEDIUM','DETECTED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"email\": \"\'\", \"reason\": \"ACCOUNT_NOT_FOUND\"}','Thử đăng nhập với tài khoản không tồn tại.',NULL,'2026-12-02 13:00:56',NULL),(18,'SEC-2026-2385',NULL,'\'','BRUTE_FORCE','T1110.001',55,'MEDIUM','FALSE_POSITIVE','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"email\": \"\'\", \"reason\": \"ACCOUNT_NOT_FOUND\"}','Thử đăng nhập với tài khoản không tồn tại.',1,'2026-12-02 13:01:01','2026-12-02 13:15:23'),(19,'SEC-2026-7271',NULL,'\' or \'\'=\'','BRUTE_FORCE','T1110.001',55,'MEDIUM','DETECTED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"email\": \"\' or \'\'=\'\", \"reason\": \"ACCOUNT_NOT_FOUND\"}','Thử đăng nhập với tài khoản không tồn tại.',NULL,'2026-12-02 13:01:37',NULL),(20,'SEC-2026-2469',NULL,'admin@gmail.com\'--','BRUTE_FORCE','T1110.001',55,'MEDIUM','DETECTED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"email\": \"admin@gmail.com\'--\", \"reason\": \"ACCOUNT_NOT_FOUND\"}','Thử đăng nhập với tài khoản không tồn tại.',NULL,'2026-12-02 13:02:48',NULL),(21,'SEC-2026-7369',1,'admin.soc@carif.vn','AUTH_SUCCESS','T1078.003',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"SUPER_ADMIN\", \"authType\": \"PASSWORD_BCRYPT\"}','Đăng nhập thành công.',NULL,'2026-12-02 13:02:59','2026-12-02 13:02:59'),(22,'SEC-2026-4866',1,'admin.soc@carif.vn','AUTH_SUCCESS','T1078.003',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"SUPER_ADMIN\", \"authType\": \"PASSWORD_BCRYPT\"}','Đăng nhập thành công.',NULL,'2026-12-02 13:11:26','2026-12-02 13:11:26'),(23,'SEC-2026-3148',NULL,'anonymous','FORBIDDEN_403','T1078',78,'HIGH','DETECTED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/admin.html','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"ANONYMOUS\", \"httpStatus\": 403, \"clientGuard\": true, \"requiredRole\": \"SUPER_ADMIN,SALES_CONSULTANT,INVENTORY_MANAGER\"}','Tài khoản quyền ANONYMOUS cố tình truy cập trái phép phân hệ yêu cầu quyền SUPER_ADMIN,SALES_CONSULTANT,INVENTORY_MANAGER.',NULL,'2026-12-02 13:11:50',NULL),(24,'SEC-2026-3639',1,'admin.soc@carif.vn','AUTH_SUCCESS','T1078.003',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"SUPER_ADMIN\", \"authType\": \"PASSWORD_BCRYPT\"}','Đăng nhập thành công.',NULL,'2026-12-02 13:14:37','2026-12-02 13:14:37'),(25,'SEC-2026-1602',4,'warehouse@carif.vn','AUTH_SUCCESS','T1078.003',5,'INFO','RESOLVED','127.0.0.1','Localhost / Mạng Nội Bộ CAR:IF','Loopback Interface','/api/auth/login','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36','{\"role\": \"INVENTORY_MANAGER\", \"authType\": \"PASSWORD_BCRYPT\"}','Đăng nhập thành công.',NULL,'2026-12-02 13:17:59','2026-12-02 13:17:59');
/*!40000 ALTER TABLE `security_events` ENABLE KEYS */;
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
-- Table structure for table `test_drives`
--

DROP TABLE IF EXISTS `test_drives`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `test_drives` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `booking_code` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `user_id` bigint DEFAULT NULL,
  `car_model_id` bigint NOT NULL,
  `vehicle_inventory_id` bigint DEFAULT NULL,
  `handled_by` bigint DEFAULT NULL,
  `customer_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_phone` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `customer_email` varchar(150) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `driver_license_no` varchar(50) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `preferred_date` date NOT NULL,
  `preferred_time` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '09:30',
  `drive_location` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'AT_SHOWROOM',
  `status` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'PENDING',
  `notes` text COLLATE utf8mb4_unicode_ci,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_test_drives_code` (`booking_code`),
  KEY `idx_td_user` (`user_id`),
  KEY `idx_td_model` (`car_model_id`),
  KEY `idx_td_inv` (`vehicle_inventory_id`),
  KEY `idx_td_handler` (`handled_by`),
  KEY `idx_td_status` (`status`),
  CONSTRAINT `fk_td_handler` FOREIGN KEY (`handled_by`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_td_inventory` FOREIGN KEY (`vehicle_inventory_id`) REFERENCES `vehicle_inventory` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_td_model` FOREIGN KEY (`car_model_id`) REFERENCES `car_models` (`id`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_td_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `test_drives`
--

LOCK TABLES `test_drives` WRITE;
/*!40000 ALTER TABLE `test_drives` DISABLE KEYS */;
INSERT INTO `test_drives` VALUES (1,'TD-20261127-01',2,8,6,1,'Nguyễn Thành Đạt','0988776655','customer@carif.vn','B2-7911928392','2026-11-28','09:30','AT_SHOWROOM','CONFIRMED','Trải nghiệm M xDrive và chế độ 2WD tại Showroom Phú Mỹ Hưng.','2026-11-27 11:03:34'),(2,'TD-20261127-02',NULL,1,1,1,'Vũ Đình Trọng','0909112233','trong.vd@racing.vn','B2-7900182746','2026-11-29','14:00','PRIVATE_TRACK','PENDING','Yêu cầu lái thử 911 GT3 RS trên đường chạy khép kín.','2026-11-27 11:03:34'),(3,'TD-20261127-03',NULL,4,4,1,'Ông Đỗ Minh Quân','0988112233','quan.do@capital.vn','B2-7988371902','2026-11-25','15:30','HOME_DELIVERY','COMPLETED','Khách rất hài lòng với gia tốc 2.8s của Taycan Turbo S.','2026-11-27 11:03:34');
/*!40000 ALTER TABLE `test_drives` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `role_id` bigint NOT NULL,
  `full_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone` varchar(20) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `password_hash` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `tier` varchar(80) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'Standard Member',
  `failed_login_attempts` int NOT NULL DEFAULT '0',
  `is_locked` tinyint(1) NOT NULL DEFAULT '0',
  `locked_until` datetime DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL DEFAULT '1',
  `last_login_at` datetime DEFAULT NULL,
  `last_login_ip` varchar(45) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_users_email` (`email`),
  KEY `idx_users_role_id` (`role_id`),
  CONSTRAINT `fk_users_role` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,2,'Super Admin','admin.soc@carif.vn','0901234567','$2a$10$wG3yrpBhO9MQxHqpkrrfgOlR3l64uFd.bOwGtVAOsKVwrQqIFw/TK','Super Admin & SOC Root',0,0,NULL,1,'2026-12-02 13:14:37','127.0.0.1','2026-11-27 11:03:34','2026-12-02 06:14:37'),(2,1,'Nguyễn Thành Đạt','customer@carif.vn','0988776655','$2a$10$DcB1SWZ.XKQYDDn.DLm9wOGjxFGbKEk50gWxcRZ2Cbh9cckT6/QH2','VIP Platinum Member',0,0,NULL,1,NULL,'118.69.182.10','2026-11-27 11:03:34','2026-11-27 11:44:29'),(3,3,'Chuyên Viên Sales VIP','sales@carif.vn','0902345678','$2a$10$iP8AMEqlWoVYEU9Lea2IRu.FlimDVG5pRd/8EdPqlD1ygcS3Ox2tO','Sales Consultant VIP',0,0,NULL,1,'2026-11-28 12:35:00','127.0.0.1','2026-11-27 11:44:29','2026-11-28 05:34:59'),(4,4,'Quản Lý Kho VIN','warehouse@carif.vn','0903456789','$2a$10$o.gOxzFpoWpcMpqch8EjjurUPQ5aMnszCh1JbZXHjmY4b8W/.3NIG','Inventory & VIN Manager',0,0,NULL,1,'2026-12-02 13:17:59','127.0.0.1','2026-11-27 11:44:29','2026-12-02 06:17:58'),(5,1,'thiên lộc trương','truongthienloc610@gmail.com','0000000000','GOOGLE_OAUTH2','Standard Member',0,0,NULL,1,'2026-11-28 12:34:46','127.0.0.1','2026-11-27 20:09:33','2026-11-28 05:34:45'),(6,1,'Thiên Lộc Trương','loctttd001471@gmail.com',NULL,'GOOGLE_OAUTH2','Standard Member',0,0,NULL,1,'2026-11-28 03:25:01','127.0.0.1','2026-11-27 20:25:00','2026-11-27 20:25:00');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `vehicle_inventory`
--

DROP TABLE IF EXISTS `vehicle_inventory`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `vehicle_inventory` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `car_variant_id` bigint NOT NULL,
  `car_3d_config_id` bigint DEFAULT NULL,
  `vin_number` varchar(32) COLLATE utf8mb4_unicode_ci NOT NULL,
  `branch_code` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `branch_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `warehouse_zone` varchar(80) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `exterior_color` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `interior_color` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `mileage_km` int NOT NULL DEFAULT '0',
  `status` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'AVAILABLE',
  `hold_until` datetime DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_inventory_vin` (`vin_number`),
  KEY `idx_inv_variant` (`car_variant_id`),
  KEY `idx_inv_config` (`car_3d_config_id`),
  KEY `idx_inv_status_branch` (`status`,`branch_code`),
  CONSTRAINT `fk_inventory_3d_config` FOREIGN KEY (`car_3d_config_id`) REFERENCES `car_3d_configs` (`id`) ON DELETE SET NULL ON UPDATE CASCADE,
  CONSTRAINT `fk_inventory_variant` FOREIGN KEY (`car_variant_id`) REFERENCES `car_variants` (`id`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `vehicle_inventory`
--

LOCK TABLES `vehicle_inventory` WRITE;
/*!40000 ALTER TABLE `vehicle_inventory` DISABLE KEYS */;
INSERT INTO `vehicle_inventory` VALUES (1,1,1,'WP0AB2A97RS187002','TPHCM','Showroom TP.HCM (Phú Mỹ Hưng)','Khu A - Ô 01','Guards Red','Race-Tex Đen Chỉ Đỏ',0,'AVAILABLE',NULL,'2026-11-27 11:03:34'),(2,1,2,'WP0AB2A97RS187001','HANOI','Showroom Hà Nội (Long Biên)','Khu A - Ô 02','Shark Blue','Race-Tex Đen Chỉ Xanh',0,'DELIVERED',NULL,'2026-11-27 11:03:34'),(3,2,3,'WP0AA2A94RS190401','TPHCM','Showroom TP.HCM (Phú Mỹ Hưng)','Khu A - Ô 04','Roughroads Rallye 1984','Shadegreen Race-Tex',18,'AVAILABLE',NULL,'2026-11-27 11:03:34'),(4,4,5,'WP0AA2Y14PSA77011','DANANG','Showroom Đà Nẵng (Hải Châu)','Khu C - Ô 01','Carmine Red','Club Leather Truffle Brown',0,'AVAILABLE',NULL,'2026-11-27 11:03:34'),(5,7,8,'WP0AF2A78RSA99105','TPHCM','Showroom TP.HCM (Phú Mỹ Hưng)','Khu B - Ô 02','Arctic Grey','Alcantara GT Neodyme',0,'DELIVERED',NULL,'2026-11-27 11:03:34'),(6,8,9,'WBA43AZ08SFP88901','TPHCM','Showroom TP.HCM (Phú Mỹ Hưng)','Khu A - Ô 03','Isle of Man Green Metallic','Merino Kyalami Orange',15,'AVAILABLE',NULL,'2026-11-27 11:03:34'),(7,9,10,'WBA23EM09REP99001','HANOI','Showroom Hà Nội (Long Biên)','Khu B - Ô 01','Frozen Black / NightGold','Vintage Coffee Merino',50,'LOCKED',NULL,'2026-11-27 11:03:34'),(8,10,11,'WBA53FF01PFP33001','HANOI','Showroom Hà Nội (Long Biên)','Khu D - Ô 01','Portimao Blue Metallic','Sensatec Black Đục Lỗ',12,'AVAILABLE',NULL,'2026-11-27 11:03:34'),(9,11,12,'WBA73CX04TFP77001','TPHCM','Showroom TP.HCM (Phú Mỹ Hưng)','Khu B - Ô 05','Carbon Black Metallic','Merino Tartufo',20,'AVAILABLE',NULL,'2026-11-27 11:03:34'),(10,12,13,'WBSJF0103REP55001','HANOI','Showroom Hà Nội (Long Biên)','Khu D - Ô 02','Marina Bay Blue Metallic','Full Merino Silverstone',0,'DELIVERED',NULL,'2026-11-27 11:03:34');
/*!40000 ALTER TABLE `vehicle_inventory` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping routines for database 'car_showroom'
--
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-04  4:14:50
