import mysql.connector

# Establish connection to the database
connection = mysql.connector.connect(
        host="*",        
        user="*",    # Replace with your MySQL username
        password="*",# Replace with your MySQL password
        database="*" # Replace with your target database name
    )

###prints message if connection is successful
if connection.is_connected():
        print("Successfully connected to MySQL database!")

###searches for a card
def cardsearch(cardname):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM base_cards_list WHERE Name = %s", (cardname,))
    row = cursor.fetchone()
    if row is None:
        return None  # or [] or raise, however you want to handle it
    return [value for value in row if value is not None]








