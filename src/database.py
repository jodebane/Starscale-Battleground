import mysql.connector

# Establish connection to the database

connection = mysql.connector.connect(
        host="****",        
        user="****",    # Replace with your MySQL username
        password="****",# Replace with your MySQL password
        database="****" # Replace with your target database name
    )

###prints message if connection is successful
if connection.is_connected():
        print("Successfully connected to MySQL database!")
