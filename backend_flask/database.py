import sqlite3
from datetime import datetime

DB_NAME = 'email_history.db'

def init_db():
    """Hàm tạo bảng Database nếu chưa có"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email_content TEXT,
            status TEXT,
            danger_percent REAL,
            created_at TEXT
        )
    ''')
    conn.commit()
    conn.close()
    print("✅ Đã kiểm tra/khởi tạo Database thành công!")

def save_history(email_content, status, danger_percent):
    """Hàm lưu lịch sử phân tích một email mới"""
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute('''
            INSERT INTO history (email_content, status, danger_percent, created_at)
            VALUES (?, ?, ?, ?)
        ''', (email_content, status, danger_percent, current_time))
        
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"❌ Lỗi khi lưu Database: {e}")