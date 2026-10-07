import mysql.connector

# Establish connection to the database

connection = mysql.connector.connect(
        host="*",        
        user="*",    # Replace with your MySQL username
        password="*",# Replace with your MySQL password
        database="*" # Replace with your target database name
    )

if connection.is_connected():
        print("Successfully connected to MySQL database!")

###function to see info on a card in the database
def cardsearch(cardname):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM base_cards_list WHERE Name = %s", (cardname,))
    row = cursor.fetchall()
    if not row:
        return("Record not found in database!")
    else: 
          return(list((row)[0]))



###test of function

###print(cardsearch("starscale alpha"))



