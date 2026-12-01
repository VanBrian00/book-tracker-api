from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from  database import SessionLocal, engine
import models
import schemas

# perintah untuk buat tabel di db berdasarkan model yang telah dibuat di models.py
# kalau sudah ada tabelnya, perintah ini akan diabaikan.
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# untuk membuat session ke db kemudian diberikan ke endpoint yang membutuhkannya.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        # menutup session ke db setelah selesai digunakan.
        db.close()
        
@app.get("/")
def read_root():
    return {"message": "Selamat datang di Daftar Buku Jovan!"}

@app.post("/books/", response_model=schemas.BookResponse)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    db_book = models.Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

@app.get("/books/", response_model=list[schemas.BookResponse])
def get_books(db: Session = Depends(get_db)):
    books = db.query(models.Book).all()
    return books

@app.get("/books/{book_id}", response_model=schemas.BookResponse, summary="Get book")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.put("/books/{book_id}", response_model=schemas.BookResponse)
def update_book(book_id: int, book: schemas.BookCreate, db: Session = Depends(get_db)):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan.")
    # untuk mengubah data yang baru diupdate menjadi dictionary
    for key, value in book.model_dump().items():
        setattr(db_book, key, value)
    db.commit()
    db.refresh(db_book)
    return db_book

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan.")
    db.delete(db_book)
    db.commit()
    return {"message": "Buku berhasil dihapus."}