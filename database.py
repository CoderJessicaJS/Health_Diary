import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), 'instance', 'diary.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mood TEXT NOT NULL,
            sleep_hours REAL DEFAULT 0,
            water INTEGER DEFAULT 0,
            notes TEXT DEFAULT '',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def get_all_entries():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM entries ORDER BY created_at DESC')
    entries = cursor.fetchall()
    conn.close()
    return entries

def add_entry(mood, sleep_hours, water, notes):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO entries (mood, sleep_hours, water, notes) VALUES (?, ?, ?, ?)',
        (mood, sleep_hours, water, notes)
    )
    conn.commit()
    conn.close()

def delete_entry(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM entries WHERE id = ?', (id,))
    conn.commit()
    conn.close()

MOODS = [
    {'id': 'great', 'emoji': '😄', 'label': 'Great'},
    {'id': 'good', 'emoji': '🙂', 'label': 'Good'},
    {'id': 'okay', 'emoji': '😐', 'label': 'Okay'},
    {'id': 'bad', 'emoji': '😔', 'label': 'Bad'},
    {'id': 'terrible', 'emoji': '😭', 'label': 'Terrible'},
]