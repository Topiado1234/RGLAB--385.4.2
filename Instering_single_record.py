# Import library
import mysql.connector as mydbconnection
from mysql.connector import Error

def connect():
    conn = None

    try:
        # Establish a connection
        conn = mydbconnection.connect(
            database='usersdb',
            user='root',
            password='Akorede$13'
        )
        print('🎉 Connection to SQL DB')
              
        # perform SQL operations
        cursor = conn.cursor()

        # create a query to use
        mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date) 
                           VALUES (15, 'Lenovo ThinkPad P71', 6459, '2019-08-14') """

        # Execute query with the cursor.execute() function
        cursor.execute(mySql_insert_query)
        conn.commit()
        print(cursor.rowcount, "Record inserted successfully into Laptop Table")

        cursor.close()

    except Error as e:
        print(f'❌ Error: {e}')

    finally:
        if  conn is not None and conn.is_connected():
            conn.close()
            print('🛑 Connection Closed')

if __name__ == '__main__':
    connect()