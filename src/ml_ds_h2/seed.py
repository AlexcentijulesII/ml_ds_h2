import sqlite3
from faker import Faker
from random import randint, choice

NUMBER_USERS = 20
NUMBER_TASKS = 40
   
fake = Faker()

def seed():
    with sqlite3.connect('db.db') as con:
        cur = con.cursor()
        cur.execute('PRAGMA foreign_keys = ON;')
        users = []

        for _ in range(NUMBER_USERS):
            users.append((fake.name(), fake.unique.email()))
        
        cur.executemany(
            'INSERT INTO users (fullname, email) VALUES (?, ?)',
            users
        )

        status = [('new',), ('in progress',), ('completed',)]
        cur.executemany(
            'INSERT INTO status (name) VALUES (?)',
            status
        )

        cur.execute('SELECT id FROM users')
        user_ids = [row[0] for row in cur.fetchall()]

        cur.execute('SELECT id FROM status')
        status_ids = [row[0] for row in cur.fetchall()]

        tasks = []
        for _ in range(NUMBER_TASKS):
            tasks.append((
                fake.sentence(),
                fake.text(),
                choice(status_ids),
                choice(user_ids)
            ))
        
        cur.executemany(
            'INSERT INTO tasks (title, description, status_id, user_id) VALUES (?, ?, ?, ?)',
            tasks
        )

if __name__ == '__main__':
    seed()