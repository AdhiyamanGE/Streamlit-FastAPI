import mysql.connector
import json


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
        json_data = json.dumps(rows, indent=4)
        print(type(json_data))
        return json_data

    except mysql.connector.Error as e:
        return f"MySQL Error: {e}"


print(get_data())
