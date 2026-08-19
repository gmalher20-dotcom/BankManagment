import mysql.connector as myconn

def connect():
    return myconn.connect(
        host="localhost",
        user="root",
        password="G@briel2007",
        database="bank_system"
    )
