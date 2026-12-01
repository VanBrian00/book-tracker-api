from pydantic import BaseModel
from datetime import date
from typing import Optional

# Template berisi field yang akan digunakan untuk membuat dan menampilkan data buku.
# dengan adanya ini tidak perlu menulis ulang field yang sama berkali kali di kelas lainnya.
class BookBase(BaseModel):
    nama_buku: str
    penulis: str
    genre: Optional[str] = None
    total_dibaca_habis: int = 0
    tanggal_terakhir_dibaca: Optional[date] = None
    sedang_dibaca: bool = False
    
# untuk kirim data baru ke API (Tambah buku baru)
# saat ini isinya kurang lebih sama dengan BookBase.
class BookCreate(BookBase):
    pass

# Untuk mengirim balik data ke user.
# id baru muncul di sini karena id dibuat otomatis oleh database dan muncul saat dikirim ke user.
class BookResponse(BookBase):
    id: int
    
    class Config:
        # Untuk membuat BookResponse bisa membaca data yang keluar dari DB.
        from_attributes = True