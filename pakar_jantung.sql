-- Backup database Sistem Pakar Diagnosis Penyakit Jantung
-- Impor lewat phpMyAdmin: tab Impor di halaman utama, pilih berkas ini, lalu klik Impor/Kirim.
-- MySQL 8.0.16+ atau MariaDB 10.4+. Tidak menghapus tabel yang sudah ada.

CREATE DATABASE IF NOT EXISTS `pakar_jantung` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE `pakar_jantung`;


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
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `akun_masukan` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `pesan` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `dibuat` datetime(6) NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `akun_masukan_user_id_748176cc_fk_auth_user_id` (`user_id`),
  CONSTRAINT `akun_masukan_user_id_748176cc_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `akun_masukan` DISABLE KEYS */;
/*!40000 ALTER TABLE `akun_masukan` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `akun_profil` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `peran` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL,
  `kontak` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `kota` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `tanggal_lahir` date DEFAULT NULL,
  `spesialisasi` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `disetujui` tinyint(1) NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`),
  CONSTRAINT `akun_profil_user_id_248de0ac_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `akun_profil` DISABLE KEYS */;
INSERT INTO `akun_profil` (`id`, `peran`, `kontak`, `kota`, `tanggal_lahir`, `spesialisasi`, `disetujui`, `user_id`) VALUES (1,'dokter','0800000000','Madiun',NULL,'Jantung dan pembuluh darah',1,2),(2,'pasien','0800000000','Madiun','1980-01-01','',0,3);
/*!40000 ALTER TABLE `akun_profil` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `auth_group` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_group` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `auth_group_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_group_permissions` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=49 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `auth_permission` DISABLE KEYS */;
INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES (1,'Can add log entry',1,'add_logentry'),(2,'Can change log entry',1,'change_logentry'),(3,'Can delete log entry',1,'delete_logentry'),(4,'Can view log entry',1,'view_logentry'),(5,'Can add permission',2,'add_permission'),(6,'Can change permission',2,'change_permission'),(7,'Can delete permission',2,'delete_permission'),(8,'Can view permission',2,'view_permission'),(9,'Can add group',3,'add_group'),(10,'Can change group',3,'change_group'),(11,'Can delete group',3,'delete_group'),(12,'Can view group',3,'view_group'),(13,'Can add user',4,'add_user'),(14,'Can change user',4,'change_user'),(15,'Can delete user',4,'delete_user'),(16,'Can view user',4,'view_user'),(17,'Can add content type',5,'add_contenttype'),(18,'Can change content type',5,'change_contenttype'),(19,'Can delete content type',5,'delete_contenttype'),(20,'Can view content type',5,'view_contenttype'),(21,'Can add session',6,'add_session'),(22,'Can change session',6,'change_session'),(23,'Can delete session',6,'delete_session'),(24,'Can view session',6,'view_session'),(25,'Can add masukan',7,'add_masukan'),(26,'Can change masukan',7,'change_masukan'),(27,'Can delete masukan',7,'delete_masukan'),(28,'Can view masukan',7,'view_masukan'),(29,'Can add profil',8,'add_profil'),(30,'Can change profil',8,'change_profil'),(31,'Can delete profil',8,'delete_profil'),(32,'Can view profil',8,'view_profil'),(33,'Can add fakta',9,'add_fakta'),(34,'Can change fakta',9,'change_fakta'),(35,'Can delete fakta',9,'delete_fakta'),(36,'Can view fakta',9,'view_fakta'),(37,'Can add penyakit',10,'add_penyakit'),(38,'Can change penyakit',10,'change_penyakit'),(39,'Can delete penyakit',10,'delete_penyakit'),(40,'Can view penyakit',10,'view_penyakit'),(41,'Can add konsultasi',11,'add_konsultasi'),(42,'Can change konsultasi',11,'change_konsultasi'),(43,'Can delete konsultasi',11,'delete_konsultasi'),(44,'Can view konsultasi',11,'view_konsultasi'),(45,'Can add aturan',12,'add_aturan'),(46,'Can change aturan',12,'change_aturan'),(47,'Can delete aturan',12,'delete_aturan'),(48,'Can view aturan',12,'view_aturan');
/*!40000 ALTER TABLE `auth_permission` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `first_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(254) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `auth_user` DISABLE KEYS */;
INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES (1,'pbkdf2_sha256$1000000$8ZLPdItZcVCg6DYgBOxdvO$T27KLcaXAmO92hfQU9l/5vUop7l6b0byvkF9gHGmDbQ=',NULL,1,'admin','Admin','','admin@contoh.test',1,1,'2026-12-26 16:19:19.661848'),(2,'pbkdf2_sha256$1000000$j9fJIT7FhBYMn7VgwTWGUG$hK4ya3x4rfeJs4zhRX5vO/Rqt6XQ7UJZ910K40XLYog=',NULL,0,'dokter','Dokter','Contoh','dokter@contoh.test',0,1,'2026-12-26 16:19:19.798619'),(3,'pbkdf2_sha256$1000000$2Cr2YMCjXXe3VJ0pkIGfC8$naLcCaTYqqrAZJ16mwKB0H7YsPMQfev2imq19YvEBL4=',NULL,0,'pasien','Pasien','Contoh','pasien@contoh.test',0,1,'2026-12-26 16:19:19.927180');
/*!40000 ALTER TABLE `auth_user` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `auth_user_groups` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user_groups` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `auth_user_user_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `auth_user_user_permissions` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext COLLATE utf8mb4_unicode_ci,
  `object_repr` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `django_admin_log` DISABLE KEYS */;
