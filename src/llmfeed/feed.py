import sqlite3

DATABASE_NAME = "llmfeed.db"

class Feed():
    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_NAME)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                author TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()

    def add_post(self, title, content, author):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO posts (title, content, author)
            VALUES (?, ?, ?)
        ''', (title, content, author))
        self.conn.commit()

    def get_posts(self, limit, offset):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT id, title, content, author, timestamp
            FROM posts
            ORDER BY timestamp DESC
            LIMIT ? OFFSET ?
        ''', (limit, offset))
        return cursor.fetchall()

    def read_page(self, page_number, page_size=8):
        offset = (page_number - 1) * page_size
        posts = self.get_posts(limit=page_size, offset=offset)
        return posts

    def close(self):
        self.conn.close()

    def latest_id(self):
        row = self.conn.execute("SELECT COALESCE(MAX(id), 0) FROM posts").fetchone()
        return row[0]

