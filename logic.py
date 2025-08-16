from database import DatabaseConfig
from datetime import datetime

class Book:

    def __init__(self,title,author,genre,year,coples):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
        self.coples = coples

    async def save(self,db:DatabaseConfig):
        async with db.pool.acquire() as conn:
            await conn.execute("""
            INSERT INTO books (title,author,genre,year,coples)
            VALUES ($1, $2, $3, $4, $5)   
""",self.title,self.author,self.genre,self.year,self.coples)
            print('Book saved')


class Reader:

    def __init__(self,full_name,phone,email):
        self.full_name = full_name
        self.phone = phone
        self.email = email

    async def save(self,db:DatabaseConfig):
        async with db.pool.acquire() as conn:
            await conn.execute("""
            INSERT INTO readers (full_name,phone,email)
            VALUES ($1, $2, $3)
""",self.full_name,self.phone,self.email)
            print('Reader saved')

class Loans:

    def __init__(self,book_id,reader_id,issue_date,return_date,returned):
        self.book_id = book_id
        self.reader_id = reader_id
        self.issue_date = issue_date
        self.return_date = return_date
        self.returned = returned

    async def save(self,db:DatabaseConfig):
        async with db.pool.acquire() as conn:
            await conn.execute("""
            INSERT INTO loans (book_id,reader_id,issue_date,return_date,returned)
            VALUES ($1, $2, $3, $4,$5)
""",self.book_id,self.reader_id,self.issue_date,self.return_date,self.returned)
            print('Loans saves')
        
class LibraryManager:
    
    def __init__(self,db:DatabaseConfig):
        self.db = db

    async def add_book(self,title,author,genre,year,coples):
        book = Book(title,author,genre,int(year),int(coples))
        await book.save(self.db)
        
    async def show_all_books(self):
        async with self.db.pool.acquire() as conn:
            w = await conn.fetch("SELECT * FROM books")
            if w:
                for i in w:
                    print(dict(w))
            else:
                print("Not found of book")

    async def find_book(self, key):
        async with self.db.pool.acquire() as conn:
            w = await conn.fetch("""
                SELECT * FROM books
                WHERE title ILIKE $1 OR author ILIKE $1
            """, f'%{key}%')
            if w:
                for i in w:
                    print(dict(w))
            else:
                print("Book not found")

    async def register_reader(self, full_name, phone, email):
        reader = Reader(full_name, phone, email)
        await reader.save(self.db)

    async def show_all_readers(self):
        async with self.db.pool.acquire() as conn:
            rows = await conn.fetch("SELECT * FROM readers")
            if rows:
                for row in rows:
                    print(dict(row))
            else:
                print("Readers not found")

    async def issue_book(self):
        async with self.db.pool.acquire() as conn:
            pass



    async def return_book(self):
       pass

    async def show_active_loans(self):
       pass