-- Run this once against your MySQL server to create the database and tables.
-- Or let SQLAlchemy auto-create them on backend startup (main.py does this).

CREATE DATABASE IF NOT EXISTS paper_analyzer;
USE paper_analyzer;

CREATE TABLE IF NOT EXISTS papers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(500),
    authors TEXT,
    abstract TEXT,
    full_text LONGTEXT,
    upload_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    file_path VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS analysis (
    id INT AUTO_INCREMENT PRIMARY KEY,
    paper_id INT,
    summary TEXT,
    key_points TEXT,
    methodology TEXT,
    keywords TEXT,
    FOREIGN KEY (paper_id) REFERENCES papers(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS chat_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    paper_id INT,
    question TEXT,
    answer TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (paper_id) REFERENCES papers(id) ON DELETE CASCADE
);
