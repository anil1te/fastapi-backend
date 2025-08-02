import mysql.connector
from colorama import Fore

def db_connect():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='your_username',
            password='your_password',
            database='your_database'
        )
        return connection
    except mysql.connector.Error as err:
        print(Fore.RED + f"ОШИБКА | при подключении к бд : {err}")
        return None