/*!40000 ALTER TABLE `django_admin_log` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `model` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `django_content_type` DISABLE KEYS */;
INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES (1,'admin','logentry'),(7,'akun','masukan'),(8,'akun','profil'),(3,'auth','group'),(2,'auth','permission'),(4,'auth','user'),(5,'contenttypes','contenttype'),(12,'pakar','aturan'),(9,'pakar','fakta'),(11,'pakar','konsultasi'),(10,'pakar','penyakit'),(6,'sessions','session');
/*!40000 ALTER TABLE `django_content_type` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `django_migrations` DISABLE KEYS */;
INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES (1,'contenttypes','0001_initial','2026-12-26 16:19:18.760326'),(2,'auth','0001_initial','2026-12-26 16:19:18.881732'),(3,'admin','0001_initial','2026-12-26 16:19:18.916198'),(4,'admin','0002_logentry_remove_auto_add','2026-12-26 16:19:18.921011'),(5,'admin','0003_logentry_add_action_flag_choices','2026-12-26 16:19:18.924871'),(6,'akun','0001_initial','2026-12-26 16:19:18.963373'),(7,'contenttypes','0002_remove_content_type_name','2026-12-26 16:19:18.994594'),(8,'auth','0002_alter_permission_name_max_length','2026-12-26 16:19:19.010375'),(9,'auth','0003_alter_user_email_max_length','2026-12-26 16:19:19.022176'),(10,'auth','0004_alter_user_username_opts','2026-12-26 16:19:19.026234'),(11,'auth','0005_alter_user_last_login_null','2026-12-26 16:19:19.041625'),(12,'auth','0006_require_contenttypes_0002','2026-12-26 16:19:19.042257'),(13,'auth','0007_alter_validators_add_error_messages','2026-12-26 16:19:19.046048'),(14,'auth','0008_alter_user_username_max_length','2026-12-26 16:19:19.063528'),(15,'auth','0009_alter_user_last_name_max_length','2026-12-26 16:19:19.081370'),(16,'auth','0010_alter_group_name_max_length','2026-12-26 16:19:19.089833'),(17,'auth','0011_update_proxy_permissions','2026-12-26 16:19:19.094981'),(18,'auth','0012_alter_user_first_name_max_length','2026-12-26 16:19:19.114073'),(19,'pakar','0001_initial','2026-12-26 16:19:19.225835'),(20,'pakar','0002_basis_pengetahuan','2026-12-26 16:19:19.264006'),(21,'sessions','0001_initial','2026-12-26 16:19:19.274108');
/*!40000 ALTER TABLE `django_migrations` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_session` (
  `session_key` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL,
  `session_data` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `django_session` DISABLE KEYS */;
