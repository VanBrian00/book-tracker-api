from sqlalchemy import Column, Integer, String, Boolean, Date
from database import Base

# Base di dalam Book memberi tahu SQL Alchemy kalau itu adalah tabel database.
class Book(Base):
    # nama tabel di database
    __tablename__ = "books"
    
    id = Column(Integer, primary_key=True, index=True)
    nama_buku = Column(String, nullable=False)
    penulis = Column(String, nullable=False)
    genre = Column(String, nullable=True)
    total_dibaca_habis = Column(Integer, default=0)
    tanggal_terakhir_dibaca = Column(Date, nullable=True)
    sedang_dibaca = Column(Boolean, default=False)