import sqlite3
import hashlib

class UserModel:
    def __init__(self, db_name="sepuluhjari.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def _hash_password(self, password):
        """Fungsi internal untuk mengenkripsi password."""
        return hashlib.sha256(password.encode()).hexdigest()

    def create_table(self):
        with self.conn:
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL
                )
            ''')

    def register(self, username, password):
        hashed_pw = self._hash_password(password)
        try:
            with self.conn:
                self.conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, hashed_pw))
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
        # Ambil ID user berdasarkan username untuk diteruskan ke kontroler lain
        cursor = self.conn.cursor()
        cursor.execute('SELECT id FROM users WHERE username=?', (username,))
        result = cursor.fetchone()
        return result[0] if result else None