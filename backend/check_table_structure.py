import sqlite3

# Connect to the database
conn = sqlite3.connect('todo_app.db')
cursor = conn.cursor()

# Check the structure of the users table
try:
    cursor.execute('PRAGMA table_info(users);')
    users_columns = cursor.fetchall()
    print('Users table structure:')
    for col in users_columns:
        print(f'  {col[1]} ({col[2]}) - {"Primary Key" if col[5] else ""}')
except sqlite3.OperationalError as e:
    print('Error getting users table info:', e)

# Check the structure of the tasks table
try:
    cursor.execute('PRAGMA table_info(tasks);')
    tasks_columns = cursor.fetchall()
    print('\nTasks table structure:')
    for col in tasks_columns:
        print(f'  {col[1]} ({col[2]}) - {"Primary Key" if col[5] else ""}')
except sqlite3.OperationalError as e:
    print('Error getting tasks table info:', e)

conn.close()