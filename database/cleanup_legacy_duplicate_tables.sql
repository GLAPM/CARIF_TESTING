-- =====================================================================
-- CAR:IF SHOWROOM — DỌN DẸP 11 BẢNG DƯ THỪA / TRÙNG LẶP TRONG MYSQL 8.0
-- =====================================================================
-- QUAN TRỌNG: Chạy sao lưu trước khi xóa:
--   mysqldump -u root -p --databases car_showroom > database/backup/car_showroom_full_backup.sql
--
-- Hệ thống Spring Boot hiện tại chỉ dùng ĐÚNG 14 bảng @Entity sau:
--   1. roles
--   2. users
--   3. brands
--   4. car_models
--   5. car_variants
--   6. car_3d_configs
--   7. vehicle_inventory
--   8. leads_opportunities
--   9. test_drives
--  10. quotations
--  11. orders
--  12. after_sales_care
--  13. security_events
--  14. ip_blacklist
--
-- Toàn bộ 11 bảng dưới đây là bảng prototype / Node.js cũ không còn tham chiếu trong Java.
-- =====================================================================

USE `car_showroom`;

SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS `orders_deposits`;
DROP TABLE IF EXISTS `test_drive_bookings`;
DROP TABLE IF EXISTS `leads_consultation`;
DROP TABLE IF EXISTS `car_inventory`;
DROP TABLE IF EXISTS `car_colors`;
DROP TABLE IF EXISTS `car_gallery`;
DROP TABLE IF EXISTS `car_hotspots`;
DROP TABLE IF EXISTS `cars`;
DROP TABLE IF EXISTS `sales_reps`;
DROP TABLE IF EXISTS `showroom_branches`;
DROP TABLE IF EXISTS `audit_logs`;

SET FOREIGN_KEY_CHECKS = 1;

-- Kiểm tra lại danh sách bảng còn lại (phải còn đúng 14 bảng):
SHOW TABLES;
