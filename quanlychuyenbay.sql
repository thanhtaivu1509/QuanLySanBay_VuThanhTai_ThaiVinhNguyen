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
INSERT INTO `chitiethangve` VALUES (1,1,50,49),(1,2,100,80);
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
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `chuyenbay`
--

LOCK TABLES `chuyenbay` WRITE;
/*!40000 ALTER TABLE `chuyenbay` DISABLE KEYS */;
INSERT INTO `chuyenbay` VALUES ('2026-12-05 08:30:00',120,1,1,1),('2026-12-06 14:15:00',100,1,1,2);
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
INSERT INTO `daumuctuyen` VALUES (1,1,0),(1,2,1),(2,1,1),(2,2,0);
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
INSERT INTO `hangve` VALUES ('Cao cấp',3,1),('Phổ thông',1.5,2);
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
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `khachhang`
--

LOCK TABLES `khachhang` WRITE;
/*!40000 ALTER TABLE `khachhang` DISABLE KEYS */;
INSERT INTO `khachhang` VALUES ('Thái Vĩnh Nguyên','0839808027','thaivinhnguyen2006@gmail.com','045206001272','2006-12-23',1);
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
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `nhanvien`
--

LOCK TABLES `nhanvien` WRITE;
/*!40000 ALTER TABLE `nhanvien` DISABLE KEYS */;
INSERT INTO `nhanvien` VALUES ('Dương Hữu Thành',1),('Võ Chí Công',2),('Vũ Thành Tài',3),('Phan An Phú',4);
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
INSERT INTO `quydinh` VALUES (1,5,10,300,30,40,50,1000000,3,3);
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
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sanbay`
--

LOCK TABLES `sanbay` WRITE;
/*!40000 ALTER TABLE `sanbay` DISABLE KEYS */;
INSERT INTO `sanbay` VALUES ('Hồ Chí Minh','Việt Nam','Tân Sơn Nhất',1),('Hà Nội','Việt Nam','Nội Bài',2),('Huế','Việt Nam','Phú Bài',3);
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
INSERT INTO `sanbaytrunggian` VALUES (1,3,30);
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
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `taikhoan`
--

LOCK TABLES `taikhoan` WRITE;
/*!40000 ALTER TABLE `taikhoan` DISABLE KEYS */;
INSERT INTO `taikhoan` VALUES ('0839808027','Khách Hàng',1,NULL,1),('0123456789','Nhân viên bán vé',NULL,1,2),('0111111111','Nhân viên lập lịch',NULL,2,3),('0999999999','Người quản trị',NULL,3,4);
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
  `id` int NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tuyenbay`
--

LOCK TABLES `tuyenbay` WRITE;
/*!40000 ALTER TABLE `tuyenbay` DISABLE KEYS */;
INSERT INTO `tuyenbay` VALUES (1),(2),(3);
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
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `ve`
--

LOCK TABLES `ve` WRITE;
/*!40000 ALTER TABLE `ve` DISABLE KEYS */;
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

-- Dump completed on 2026-11-30 22:13:01
