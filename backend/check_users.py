import sqlite3

# Connect to the database
conn = sqlite3.connect('todo_app.db')
cursor = conn.cursor()

# Check if there are any users
cursor.execute('SELECT COUNT(*) FROM users;')
user_count = cursor.fetchone()[0]
print(f'Total users in database: {user_count}')

if user_count > 0:
    cursor.execute('SELECT id, email FROM users;')
    users = cursor.fetchall()
    print('Users in database:')
    for user in users:
        print(f'  ID: {user[0]}, Email: {user[1]}')
else:
    print('No users found in the database')

# Also check tasks
cursor.execute('SELECT COUNT(*) FROM tasks;')
task_count = cursor.fetchone()[0]
print(f'Total tasks in database: {task_count}')

conn.close()