USE db_donatur;

CREATE TABLE IF NOT EXISTS tm_donatur (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(150) NOT NULL,
    nomor_hp VARCHAR(25) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    alamat TEXT NOT NULL,
    created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(100) DEFAULT 'system',
    updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    updated_by VARCHAR(100) DEFAULT 'system',
    INDEX idx_donatur_nama (nama),
    INDEX idx_donatur_hp (nomor_hp)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Seed Data Awal
INSERT IGNORE INTO tm_donatur (id, nama, nomor_hp, email, alamat, created_by, updated_by) VALUES
(1, 'Ahmad Fauzi', '081234567890', 'ahmad.fauzi@example.com', 'Jl. Pahlawan No. 12, Gombong', 'system', 'system'),
(2, 'Siti Aminah', '085678901234', 'siti.aminah@example.com', 'Jl. Yos Sudarso No. 45, Kebumen', 'system', 'system'),
(3, 'Budi Santoso', '087812345678', 'budi.santoso@example.com', 'Jl. Ahmad Yani No. 8, Kebumen', 'system', 'system');