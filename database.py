from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

# ngambil akse file .env
load_dotenv()

# buat variabel yang berisi alamat DB saya yang sudah di set di .env
DATABASE_URL = os.getenv("DATABASE_URL")

# Penghubung antara PY dan DB
engine = create_engine(DATABASE_URL)

# Buat sesi kerja, dengan aturan tidak auto commit/ auto save.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Kelas induk untuk semua tabel yang akan saya buat
Base = declarative_base()