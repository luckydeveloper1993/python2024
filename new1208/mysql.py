import mysql.connector

connection = mysql.connector.connect(
    host = "127.0.0.1",
    user = "root",
    password = "",
    database = "mysql"
)
if connection.is_connected():
    print("Bazaga ulandi!")