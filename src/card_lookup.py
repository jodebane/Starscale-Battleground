import database
from database import connection


>>>>>>> origin
###searches for a card
def cardsearch(cardname):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM base_cards_list WHERE Name = %s", (cardname,))
    row = cursor.fetchone()
    if row is None:
        return None  # or [] or raise, however you want to handle it
    return [value for value in row if value is not None]







