CREATE DATABASE  IF NOT EXISTS `callsur` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `callsur`;
-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: callsur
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
-- Table structure for table `llamados`
--

DROP TABLE IF EXISTS `llamados`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `llamados` (
  `id_llamado` int NOT NULL AUTO_INCREMENT,
  `id_postulacion` int DEFAULT NULL,
  `fecha_hora_intento` datetime DEFAULT NULL,
  `contesto` tinyint(1) DEFAULT NULL,
  PRIMARY KEY (`id_llamado`),
  KEY `id_postulacion` (`id_postulacion`),
  CONSTRAINT `llamados_ibfk_1` FOREIGN KEY (`id_postulacion`) REFERENCES `postulaciones` (`id_postulacion`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `notas_semanales`
--

DROP TABLE IF EXISTS `notas_semanales`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `notas_semanales` (
  `id_nota` int NOT NULL AUTO_INCREMENT,
  `rut` varchar(10) DEFAULT NULL,
  `fecha_evaluacion` date DEFAULT NULL,
  `semana_desde_ingreso` int DEFAULT NULL,
  `campana` varchar(30) DEFAULT NULL,
  `supervisor` varchar(100) DEFAULT NULL,
  `nota_calidad` decimal(5,2) DEFAULT NULL,
  `rut_corregido` varchar(2) DEFAULT NULL,
  `nota_corregida` varchar(2) DEFAULT NULL,
  PRIMARY KEY (`id_nota`)
) ENGINE=InnoDB AUTO_INCREMENT=3644 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `personas`
--

DROP TABLE IF EXISTS `personas`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `personas` (
  `rut` varchar(10) NOT NULL,
  `nombre` varchar(100) DEFAULT NULL,
  `fecha_nacimiento` date DEFAULT NULL,
  PRIMARY KEY (`rut`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `postulaciones`
--

DROP TABLE IF EXISTS `postulaciones`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `postulaciones` (
  `id_postulacion` int NOT NULL AUTO_INCREMENT,
  `rut` varchar(10) NOT NULL,
  `fecha_postulacion` date NOT NULL,
  `telefono` varchar(12) NOT NULL,
  `canal` enum('aviso','referido','reingreso') NOT NULL,
  `rut_referente` varchar(10) DEFAULT NULL,
  `analista_cv` varchar(100) DEFAULT NULL,
  `cuarto_medio` tinyint(1) DEFAULT NULL,
  `constancia` int DEFAULT NULL,
  `adaptacion` int DEFAULT NULL,
  `disponibilidad_turno` tinyint(1) DEFAULT NULL,
  `escucha_comunicacion` int DEFAULT NULL,
  `fecha_entrevista` date DEFAULT NULL,
  `analista_entrevista` varchar(100) DEFAULT NULL,
  `control_emocional` int DEFAULT NULL,
  `apertura_aprendizaje` int DEFAULT NULL,
  `resolucion_problemas` int DEFAULT NULL,
  `recibir_retroalimentacion` int DEFAULT NULL,
  `categoria` enum('apto_telco','apto_banco','apto_ambas','urgencia') DEFAULT NULL,
  `campana_recomendada` enum('banco','telco') DEFAULT NULL,
  `campana_final` enum('banco','telco') DEFAULT NULL,
  `fecha_oferta` date DEFAULT NULL,
  `whatsapp_resumen` tinyint(1) DEFAULT NULL,
  `rechazo_campana` tinyint(1) DEFAULT NULL,
  `motivo_rechazo` enum('miedo_estres','carga_laboral','excesivo_aprendizaje','distinta_preferencia','otro') DEFAULT NULL,
  `ofrecida_otra_campana` tinyint(1) DEFAULT NULL,
  `fecha_inicio_programada` date DEFAULT NULL,
  `contacto_mitad_espera` tinyint(1) DEFAULT NULL,
  `fecha_entrada` date DEFAULT NULL,
  `grupo_capacitacion` varchar(30) DEFAULT NULL,
  `capacitadora` varchar(100) DEFAULT NULL,
  `supervisor` varchar(100) DEFAULT NULL,
  `tutor` varchar(100) DEFAULT NULL,
  `aviso_supervisor` tinyint(1) DEFAULT NULL,
  `etapa_salida_proceso` enum('revision_cv','llamado','entrevista','oferta','espera') DEFAULT NULL,
  `motivo_salida_proceso` enum('sin_cuarto_medio','sin_disponibilidad','puntaje_insuficiente','no_contesta','rechazo_campana','sin_cupo','otro_trabajo','cambio_opinion','otro') DEFAULT NULL,
  `quien_decide` enum('callsur','postulante') DEFAULT NULL,
  PRIMARY KEY (`id_postulacion`),
  KEY `rut` (`rut`),
  CONSTRAINT `postulaciones_ibfk_1` FOREIGN KEY (`rut`) REFERENCES `personas` (`rut`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `remuneraciones`
--

DROP TABLE IF EXISTS `remuneraciones`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `remuneraciones` (
  `id_contrato` int NOT NULL AUTO_INCREMENT,
  `rut` varchar(10) DEFAULT NULL,
  `campana` varchar(30) DEFAULT NULL,
  `fecha_ingreso` date DEFAULT NULL,
  `fecha_salida` date DEFAULT NULL,
  `tipo_salida` varchar(30) DEFAULT NULL,
  `motivo_salida` varchar(255) DEFAULT NULL,
  `rut_corregido` varchar(2) DEFAULT NULL,
  `salida_estimada` varchar(2) DEFAULT NULL,
  PRIMARY KEY (`id_contrato`)
) ENGINE=InnoDB AUTO_INCREMENT=1614 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `reporte_mensual`
--

DROP TABLE IF EXISTS `reporte_mensual`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `reporte_mensual` (
  `id_reporte` int NOT NULL AUTO_INCREMENT,
  `rut` varchar(10) DEFAULT NULL,
  `mes` date DEFAULT NULL,
  `campana` varchar(30) DEFAULT NULL,
  `supervisor` varchar(100) DEFAULT NULL,
  `nota_calidad` decimal(5,2) DEFAULT NULL,
  `llamadas_por_dia` decimal(5,2) DEFAULT NULL,
  `tiempo_promedio_atencion_seg` int DEFAULT NULL,
  `dias_faltados_justificados` int DEFAULT NULL,
  `dias_faltados_injustificados` int DEFAULT NULL,
  `rut_corregido` varchar(2) DEFAULT NULL,
  PRIMARY KEY (`id_reporte`)
) ENGINE=InnoDB AUTO_INCREMENT=16836 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `seleccion_anterior`
--

DROP TABLE IF EXISTS `seleccion_anterior`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `seleccion_anterior` (
  `id_seleccion` int NOT NULL AUTO_INCREMENT,
  `analista` varchar(30) NOT NULL,
  `rut` varchar(10) NOT NULL,
  `nombre` varchar(100) DEFAULT NULL,
  `telefono` varchar(12) DEFAULT NULL,
  `fecha_llamado` date DEFAULT NULL,
  `estado` varchar(50) DEFAULT NULL,
  `campana` varchar(30) DEFAULT NULL,
  `grupo` varchar(30) DEFAULT NULL,
  `referido` varchar(10) DEFAULT NULL,
  `rut_corregido` varchar(2) DEFAULT NULL,
  PRIMARY KEY (`id_seleccion`)
) ENGINE=InnoDB AUTO_INCREMENT=2638 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-17 10:05:39