/*!40000 ALTER TABLE `django_session` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pakar_aturan` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `kode` varchar(5) COLLATE utf8mb4_unicode_ci NOT NULL,
  `sumber` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `divalidasi` tinyint(1) NOT NULL,
  `ke_fakta_id` bigint DEFAULT NULL,
  `ke_penyakit_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `kode` (`kode`),
  KEY `pakar_aturan_ke_fakta_id_13e40b1b_fk_pakar_fakta_id` (`ke_fakta_id`),
  KEY `pakar_aturan_ke_penyakit_id_7eecc899_fk_pakar_penyakit_id` (`ke_penyakit_id`),
  CONSTRAINT `pakar_aturan_ke_fakta_id_13e40b1b_fk_pakar_fakta_id` FOREIGN KEY (`ke_fakta_id`) REFERENCES `pakar_fakta` (`id`),
  CONSTRAINT `pakar_aturan_ke_penyakit_id_7eecc899_fk_pakar_penyakit_id` FOREIGN KEY (`ke_penyakit_id`) REFERENCES `pakar_penyakit` (`id`),
  CONSTRAINT `satu_kesimpulan` CHECK ((((`ke_fakta_id` is not null) and (`ke_penyakit_id` is null)) or ((`ke_fakta_id` is null) and (`ke_penyakit_id` is not null))))
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `pakar_aturan` DISABLE KEYS */;
INSERT INTO `pakar_aturan` (`id`, `kode`, `sumber`, `divalidasi`, `ke_fakta_id`, `ke_penyakit_id`) VALUES (1,'R01','',0,20,NULL),(2,'R02','',0,20,NULL),(3,'R03','',0,21,NULL),(4,'R04','',0,21,NULL),(5,'R05','',0,22,NULL),(6,'R06','',0,22,NULL),(7,'R07','',0,23,NULL),(8,'R08','',0,24,NULL),(9,'R09','',0,25,NULL),(10,'R10','',0,NULL,1),(11,'R11','',0,NULL,2),(12,'R12','',0,NULL,2),(13,'R13','',0,NULL,3),(14,'R14','',0,NULL,3),(15,'R15','',0,NULL,4),(16,'R16','',0,NULL,4),(17,'R17','',0,NULL,5),(18,'R18','',0,NULL,5),(19,'R19','',0,NULL,6);
/*!40000 ALTER TABLE `pakar_aturan` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pakar_aturan_premis` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `aturan_id` bigint NOT NULL,
  `fakta_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `pakar_aturan_premis_aturan_id_fakta_id_6ea76da6_uniq` (`aturan_id`,`fakta_id`),
  KEY `pakar_aturan_premis_fakta_id_d4778ad9_fk_pakar_fakta_id` (`fakta_id`),
  CONSTRAINT `pakar_aturan_premis_aturan_id_c26286d6_fk_pakar_aturan_id` FOREIGN KEY (`aturan_id`) REFERENCES `pakar_aturan` (`id`),
  CONSTRAINT `pakar_aturan_premis_fakta_id_d4778ad9_fk_pakar_fakta_id` FOREIGN KEY (`fakta_id`) REFERENCES `pakar_fakta` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=37 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `pakar_aturan_premis` DISABLE KEYS */;
INSERT INTO `pakar_aturan_premis` (`id`, `aturan_id`, `fakta_id`) VALUES (1,1,1),(2,1,2),(3,2,1),(4,2,7),(5,3,8),(6,4,9),(7,5,10),(8,5,11),(9,6,10),(10,6,12),(11,7,14),(12,7,15),(13,8,1),(15,8,17),(14,8,18),(16,9,1),(17,9,21),(18,10,3),(19,10,20),(20,11,1),(21,11,4),(23,12,5),(22,12,20),(25,13,6),(24,13,20),(27,14,6),(26,14,25),(28,15,13),(29,15,22),(30,16,11),(31,16,12),(32,16,22),(33,17,23),(35,18,14),(34,18,16),(36,19,24);
/*!40000 ALTER TABLE `pakar_aturan_premis` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pakar_fakta` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `kode` varchar(5) COLLATE utf8mb4_unicode_ci NOT NULL,
  `nama` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `jenis` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL,
  `tanda_bahaya` tinyint(1) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `kode` (`kode`)
) ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `pakar_fakta` DISABLE KEYS */;
INSERT INTO `pakar_fakta` (`id`, `kode`, `nama`, `jenis`, `tanda_bahaya`) VALUES (1,'G01','Nyeri, rasa tertekan, atau rasa berat di dada','gejala',0),(2,'G02','Nyeri dada muncul saat aktivitas fisik atau emosi','gejala',0),(3,'G03','Nyeri dada mereda dalam beberapa menit setelah istirahat','gejala',0),(4,'G04','Nyeri dada muncul saat sedang istirahat','gejala',1),(5,'G05','Nyeri dada makin sering, makin berat, atau makin lama','gejala',1),(6,'G06','Nyeri dada berlangsung lebih dari 20 menit','gejala',1),(7,'G07','Nyeri menjalar ke lengan, bahu, leher, rahang, atau punggung','gejala',0),(8,'G08','Keringat dingin','gejala',0),(9,'G09','Mual atau muntah','gejala',0),(10,'G10','Sesak napas saat beraktivitas','gejala',0),(11,'G11','Sesak napas saat berbaring atau terbangun malam karena sesak','gejala',0),(12,'G12','Bengkak pada kaki atau pergelangan kaki','gejala',0),(13,'G13','Mudah lelah atau lemas','gejala',0),(14,'G14','Jantung berdebar','gejala',0),(15,'G15','Denyut terasa tidak teratur, terlalu cepat, atau terlalu lambat','gejala',0),(16,'G16','Pingsan atau hampir pingsan','gejala',1),(17,'G17','Nyeri dada tajam yang memberat saat menarik napas atau berbaring','gejala',0),(18,'G18','Nyeri dada berkurang saat duduk condong ke depan','gejala',0),(19,'G19','Sesak napas berat yang muncul tiba-tiba atau saat istirahat','gejala',1),(20,'F01','Nyeri dada khas iskemia','antara',0),(21,'F02','Gejala penyerta (keringat dingin atau mual)','antara',0),(22,'F03','Tanda penumpukan cairan','antara',0),(23,'F04','Gangguan irama jantung','antara',0),(24,'F05','Nyeri dada khas perikardium','antara',0),(25,'F06','Nyeri dada disertai keringat dingin atau mual','antara',1);
/*!40000 ALTER TABLE `pakar_fakta` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pakar_konsultasi` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `dibuat` datetime(6) NOT NULL,
  `waktu_persetujuan` datetime(6) NOT NULL,
  `versi_persetujuan` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `gejala` json NOT NULL,
  `jejak` json NOT NULL,
  `hasil` json NOT NULL,
  `tanda_bahaya` json NOT NULL,
  `status` varchar(15) COLLATE utf8mb4_unicode_ci NOT NULL,
  `diagnosis_dokter` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `icd10_dokter` varchar(5) COLLATE utf8mb4_unicode_ci NOT NULL,
  `catatan` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `waktu_verifikasi` datetime(6) DEFAULT NULL,
  `pasien_id` bigint NOT NULL,
  `verifikator_id` bigint DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `pakar_konsultasi_pasien_id_c34974d9_fk_akun_profil_id` (`pasien_id`),
  KEY `pakar_konsultasi_verifikator_id_9746e696_fk_akun_profil_id` (`verifikator_id`),
  CONSTRAINT `pakar_konsultasi_pasien_id_c34974d9_fk_akun_profil_id` FOREIGN KEY (`pasien_id`) REFERENCES `akun_profil` (`id`),
  CONSTRAINT `pakar_konsultasi_verifikator_id_9746e696_fk_akun_profil_id` FOREIGN KEY (`verifikator_id`) REFERENCES `akun_profil` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `pakar_konsultasi` DISABLE KEYS */;
