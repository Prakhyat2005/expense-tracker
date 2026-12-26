from database import get_connection

connection = get_connection()

try:
    connection.execute("SELECT 1")
    print("SQLite database connection successful")
finally:
    connection.close()
