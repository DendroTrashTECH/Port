
import psycopg2
import random

class DatabaseManager:
    
    error_text = "DATABASE ERROR. But you can continue your training. Make it faster than 20 UPS. HAHAHA"
    def __init__(self, dbname, user, password, port=5432, host = 'localhost'):
        try:
            self.conn = psycopg2.connect(
                host=host,
                dbname=dbname,
                user=user,
                password=password,
                port=port
            )
            self.cursor = self.conn.cursor()
        except Exception:
            self.conn = None
            self.cursor = None
    
    def get_random_text(self):
        if not self.cursor:
            return None
        try:
            self.cursor.execute("SELECT id FROM Texts")
            ids = [row[0] for row in self.cursor.fetchall()]
            if not ids:
                return None

            random_id = random.choice(ids)
            self.cursor.execute("SELECT text_context FROM texts WHERE id = %s", (random_id,))
            result = self.cursor.fetchone()
            if result:
                return self.clean_spaces(result[0])
            else:
                return None
        except Exception:
            return self.error_text # Easter egg

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
            
            
    def clean_spaces(self, text): # This is, by god's sake, the most elegant crutch
        return ' '.join(text.split()) 

