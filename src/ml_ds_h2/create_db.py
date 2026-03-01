import os 
import sqlite3

def create_db():
    with open('db.sql', 'r') as file:
        sql = file.read()

    with sqlite3.connect('db.db') as con:
        cur = con.cursor()
        try:
            cur.executescript(sql)
        except sqlite3.Error as err:
            print('Error: ', err)

if __name__ == '__main__':
    create_db()