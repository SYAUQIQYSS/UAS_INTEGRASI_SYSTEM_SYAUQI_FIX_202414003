from datetime import datetime
import uuid

def generate_ref_number() -> str:
    """Menghasilkan nomor referensi transaksi unik otomatis."""
    tanggal = datetime.now().strftime("%Y%m%d")
    kode_unik = uuid.uuid4().hex[:6].upper()
    return f"ZKT-{tanggal}-{kode_unik}"