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
  CONSTRAINT chk_release_year CHECK (release_year BETWEEN 1888 AND 2030),
  CONSTRAINT chk_rating CHECK (rating BETWEEN 1.0 AND 10.0)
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


INSERT INTO `roles` (role_id, role_name)
VALUES
  (1, 'admin'),
  (2, 'user')
;

INSERT INTO `movies` (movie_id, title, director, release_year, rating)
VALUES 
  (1, 'The Prestige', 'Christopher Nolan', 2006, 8.5),
  (2, 'Oppenheimer', 'Christopher Nolan', 2023, 8.2),
  (3, 'Interstellar', 'Christopher Nolan', 2014, 8.7),
  (4, 'Memento', 'Christopher Nolan', 2000, 8.4);





