import sqlite3

class TypingModel:
    def __init__(self, db_name="sepuluhjari.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        with self.conn:
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    username TEXT NOT NULL,
                    wpm REAL NOT NULL,
                    accuracy REAL NOT NULL,
                    duration INTEGER NOT NULL,
                    quote_text TEXT NOT NULL,
                    author TEXT NOT NULL,
                    played_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            ''')

    def save_session(self, user_id, username, wpm, accuracy, duration, quote_text, author):
        with self.conn:
            self.conn.execute(
                'INSERT INTO sessions (user_id, username, wpm, accuracy, duration, quote_text, author) VALUES (?,?,?,?,?,?,?)',
                (user_id, username, wpm, accuracy, duration, quote_text, author)
            )

    def get_sessions_by_user(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute(
            'SELECT id, wpm, accuracy, duration, quote_text, author, played_at FROM sessions WHERE user_id=? ORDER BY played_at DESC',
            (user_id,)
        )
        return cursor.fetchall()

    def get_best_wpm(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT MAX(wpm) FROM sessions WHERE user_id=?', (user_id,))
        result = cursor.fetchone()
        return result[0] if result[0] else 0.0

    def get_avg_accuracy(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT AVG(accuracy) FROM sessions WHERE user_id=?', (user_id,))
        result = cursor.fetchone()
        return result[0] if result[0] else 0.0

    def get_total_sessions(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM sessions WHERE user_id=?', (user_id,))
        return cursor.fetchone()[0]

    def delete_session(self, session_id):
        with self.conn:
            self.conn.execute('DELETE FROM sessions WHERE id=?', (session_id,))

    def get_all_sessions_global(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT s.id, s.username, s.wpm, s.accuracy, s.duration, s.quote_text, s.author, s.played_at, u.full_name
            FROM sessions s
            JOIN users u ON s.user_id = u.id
        ''')
        return cursor.fetchall()

    def get_session_user_id(self, session_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT user_id FROM sessions WHERE id=?', (session_id,))
        result = cursor.fetchone()
        return result[0] if result else None