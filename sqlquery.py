# import Lib
import mysql.connector as mydbconnection   
from mysql.connector import Error

def connect():
    conn = None

    try:
        # Establish a connection to the database
        conn = mydbconnection.connect(
            database='usersdb',
            user='root',
            password='Akorede$13'
        )
        print('Connection established')

        # Query and values
        query = "SELECT * FROM Laptop;"

        
   # Excute Query
        cursor = conn.cursor()
        cursor.execute(query)

        records = cursor.fetchall()

        for line in records:
            print(line)
        
    except Error as e:
        print(f'❌ Error: {e}')
    
    finally:
        # Close connections
        if conn is not None and conn.is_connected():
            conn.close()
            print('🛑 SQL DB connection closed')
            


if __name__ == '__main__':
    connect()