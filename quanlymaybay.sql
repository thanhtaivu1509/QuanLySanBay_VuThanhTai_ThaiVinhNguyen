CREATE DATABASE  IF NOT EXISTS `quanlymaybay` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `quanlymaybay`;
-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: quanlymaybay
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `chitiethangve`
--

DROP TABLE IF EXISTS `chitiethangve`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `chitiethangve` (
  `chuyenBay_id` int NOT NULL,
  `hangVe_id` int NOT NULL,
  `tongGhe` int NOT NULL,
  `gheTrong` int NOT NULL,
  PRIMARY KEY (`chuyenBay_id`,`hangVe_id`),
  KEY `hangVe_id` (`hangVe_id`),
  CONSTRAINT `chitiethangve_ibfk_1` FOREIGN KEY (`chuyenBay_id`) REFERENCES `chuyenbay` (`id`),
  CONSTRAINT `chitiethangve_ibfk_2` FOREIGN KEY (`hangVe_id`) REFERENCES `hangve` (`id`),
  CONSTRAINT `chk_chitiethangve_ghe` CHECK (((`tongGhe` >= 0) and (`gheTrong` >= 0) and (`gheTrong` <= `tongGhe`)))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `chitiethangve`
--

LOCK TABLES `chitiethangve` WRITE;
/*!40000 ALTER TABLE `chitiethangve` DISABLE KEYS */;
INSERT INTO `chitiethangve` VALUES (1,1,30,30),(1,2,60,60),(2,1,30,30),(2,2,60,60),(3,1,50,49),(3,2,50,50),(4,1,30,30),(4,2,70,70),(5,1,40,40),(5,2,50,50),(6,1,40,40),(6,2,50,50),(7,1,30,30),(7,2,50,50),(8,1,30,30),(8,2,50,50),(9,1,30,30),(9,2,40,40),(10,1,30,30),(10,2,40,40);
/*!40000 ALTER TABLE `chitiethangve` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `chuyenbay`
--

DROP TABLE IF EXISTS `chuyenbay`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `chuyenbay` (
  `khoiHanh` datetime NOT NULL,
  `thoiGianBay` int DEFAULT NULL,
  `tuyenBay_id` int NOT NULL,
  `nhanVien_id` int DEFAULT NULL,
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`),
  KEY `tuyenBay_id` (`tuyenBay_id`),
  KEY `nhanVien_id` (`nhanVien_id`),
  CONSTRAINT `chuyenbay_ibfk_1` FOREIGN KEY (`tuyenBay_id`) REFERENCES `tuyenbay` (`id`),
  CONSTRAINT `chuyenbay_ibfk_2` FOREIGN KEY (`nhanVien_id`) REFERENCES `nhanvien` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `chuyenbay`
--

LOCK TABLES `chuyenbay` WRITE;
/*!40000 ALTER TABLE `chuyenbay` DISABLE KEYS */;
INSERT INTO `chuyenbay` VALUES ('2026-12-03 08:24:00',100,11,3,1),('2026-12-04 12:28:00',110,12,3,2),('2026-12-05 09:28:00',90,13,3,3),('2026-12-06 22:31:00',150,1,3,4),('2026-12-07 16:32:00',140,8,3,5),('2026-12-08 11:35:00',130,7,3,6),('2026-12-09 22:34:00',100,10,3,7),('2026-12-10 21:35:00',130,10,3,8),('2026-12-11 10:35:00',120,10,3,9),('2026-12-12 07:33:00',90,5,3,10);
/*!40000 ALTER TABLE `chuyenbay` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `daumuctuyen`
--

DROP TABLE IF EXISTS `daumuctuyen`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `daumuctuyen` (
  `tuyenBay_id` int NOT NULL,
  `sanBay_id` int NOT NULL,
  `diemDen` tinyint(1) NOT NULL,
  PRIMARY KEY (`tuyenBay_id`,`sanBay_id`),
  KEY `sanBay_id` (`sanBay_id`),
  CONSTRAINT `daumuctuyen_ibfk_1` FOREIGN KEY (`tuyenBay_id`) REFERENCES `tuyenbay` (`id`),
  CONSTRAINT `daumuctuyen_ibfk_2` FOREIGN KEY (`sanBay_id`) REFERENCES `sanbay` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `daumuctuyen`
--

LOCK TABLES `daumuctuyen` WRITE;
/*!40000 ALTER TABLE `daumuctuyen` DISABLE KEYS */;
INSERT INTO `daumuctuyen` VALUES (1,2,0),(1,7,1),(2,1,0),(2,8,1),(3,3,1),(3,6,0),(4,1,1),(4,9,0),(5,4,0),(5,5,1),(6,5,1),(6,7,0),(7,3,0),(7,9,1),(8,4,1),(8,8,0),(9,2,1),(9,5,0),(10,1,0),(10,6,1),(11,1,0),(11,3,1),(12,4,1),(12,6,0),(13,1,1),(13,5,0);
/*!40000 ALTER TABLE `daumuctuyen` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `hangve`
--

DROP TABLE IF EXISTS `hangve`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `hangve` (
  `tenHangVe` varchar(100) NOT NULL,
  `heSo` double NOT NULL,
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `hangve`
--

LOCK TABLES `hangve` WRITE;
/*!40000 ALTER TABLE `hangve` DISABLE KEYS */;
INSERT INTO `hangve` VALUES ('Cao Cấp',3,1),('Phổ Thông',1.5,2);
/*!40000 ALTER TABLE `hangve` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `khachhang`
--

DROP TABLE IF EXISTS `khachhang`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `khachhang` (
  `hoTen` varchar(150) NOT NULL,
  `soDienThoai` varchar(20) DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `cccd` varchar(20) DEFAULT NULL,
  `ngaySinh` date DEFAULT NULL,
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `khachhang`
--

LOCK TABLES `khachhang` WRITE;
/*!40000 ALTER TABLE `khachhang` DISABLE KEYS */;
INSERT INTO `khachhang` VALUES ('Thái Vĩnh Nguyên','0839808027','thaivinhnguyensgp@gmail.com','045206001272','2006-12-23',1),('Nguyễn Văn C','0839808026','nguyenvanc@gmail.com','045206001271','2006-01-01',2),('Nguyễn Văn D','0839808025','nguyenvand@gmail.com','045206001270','2006-05-05',3);
/*!40000 ALTER TABLE `khachhang` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `nhanvien`
--

DROP TABLE IF EXISTS `nhanvien`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `nhanvien` (
  `hoTen` varchar(150) NOT NULL,
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `nhanvien`
--

LOCK TABLES `nhanvien` WRITE;
/*!40000 ALTER TABLE `nhanvien` DISABLE KEYS */;
INSERT INTO `nhanvien` VALUES ('Dương Hữu Thành',1),('Võ Chí Công',2),('Phan An Phú',3),('Phạm Thành Đạt',4),('Nguyễn Văn A',5),('Nguyễn Văn B',6);
/*!40000 ALTER TABLE `nhanvien` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `quydinh`
--

DROP TABLE IF EXISTS `quydinh`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `quydinh` (
  `id` tinyint NOT NULL,
  `sanBayTrungGianToiDa` int DEFAULT NULL,
  `soLuongSanBay` int DEFAULT NULL,
  `thoiGianBayToiThieu` int DEFAULT NULL,
  `thoiGianDungToiThieu` int DEFAULT NULL,
  `thoiGianDungToiDa` int DEFAULT NULL,
  `soLuongHangVe` int DEFAULT NULL,
  `bangDonGiaVe` double DEFAULT NULL,
  `soGioDatTruoc` int DEFAULT NULL,
  `soGioBanTruoc` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  CONSTRAINT `chk_quydinh_singleton` CHECK ((`id` = 1))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `quydinh`
--

LOCK TABLES `quydinh` WRITE;
/*!40000 ALTER TABLE `quydinh` DISABLE KEYS */;
INSERT INTO `quydinh` VALUES (1,10,10,50,10,30,100,1000000,3,3);
/*!40000 ALTER TABLE `quydinh` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sanbay`
--

DROP TABLE IF EXISTS `sanbay`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sanbay` (
  `thanhPho` varchar(100) DEFAULT NULL,
  `quocGia` varchar(100) DEFAULT NULL,
  `tenSanBay` varchar(150) NOT NULL,
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sanbay`
--

LOCK TABLES `sanbay` WRITE;
/*!40000 ALTER TABLE `sanbay` DISABLE KEYS */;
INSERT INTO `sanbay` VALUES ('Hồ Chí Minh','Việt Nam','Tân Sơn Nhất',1),('Hà Nội','Việt Nam','Nội Bài',2),('Huế','Việt Nam','Phú Bài',3),('Hải Phòng','Việt Nam','Cát Bi',4),('Đà Nẵng','Việt Nam','Đà Nẵng',5),('Quảng Ninh','Việt Nam','Vân Đồn',6),('Singapore','Singapore','Changi',7),('Tokyo','Nhật Bản','Haneda',8),('Thượng Hải','Trung Quốc','Phố Đông Thượng Hải',9);
/*!40000 ALTER TABLE `sanbay` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sanbaytrunggian`
--

DROP TABLE IF EXISTS `sanbaytrunggian`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sanbaytrunggian` (
  `chuyenBay_id` int NOT NULL,
  `sanBay_id` int NOT NULL,
  `thoiGianDung` int NOT NULL,
  PRIMARY KEY (`chuyenBay_id`,`sanBay_id`),
  KEY `sanBay_id` (`sanBay_id`),
  CONSTRAINT `sanbaytrunggian_ibfk_1` FOREIGN KEY (`chuyenBay_id`) REFERENCES `chuyenbay` (`id`),
  CONSTRAINT `sanbaytrunggian_ibfk_2` FOREIGN KEY (`sanBay_id`) REFERENCES `sanbay` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sanbaytrunggian`
--

LOCK TABLES `sanbaytrunggian` WRITE;
/*!40000 ALTER TABLE `sanbaytrunggian` DISABLE KEYS */;
/*!40000 ALTER TABLE `sanbaytrunggian` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `taikhoan`
--

DROP TABLE IF EXISTS `taikhoan`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `taikhoan` (
  `soDT` varchar(20) NOT NULL,
  `vaiTro` varchar(50) NOT NULL,
  `khachHang_id` int DEFAULT NULL,
  `nhanVien_id` int DEFAULT NULL,
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`),
  UNIQUE KEY `soDT` (`soDT`),
  UNIQUE KEY `khachHang_id` (`khachHang_id`),
  UNIQUE KEY `nhanVien_id` (`nhanVien_id`),
  CONSTRAINT `taikhoan_ibfk_1` FOREIGN KEY (`khachHang_id`) REFERENCES `khachhang` (`id`),
  CONSTRAINT `taikhoan_ibfk_2` FOREIGN KEY (`nhanVien_id`) REFERENCES `nhanvien` (`id`),
  CONSTRAINT `chk_taikhoan_doi_tuong` CHECK (((`khachHang_id` is null) or (`nhanVien_id` is null)))
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `taikhoan`
--

LOCK TABLES `taikhoan` WRITE;
/*!40000 ALTER TABLE `taikhoan` DISABLE KEYS */;
INSERT INTO `taikhoan` VALUES ('0839808027','Khách hàng',1,NULL,1),('0839808026','Khách hàng',2,NULL,2),('0839808025','Khách hàng',3,NULL,3),('0111111111','Người quản trị',NULL,1,7),('0222222222','Nhân viên bán vé',NULL,2,8),('0333333333','Nhân viên lập lịch',NULL,3,9),('0444444444','Người quản trị',NULL,4,10),('0555555555','Nhân viên bán vé',NULL,5,11),('0666666666','Nhân viên lập lịch',NULL,6,12);
/*!40000 ALTER TABLE `taikhoan` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `thanhtoan`
--

DROP TABLE IF EXISTS `thanhtoan`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `thanhtoan` (
  `maGiaoDich` varchar(100) DEFAULT NULL,
  `soTien` decimal(12,2) NOT NULL,
  `thoiGian` datetime DEFAULT NULL,
  `trangThai` varchar(50) DEFAULT NULL,
  `ve_id` int NOT NULL,
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`),
  UNIQUE KEY `ve_id` (`ve_id`),
  CONSTRAINT `thanhtoan_ibfk_1` FOREIGN KEY (`ve_id`) REFERENCES `ve` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `thanhtoan`
--

LOCK TABLES `thanhtoan` WRITE;
/*!40000 ALTER TABLE `thanhtoan` DISABLE KEYS */;
/*!40000 ALTER TABLE `thanhtoan` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tuyenbay`
--

DROP TABLE IF EXISTS `tuyenbay`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tuyenbay` (
  `donGia` double NOT NULL,
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tuyenbay`
--

LOCK TABLES `tuyenbay` WRITE;
/*!40000 ALTER TABLE `tuyenbay` DISABLE KEYS */;
INSERT INTO `tuyenbay` VALUES (1000000,1),(1200000,2),(1500000,3),(1100000,4),(1000000,5),(1300000,6),(1400000,7),(1600000,8),(1800000,9),(2000000,10),(1000000,11),(1000000,12),(1000000,13);
/*!40000 ALTER TABLE `tuyenbay` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `ve`
--

DROP TABLE IF EXISTS `ve`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `ve` (
  `giaVe` decimal(12,2) NOT NULL,
  `ngayMua` datetime NOT NULL,
  `trangThaiVe` varchar(50) NOT NULL,
  `khachHang_id` int NOT NULL,
  `hangVe_id` int NOT NULL,
  `chuyenBay_id` int NOT NULL,
  `nhanVien_id` int DEFAULT NULL,
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`),
  KEY `khachHang_id` (`khachHang_id`),
  KEY `hangVe_id` (`hangVe_id`),
  KEY `chuyenBay_id` (`chuyenBay_id`),
  KEY `nhanVien_id` (`nhanVien_id`),
  CONSTRAINT `ve_ibfk_1` FOREIGN KEY (`khachHang_id`) REFERENCES `khachhang` (`id`),
  CONSTRAINT `ve_ibfk_2` FOREIGN KEY (`hangVe_id`) REFERENCES `hangve` (`id`),
  CONSTRAINT `ve_ibfk_3` FOREIGN KEY (`chuyenBay_id`) REFERENCES `chuyenbay` (`id`),
  CONSTRAINT `ve_ibfk_4` FOREIGN KEY (`nhanVien_id`) REFERENCES `nhanvien` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `ve`
--

LOCK TABLES `ve` WRITE;
/*!40000 ALTER TABLE `ve` DISABLE KEYS */;
INSERT INTO `ve` VALUES (3000000.00,'2026-12-03 22:33:19','Đã thanh toán',1,1,3,2,1);
/*!40000 ALTER TABLE `ve` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-03 23:14:12
