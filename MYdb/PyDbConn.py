import mysql.connector
import json
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from Utilities.util import first_chunk_embed_store


def get_data():
    try:
        # MySQL Connection
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Abcdef@007",  # change this
            database="test_data",
        )

        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT id, title, description, resolution FROM tickets")
        rows = cursor.fetchall()
        conn.close()
        # Convert to JSON
        # print(rows)
        # json_data = json.dumps(rows, indent=4)
        # print(type(json_data))
        res = first_chunk_embed_store(rows)
        return res

    except mysql.connector.Error as e:
        return f"MySQL Error: {e}"


print(get_data())
