import sqlite3

conn = sqlite3.connect("FruitBasket.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Fruits (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Назва_фрукта TEXT NOT NULL,
    Колір TEXT NOT NULL
)
""")

cursor.executemany("""
INSERT INTO Fruits (Назва_фрукта, Колір)
VALUES (?, ?)
""", [
    ("Яблуко", "Червоне"),
    ("Банан", "Жовтий"),
    ("Апельсин", "Помаранчевий")
])

cursor.execute("""
UPDATE Fruits
SET Колір = ?
WHERE Назва_фрукта = ?
""", ("Зелене", "Яблуко"))

print("Жовті фрукти:")
cursor.execute("""
SELECT * FROM Fruits
WHERE Колір = ?
""", ("Жовтий",))
for row in cursor.fetchall():
    print(row)

print("\nВсі фрукти:")
cursor.execute("SELECT * FROM Fruits")
for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()