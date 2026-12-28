# BOOK TRACKER API

Projek ini dibuat untuk belajar, latihan FastAPI, dan untuk keperluan pribadi.
Jika mau dipakai silahkan pakai saja.

## Prasyarat

Sebelum mencoba kode Komputer atau Laptop harus memiliki Python dan PostgreSQL.
Jika mau pakai DB lain Silahkan saja.
Cara menjalankan kode ini hanya berlaku di Windows

## Tech Stack
1. FastAPI
2. PostgreSQL
3. SQLAlchemy

## Cara menjalankan kode

1. Clone projek ini di folder yang kamu mau, kemudian masuk ke dalam foldernya.
2. Setelah di dalam folder buat Virtual Environment dengan menulis perintah ini di terminal pada lokasi projek:

   ```bash
   python -m venv venv
   ```

3. Jalankan VEnv-nya dengan mengetik perintah ini di terminal yang lokasinya di projek:
   
   Untuk terminal PowerShell: 
   ```bash
   venv/Scripts/activate
   ``` 

   Untuk terminal CMD: 
   ```bash
   venv\Scripts\activate
   ``` 
   

4. Pada CMD/ terminal yang sama dengan langkah 3, tulisankan dan jalankan perintah di bawah ini :

   ```bash
   pip install -r requirements.txt
   ```

   jika di CMD/ terminal baru ulangi lagi langkah 3 agar langkah 4 bisa jalan.

5. Buat DataBase dulu. Karena saya pakai PostgreSQL saya buat langsung di pgAdmin.
   Untuk Tabelnya terbuat otomatis oleh kode py.

6. Buat file ".env" dan isi dengan kode di bawah ini jika pakai PostgreSQL:

   ```bash
   DATABASE_URL=postgresql://postgres:"Pass DB Kalian"@localhost:"Port DB Kalian"/"Nama DB Kalian"
   ```

   Ganti yang di dalam "" sesuai dengan keterangan! contoh: Pass DB = Qwerty123

7. Jika semua sudah ketik perintah ini di terminal :

   ```bash
   uvicorn main:app --reload
   ```
8. Buka alamat website di bawah ini untuk melihat hasilnya:

   http://127.0.0.1:8000/docs

Sekian dari saya, mohon maaf jika ada kata kata yang salah dan menyinggung.