import psycopg2

conn = psycopg2.connect(
    dbname="contactdb",
    user="postgres",
    password="123",
    host="localhost",
    port="5432"
)
cur = conn.cursor()
#  IF NOT EXISTS
#  bu Agar contacts jadvali hali yo‘q bo‘lsa → yaratadi
#  Agar contacts jadvali allaqachon mavjud bo‘lsa → hech narsa qilmaydi (xato chiqarmaydi)

cur.execute('''
    CREATE TABLE IF NOT EXISTS  contacts(
    ID SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(15) NOT NULL,
    email VARCHAR(100),
    addres text
    );
'''
)
conn.commit()

def create_contact():
    name = input("Ism:")
    phone = input("phone:")
    email = input("email:")
    address = input("address")
    cur.execute(
        'INSERT INTO contacts (name,phone,email,address) values (%s,%s,%s,%s)',
        (name,phone,email,address)
    )
    conn.commit()
    print('contact qoshildi ')

def read_contact():
    cur.execute('select * from contacts')
    rows = cur.fetchall()
    if not rows:
        print('contact yoq')

    for row in rows:
        print(f"ID:{row}, ism: {row[1]},tel:{row[2]}, email{row[3]}, address{row[4]}")

def contact_update():
    cur.execute("SELECT * FROM contacts")
    rows = cur.fetchall()
    for row in rows:
        print(f"ID: {row[0]}, Ism: {row[1]}, Tel: {row[2]}, Email: {row[3]}, address{row[4]}")

    contact_id = input("qaysi id yangilansin:")
    new_phone = input("yangi te:")

    cur.execute(
        "UPDATE contacts SET phone = %s WHERE id = %s",
        (new_phone,contact_id)
    )
    conn.commit()
    print('contact yangilandi')

def delete_contact():
    cur.execute("SELECT * FROM contacts")
    rows = cur.fetchall()
    for row in rows:
        print(f"ID: {row[0]}, Ism: {row[1]}, Tel: {row[2]}, Email: {row[3]}, address{row[4]}")
    contact_id = input('qaysi id ochirilsin:')
    cur.execute("DELETE FROM contacts where id = %s", (contact_id))
    conn.commit()
    print('delete boldi')

# manager menu
def manager_menu():
    while True:
        menu_man = input("1.Contact Yaratish\n2.Contact o'qish\n3.Contact Yangilash\n4.Contact O'chirish\n0.exit")
        if menu_man == '1':
            create_contact()

        elif menu_man == '2':
            read_contact()

        elif menu_man == '3':
            contact_update()

        elif menu_man == '4':
            delete_contact()

        elif menu_man == '0':
            print('dasturdan chiqildi')
            break
        else:
            print('notogri tanlov')

# if __name__ == "__projectc__":
manager_menu()
cur.close()
conn.close()














