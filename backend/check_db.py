import sqlite3

# Connect to the database
conn = sqlite3.connect('todo_app.db')
cursor = conn.cursor()

# Get table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print('Tables in database:', tables)

# If users table exists, check its contents
try:
    cursor.execute('SELECT * FROM user;')
    users = cursor.fetchall()
    print('Users in database:', users)
    if users:
        print("User columns would be id, email, password_hash")
        for user in users:
            print(f"  ID: {user[0]}, Email: {user[1][:10]}...")  # Show partial email
except sqlite3.OperationalError as e:
    print('Error querying users table:', e)

# Check other tables if they exist
try:
    cursor.execute('SELECT * FROM todo;')
    todos = cursor.fetchall()
    print('Todos in database:', len(todos), 'items')
except sqlite3.OperationalError as e:
    print('Error querying todos table:', e)

conn.close()