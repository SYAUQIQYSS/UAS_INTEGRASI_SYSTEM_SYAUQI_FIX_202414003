import os
from dotenv import load_dotenv

load_dotenv()

class DBConfig:
    DONATUR = {
        "host": os.getenv("DB_DONATUR_HOST", "127.0.0.1"),
        "port": int(os.getenv("DB_DONATUR_PORT", "3306")),
        "user": os.getenv("DB_DONATUR_USER", "root"),
        "password": os.getenv("DB_DONATUR_PASSWORD", ""),
        "database": os.getenv("DB_DONATUR_NAME", "db_donatur"),
    }

    PENERIMAAN = {
        "host": os.getenv("DB_PENERIMAAN_HOST", "127.0.0.1"),
        "port": int(os.getenv("DB_PENERIMAAN_PORT", "3307")),
        "user": os.getenv("DB_PENERIMAAN_USER", "root"),
        "password": os.getenv("DB_PENERIMAAN_PASSWORD", ""),
        "database": os.getenv("DB_PENERIMAAN_NAME", "db_penerimaan"),
    }