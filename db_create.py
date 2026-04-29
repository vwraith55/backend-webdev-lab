"""
db_create.py
Creates the SQLite database with users and messages tables,
and seeds it with sample data.
"""
 
import sqlite3
from datetime import datetime, timedelta
import random
 
DB_PATH = 'messages.db'
 
 
def create_db():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
 
    cur.executescript('''
        CREATE TABLE IF NOT EXISTS users (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            username    TEXT    NOT NULL UNIQUE,
            password    TEXT    NOT NULL,
            age         INTEGER NOT NULL
        );
 
        CREATE TABLE IF NOT EXISTS messages (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            text        TEXT    NOT NULL,
            created_at  TEXT    NOT NULL,
            user_id     INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
    ''')
 
    # Seed sample users
    sample_users = [
        ('alice',   'password123', 28),
        ('bob',     'password456', 34),
        ('charlie', 'password789', 22),
    ]
    cur.executemany(
        'INSERT OR IGNORE INTO users (username, password, age) VALUES (?, ?, ?)',
        sample_users
    )
 
    # Seed sample messages spread across the last 7 days
    sample_messages = [
        ('Hello everyone! Excited to be here.', 1),
        ('Does anyone know a good Python resource?', 2),
        ('Just pushed my first Flask app. Feels great!', 3),
        ('Remember to commit your work often.', 1),
        ('Flask is surprisingly easy to pick up.', 2),
        ('Working on the lab assignment right now.', 3),
    ]
    now = datetime.now()
    for i, (text, user_id) in enumerate(sample_messages):
        ts = (now - timedelta(hours=i * 5)).strftime('%Y-%m-%d %H:%M:%S')
        cur.execute(
            'INSERT INTO messages (text, created_at, user_id) VALUES (?, ?, ?)',
            (text, ts, user_id)
        )
 
    con.commit()
    con.close()
    print(f'Database created at {DB_PATH}')
 
 
if __name__ == '__main__':
    create_db()
