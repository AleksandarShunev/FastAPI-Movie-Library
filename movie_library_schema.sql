CREATE DATABASE movie_library_db
CHARACTER SET utf8mb4;
USE movie_library_db;

CREATE TABLE `movies` (
  movie_id     INT AUTO_INCREMENT NOT NULL,
  title        VARCHAR(216) NOT NULL,
  director     VARCHAR(64) DEFAULT NULL,
  release_year SMALLINT NOT NULL,
  rating       DECIMAL(3,1) DEFAULT NULL,
  PRIMARY KEY (movie_id),
  CONSTRAINT chk_release_year CHECK (release_year BETWEEN 1888 AND 2027),
  CONSTRAINT chk_rating CHECK (rating BETWEEN 0.0 AND 10.0)
);


CREATE TABLE `roles` (
  role_id        INT NOT NULL AUTO_INCREMENT,
  role_name      VARCHAR(20) NOT NULL UNIQUE,
  PRIMARY KEY (role_id)
);


CREATE TABLE `users` (
  user_id         INT AUTO_INCREMENT NOT NULL,
  username        VARCHAR(16) NOT NULL UNIQUE,
  password_hash   VARCHAR(255) NOT NULL,
  role_id         INT NOT NULL,
  PRIMARY KEY (user_id),
  FOREIGN KEY (role_id) REFERENCES `roles` (role_id)
);








