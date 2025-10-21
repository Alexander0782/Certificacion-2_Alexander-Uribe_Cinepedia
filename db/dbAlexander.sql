-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema mydb
-- -----------------------------------------------------
-- -----------------------------------------------------
-- Schema dbalexander
-- -----------------------------------------------------
DROP SCHEMA IF EXISTS `dbalexander` ;

-- -----------------------------------------------------
-- Schema dbalexander
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `dbalexander` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci ;
USE `dbalexander` ;

-- -----------------------------------------------------
-- Table `dbalexander`.`usuarios`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `dbalexander`.`usuarios` ;

CREATE TABLE IF NOT EXISTS `dbalexander`.`usuarios` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nombre` VARCHAR(45) NOT NULL,
  `apellido` VARCHAR(45) NOT NULL,
  `email` VARCHAR(255) NOT NULL,
  `password` VARCHAR(255) NOT NULL,
  `creado_en` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `actualizado_en` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `email` (`email` ASC) VISIBLE)
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_0900_ai_ci;


-- -----------------------------------------------------
-- Table `dbalexander`.`peliculas`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `dbalexander`.`peliculas` ;

CREATE TABLE IF NOT EXISTS `dbalexander`.`peliculas` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `titulo` VARCHAR(255) NOT NULL,
  `director` VARCHAR(75) NOT NULL,
  `estreno` DATE NOT NULL,
  `sinopsis` TEXT NOT NULL,
  `autor_id` INT NOT NULL,
  `creado_en` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `actualizado_en` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  INDEX `fk_peliculas_usuarios_idx` (`autor_id` ASC) VISIBLE,
  CONSTRAINT `fk_peliculas_usuarios`
    FOREIGN KEY (`autor_id`)
    REFERENCES `dbalexander`.`usuarios` (`id`)
    ON DELETE CASCADE)
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_0900_ai_ci;


-- -----------------------------------------------------
-- Table `dbalexander`.`comentarios`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `dbalexander`.`comentarios` ;

CREATE TABLE IF NOT EXISTS `dbalexander`.`comentarios` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `contenido` TEXT NOT NULL,
  `pelicula_id` INT NOT NULL,
  `autor_id` INT NOT NULL,
  `creado_en` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `actualizado_en` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  INDEX `fk_comentarios_peliculas_idx` (`pelicula_id` ASC) VISIBLE,
  INDEX `fk_comentarios_usuarios_idx` (`autor_id` ASC) VISIBLE,
  CONSTRAINT `fk_comentarios_peliculas`
    FOREIGN KEY (`pelicula_id`)
    REFERENCES `dbalexander`.`peliculas` (`id`)
    ON DELETE CASCADE,
  CONSTRAINT `fk_comentarios_usuarios`
    FOREIGN KEY (`autor_id`)
    REFERENCES `dbalexander`.`usuarios` (`id`)
    ON DELETE CASCADE)
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_0900_ai_ci;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;

CREATE DATABASE certificacion CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
