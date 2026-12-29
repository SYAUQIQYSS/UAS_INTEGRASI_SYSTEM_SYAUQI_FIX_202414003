USE db_penerimaan;

CREATE TABLE IF NOT EXISTS trs_penerimaan (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ref_number VARCHAR(50) NOT NULL UNIQUE,
    id_donatur INT NOT NULL,
    jenis_dana ENUM(
        'ZAKAT_FITRAH',
        'ZAKAT_MAAL',
        'INFAK_TERIKAT',
        'INFAK_TIDAK_TERIKAT'
    ) NOT NULL,
    metode_pembayaran ENUM(
        'TUNAI',
        'TRANSFER_BANK',
        'QRIS'
    ) NOT NULL,
    no_rekening VARCHAR(50) NULL,
    nama_bank VARCHAR(100) NULL,
    nominal DECIMAL(15, 2) NOT NULL CHECK (nominal > 0),
    tgl_transaksi DATE NOT NULL,
    keterangan TEXT NULL,
    status ENUM('TERCATAT', 'TERVERIFIKASI', 'DIBATALKAN') NOT NULL DEFAULT 'TERCATAT',
    created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(100) DEFAULT 'system',
    updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    updated_by VARCHAR(100) DEFAULT 'system',
    INDEX idx_penerimaan_donatur (id_donatur),
    INDEX idx_penerimaan_ref (ref_number),
    INDEX idx_penerimaan_jenis (jenis_dana),
    INDEX idx_penerimaan_tgl (tgl_transaksi),
    INDEX idx_penerimaan_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Seed Data Awal
INSERT IGNORE INTO trs_penerimaan (
    ref_number, id_donatur, jenis_dana, metode_pembayaran,
    no_rekening, nama_bank, nominal, tgl_transaksi, keterangan, status,
    created_by, updated_by
) VALUES
('ZKT-20261229-A1B2C3', 1, 'ZAKAT_MAAL', 'TRANSFER_BANK', '1234567890', 'BSI', 2500000.00, '2026-12-29', 'Zakat maal akhir tahun', 'TERCATAT', 'system', 'system'),
('INF-20261229-D4E5F6', 2, 'INFAK_TIDAK_TERIKAT', 'QRIS', NULL, NULL, 150000.00, '2026-12-29', 'Infak Jumat', 'TERVERIFIKASI', 'system', 'system'),
('ZKT-20261228-G7H8I9', 3, 'ZAKAT_FITRAH', 'TUNAI', NULL, NULL, 50000.00, '2026-12-28', 'Zakat fitrah keluarga', 'TERCATAT', 'system', 'system');