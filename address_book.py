adress_book = {}

def new_people():
    name = input("Введите имя человека: ")
    adress = input("Введите адрес этого человека: ")
    adress_book[name] = adress
    print ("Запись добавлена")
    print ("-" * 30)

def corect():
    name = print("Введите имя человека, адресс которого хотите изменить: ")
    new_adress = print("Введите новый адресс: ")
    adress_book[name] = new_adress
    print("Адресс обновлён")

def delete():
    name = print("Введите имя человека, которого хотите удалить из справочной книжки: ")
    del adress_book[name]
    print ("Запись удалена")
    print ("-" * 30)

def look_all():
    for name, adress in adress_book.items():
        print("Имя", name)
        print("Адресс", adress)
        print ("-" * 30)

def menu():
    print("1. Добавить человека")
    print("2. Изменить адрес")
    print("3. Удалить запись")
    print("4. Просмотреть весь словарь")
    print("5. Выйти")
    print ("-" * 30)

while True:
    menu()
    n = input("Выберите действие (1-5): ")
    if n == '1':
        new_people()
    elif n == '2':
        corect()
    elif n == '3':
        delete()
    elif n == '4':
        look_all()
    elif n == '5':
        print("Досвидос!")
        break