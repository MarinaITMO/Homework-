
import sqlite3

# подключаемся к базе
con = sqlite3.connect("books.db")
cur = con.cursor()

# задание 1 - создаем и наполняем базу

query_authors = """
CREATE TABLE IF NOT EXISTS Authors (
    id INTEGER PRIMARY KEY,
    First_Name VARCHAR(50) NOT NULL,
    Last_Name VARCHAR(50) NOT NULL,
    Birth_Year INTEGER,
    Death_Year INTEGER,
    Bio TEXT
);
"""
query_books = """
CREATE TABLE IF NOT EXISTS Books (
    id INTEGER PRIMARY KEY,
    Title VARCHAR(255) NOT NULL,
    Published_Date INTEGER,
    Author_id INTEGER,
    FOREIGN KEY (Author_id) REFERENCES Authors(id)
);
"""
cur.execute(query_authors)
cur.execute(query_books)

authors = [
    (1, "Александр", "Пушкин", 1799, 1837, "Великий русский поэт"),
    (2, "Лев", "Толстой", 1828, 1910, "Автор романа 'Война и мир'"),
    (3, "Джоан", "Роулинг", 1965, None, "Британская писательница"),
    (4, "Джордж", "Мартин", 1948, None, "Автор цикла 'Песнь Льда и Огня'"),
    (5, "Джордж", "Оруэлл", 1903, 1950, "Автор антиутопии '1984'")
]

books = [
    (1, "Евгений Онегин", 1833, 1),
    (2, "Война и мир", 1869, 2),
    (3, "Анна Каренина", 1878, 2),
    (4, "Гарри Поттер и философский камень", 1997, 3),
    (5, "Гарри Поттер и Тайная комната", 1998, 3),
    (6, "Игра престолов", 1996, 4),
    (7, "Битва королей", 1998, 4),
    (8, "1984", 1949, 5),
    (9, "Скотный двор", 1945, 5),
    (10, "Гарри Поттер и узник Азкабана", 1999, 3)
]

cur.executemany("INSERT OR IGNORE INTO Authors VALUES(?, ?, ?, ?, ?, ?);", authors)
cur.executemany("INSERT OR IGNORE INTO Books VALUES(?, ?, ?, ?);", books)
con.commit()

# задание 2 - функции для вывода наших данных

def show_authors():
    print("\n список авторов")
    cur.execute("SELECT * FROM Authors")
    for row in cur.fetchall():
        print(row)

def show_books():
    print("\n список книг")
    cur.execute("SELECT * FROM Books")
    for row in cur.fetchall():
        print(row)

# задание 3 - функции для добавления данных

def add_author():
    print("\n добавление нового автора ")
    id_a = int(input("Введите ID автора (число)"))
    first_name = input("Введите имя автора")
    last_name = input("Введите фамилию автора")
    birth_year = int(input("Введите год рождения"))
    
    death_year_input = input("Введите год смерти (если автор жив, нажмите Enter)")
    if death_year_input == "":
        death_year = None
    else:
        death_year = int(death_year_input)
        
    bio = input("введите краткую биографию ")

    cur.execute("INSERT INTO Authors VALUES(?, ?, ?, ?, ?, ?);", 
                (id_a, first_name, last_name, birth_year, death_year, bio))
    con.commit()
    print("Автор успешно добавлен в базу")


def add_book():
    print("\n добавим новую книгу")
    id_b = int(input("Введите ID книги (число)"))
    title = input("Введите название книги ")
    published_date = int(input("Введите год публикации")) 
    author_id = int(input("Введите ID автора, который написал книгу"))

    cur.execute("INSERT INTO Books VALUES(?, ?, ?, ?);", 
                (id_b, title, published_date, author_id))
    con.commit()
    print("Книга успешно добавлена")

# задание 4: Меню программы

def main_menu():
    # цикл, чтобы программа работала пока не выберет человек выход
    while True:
        print("меню программы")
        print("1) Отобразить данные об авторах;")
        print("2) Отобразить данные о книгах;")
        print("3) Добавить нового автора")
        print("4) Добавить новую книгу;")
        print("0) Выход из программы.")
        
        # выбор пользователя
        choice = input("введите число от 1до 4 ")

        if choice == "1":
            show_authors()
        elif choice == "2":
            show_books()
        elif choice == "3":
            add_author()
        elif choice == "4":
            add_book()
        elif choice == "0":
            print("До свидания!")
            break  
        else:
            print("Введено неверное значение")

main_menu()
con.close()
