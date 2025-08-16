import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='sql113.infinityfree.com',
        user='if0_39718687',
        password='pa00w4rd',
        database='if0_39718687_XXX',
        port=3306
    )

    if connection.is_connected():
        print("Connection successful!")
        # Optional: check server info
        print("Server version:", connection.get_server_info())

except Error as e:
    print("Error while connecting to MySQL:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
        print("Connection closed.")
