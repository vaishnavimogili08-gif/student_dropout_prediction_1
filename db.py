import mysql.connector

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="vaishu@0809",
            database="studentai_db"
        )

        if connection.is_connected():
            print("MySQL Connected Successfully!")

        return connection

    except mysql.connector.Error as error:
        print("MySQL Connection Error:", error)
        return None