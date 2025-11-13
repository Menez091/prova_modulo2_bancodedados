import sqlite3

banco=sqlite3.connect('escola.db')
cursor = banco.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS escola(id INTEGER PRIMARY KEY AUTOINCREMENT,nome TEXT NOT NULL,idade INTEGER,email TEXT)")

# cursor.execute ("INSERT INTO escola Values(1,'Nathi',16,'Nat12@gmail.com')")
# cursor.execute ("INSERT INTO escola Values(2,'lolo','17','lolo12t@gmail.com')")
# cursor.execute ("INSERT INTO escola Values(3,'bibi','18','bibi12@gmail.com')")



# cursor.execute("UPDATE escola SET nome='Lala' WHERE nome='Nathi' ")
# cursor.execute("UPDATE escola SET nome='Sasa' WHERE nome='lolo' ")
# cursor.execute("UPDATE escola SET email='Nat124@gmail.com' WHERE email='Nat12@gmail.com' ")


# cursor.execute("DELETE FROM escola WHERE nome='Lala'")
# cursor.execute("DELETE FROM escola WHERE idade='18'")
# cursor.execute("DELETE FROM escola WHERE email='Nat124@gmail.com'")


cursor.execute("SELECT * FROM escola")
print(cursor.fetchall())

banco.commit()