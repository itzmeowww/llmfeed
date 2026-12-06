from dataclasses import dataclass
import sqlite3

DATABASE_NAME = "llmfeed.db"
@dataclass
class Post:
    id: int
    content: str
    author: str
    reasoning: str
    timestamp: str

class Feed():
    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_NAME)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                author TEXT NOT NULL,
                reasoning TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()

    def add_post(self, content, author, reasoning):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO posts (content, author, reasoning)
            VALUES (?, ?, ?)
        ''', (content, author, reasoning))
        self.conn.commit()

    def get_posts(self, limit, offset):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT id, content, author, timestamp, reasoning
            FROM posts
            ORDER BY timestamp DESC
            LIMIT ? OFFSET ?
        ''', (limit, offset))
        results = cursor.fetchall()
        return [
            Post(id=row[0],
                 content=row[1],
                 author=row[2],
                 timestamp=row[3],
                 reasoning=row[4]
            )
            for row in results
        ]

    def read_page(self, page_number, page_size=8):
        offset = (page_number - 1) * page_size
        posts = self.get_posts(limit=page_size, offset=offset)
        return posts

    def close(self):
        self.conn.close()

    def latest_id(self):
        row = self.conn.execute("SELECT COALESCE(MAX(id), 0) FROM posts").fetchone()
        return row[0]

