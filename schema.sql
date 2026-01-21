DROP DATABASE IF EXISTS space_mission_db;
CREATE DATABASE space_mission_db;
USE space_mission_db;

-- ================= USERS =================
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    password VARCHAR(50) NOT NULL,
    role ENUM('admin','user') NOT NULL
);

INSERT INTO users (username, password, role) VALUES
('admin','admin','admin'),
('user','user','user');

-- ================= OFFICERS =================
CREATE TABLE officers (
    officer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    rank_name VARCHAR(50),
    specialization VARCHAR(100),
    status ENUM('FREE','ASSIGNED') DEFAULT 'FREE'
);

-- ================= MISSIONS =================
CREATE TABLE missions (
    mission_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    status ENUM('UPCOMING','ONGOING','COMPLETED'),
    payload VARCHAR(200)
);

-- ================= ASSIGNMENTS =================
CREATE TABLE mission_assignments (
    assignment_id INT AUTO_INCREMENT PRIMARY KEY,
    officer_id INT,
    mission_id INT,
    CONSTRAINT fk_officer
        FOREIGN KEY (officer_id) REFERENCES officers(officer_id)
        ON DELETE SET NULL,
    CONSTRAINT fk_mission
        FOREIGN KEY (mission_id) REFERENCES missions(mission_id)
        ON DELETE SET NULL
);

-- ================= DISCOVERIES =================
CREATE TABLE discoveries (
    discovery_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    mission_id INT,
    officer_id INT,
    discovery_date DATE,
    CONSTRAINT fk_disc_mission
        FOREIGN KEY (mission_id) REFERENCES missions(mission_id)
        ON DELETE SET NULL,
    CONSTRAINT fk_disc_officer
        FOREIGN KEY (officer_id) REFERENCES officers(officer_id)
        ON DELETE SET NULL
);
