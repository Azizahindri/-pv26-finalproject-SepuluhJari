import sqlite3
import hashlib


class UserModel:
    def __init__(self, db_name="sepuluhjari.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def create_table(self):
        with self.conn:
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    full_name TEXT,
                    best_wpm INTEGER NOT NULL DEFAULT 0,
                    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            ''')

    def register(self, username, password, full_name=None):
        hashed_pw = self._hash_password(password)
        display_name = full_name if full_name else username
        try:
            with self.conn:
                self.conn.execute(
                    'INSERT INTO users (username, password, full_name) VALUES (?, ?, ?)',
                    (username, hashed_pw, display_name)
                )
            return True, "Akun berhasil didaftarkan!"
        except sqlite3.IntegrityError:
            return False, "Username sudah digunakan!"
        except Exception as e:
            return False, f"Terjadi kesalahan: {e}"

    def authenticate(self, username, password):
        hashed_pw = self._hash_password(password)
        cursor = self.conn.cursor()
        cursor.execute('SELECT id FROM users WHERE username=? AND password=?', (username, hashed_pw))
        user = cursor.fetchone()

        if user:
            return True, f"Selamat datang, {username}!"
        else:
            return False, "Username atau password salah!"

    def get_user_id(self, username):
        cursor = self.conn.cursor()
        cursor.execute('SELECT id FROM users WHERE username=?', (username,))
        result = cursor.fetchone()
        return result[0] if result else None

    def get_profile(self, username):
        cursor = self.conn.cursor()
        cursor.execute(
            'SELECT id, username, full_name, best_wpm, created_at FROM users WHERE username=?',
            (username,)
        )
        result = cursor.fetchone()
        if result:
            return {
                "id": result[0],
                "username": result[1],
                "full_name": result[2],
                "best_wpm": result[3],
                "created_at": result[4],
            }
        return None

    def update_best_wpm(self, user_id, new_wpm):
        with self.conn:
            self.conn.execute(
                'UPDATE users SET best_wpm = ? WHERE id = ? AND ? > best_wpm',
                (new_wpm, user_id, new_wpm)
            )
    def set_best_wpm(self, user_id, value):
        with self.conn:
            self.conn.execute(
                'UPDATE users SET best_wpm = ? WHERE id = ?',
                (value, user_id)
            )