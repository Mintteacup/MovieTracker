import sqlite3

def create_table():
        
    # Connect to the database (or create it if it doesn't exist)
    conn = sqlite3.connect('movies.db')
    cursor = conn.cursor()
        
     # Create the movies table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date_watched TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

def save_movies(name, date):

    conn = sqlite3.connect('movies.db')
    cursor = conn.cursor()

    # Insert the movie into the table
    cursor.execute('''
        INSERT INTO movies (name, date_watched)
        VALUES (?, ?)
    ''', (name, date.isoformat()))

    # Commit the changes and close the connection
    conn.commit()
    conn.close()

def get_movies():

    conn = sqlite3.connect('movies.db')
    cursor = conn.cursor()

    cursor.execute("select * from movies ORDER BY date_watched")

    movies = cursor.fetchall()

    conn.close()

    return movies