/*!40000 ALTER TABLE `pakar_konsultasi` ENABLE KEYS */;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pakar_penyakit` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `kode` varchar(5) COLLATE utf8mb4_unicode_ci NOT NULL,
  `nama` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `icd10` varchar(5) COLLATE utf8mb4_unicode_ci NOT NULL,
  `nama_icd10` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL,
  `keterangan` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `saran` longtext COLLATE utf8mb4_unicode_ci NOT NULL,
  `darurat` tinyint(1) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `kode` (`kode`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

/*!40000 ALTER TABLE `pakar_penyakit` DISABLE KEYS */;
INSERT INTO `pakar_penyakit` (`id`, `kode`, `nama`, `icd10`, `nama_icd10`, `keterangan`, `saran`, `darurat`) VALUES (1,'P01','Angina pektoris stabil','I20.8','Other forms of angina pectoris','Nyeri dada akibat kurangnya aliran darah ke otot jantung, biasanya saat aktivitas dan mereda dengan istirahat.','Periksakan diri ke dokter dalam waktu dekat. Jika nyeri muncul saat istirahat atau tidak mereda, segera ke IGD.',0),(2,'P02','Angina pektoris tidak stabil','I20.0','Unstable angina','Nyeri dada yang muncul saat istirahat atau makin berat, dan dapat mendahului serangan jantung.','Segera ke IGD atau hubungi 119.',1),(3,'P03','Infark miokard akut (serangan jantung)','I21.9','Acute myocardial infarction, unspecified','Kerusakan otot jantung karena aliran darah tersumbat.','Segera hubungi 119 atau ke IGD. Jangan mengemudi sendiri.',1),(4,'P04','Gagal jantung','I50.9','Heart failure, unspecified','Jantung tidak mampu memompa darah sesuai kebutuhan tubuh.','Periksakan diri ke dokter secepatnya. Jika sesak memberat, segera ke IGD.',0),(5,'P05','Aritmia (gangguan irama jantung)','I49.9','Cardiac arrhythmia, unspecified','Irama jantung tidak teratur, terlalu cepat, atau terlalu lambat.','Periksakan diri ke dokter untuk rekam jantung (EKG). Jika disertai pingsan, segera ke IGD.',0),(6,'P06','Perikarditis akut','I30.9','Acute pericarditis, unspecified','Peradangan pada selaput pembungkus jantung.','Periksakan diri ke dokter hari ini, karena nyeri dada perlu dipastikan penyebabnya.',0);
/*!40000 ALTER TABLE `pakar_penyakit` ENABLE KEYS */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

