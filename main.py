import asyncio
from database import DatabaseConfig
from logic import Book,Reader,LibraryManager

async def main():

    db = DatabaseConfig(
        user='postgres',
        password='softclub1122',
        db_name='Library_Manager'
    )

    await db.connect()
    await db.create_tables()

    manager = LibraryManager(db)

    while True:
        print("""
        1. Добавить книгу
        2. Показать все книги
        3. Найти книгу
        4. Зарегистрировать читателя
        5. Показать всех читателей
        6. Выдать книгу
        7. Вернуть книгу
        8. Показать активные выдачи
        0. Выход
""")
        choice = input('Choose one: ')
        if choice == '1':
            title = input('Enter the  title for add: ')
            author = input('Enter the author for add: ')
            genre = input('Enter the genre for add: ')
            year = int(input('Enter the year of book for add: '))
            copies = int(input('Enter the copies for add: '))
            await manager.add_book(title,author,genre,year,copies)

        elif choice == '2':
            await manager.show_all_books()

        elif choice == '3':
            keyword = input("Enter the name of title: ")
            await manager.find_book(keyword)

        elif choice == '4':
            full_name = input("Fullname: ")
            phone = input("Phone: ")
            email = input("Email: ")
            await manager.register_reader(full_name, phone, email)

        elif choice == '5':
            await manager.show_all_readers()

        elif choice == '6':
            book_id = int(input("ID book: "))
            reader_id = int(input("ID readers: "))
            return_date = input("Date for return: ")
            await manager.issue_book(book_id, reader_id, return_date)

        elif choice == '7':
            loan_id = int(input("ID return: "))
            await manager.return_book(loan_id)

        elif choice == '8':
            await manager.show_active_loans()

        elif choice == '0':
            print("Exit...")
            break




    # b1 = Book('Harry Potter','J.K. Rouling','Fentezi',1997,5)
    # await b1.save(db)

    # r1 = Reader('Ali','901811836','ali@email.com')
    # await r1.save(db)




if __name__ == '__main__':
    asyncio.run(main())