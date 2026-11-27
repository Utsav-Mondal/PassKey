import sqlite3

def connect_database():
    try:
        conn = sqlite3.connect('passwords.db')
        return conn
    except sqlite3.Error as e:
        print("Error connecting to database:", e)

def create_tables(conn):
    
    try:
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS passwords (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                website TEXT NOT NULL,
                username TEXT NOT NULL,
                password TEXT NOT NULL,
                notes TEXT
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS master_auth (
                password_hash BLOB NOT NULL,
                salt BLOB NOT NULL,
                iterations INTEGER NOT NULL
            )
        ''')

        conn.commit()

    except sqlite3.Error as e:
        print("Error creating table:", e)


def save_master_auth(conn, derived_key, salt, ITERATIONS):
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO master_auth (password_hash, salt, iterations)
            VALUES (?, ?, ?)
        ''', (derived_key, salt, ITERATIONS))
        conn.commit()
    except sqlite3.Error as e:
        conn.rollback()
        print("Error saving master auth:", e)


def get_master_auth(conn):
    try:
        cursor = conn.cursor()
        cursor.execute('''
        SELECT password_hash, salt, iterations
        From master_auth
        ''')
        return cursor.fetchone()
    except sqlite3.Error as e:
        print("Error reading master auth:", e)
        return None


def close_database(conn):
    try :
        conn.close()
    except sqlite3.Error as e:
        print("Error closing database:", e)


conn = connect_database()
create_tables(conn)
close_database(conn)