from fastapi import FastAPI
import psycopg2

app = FastAPI()

connection = psycopg2.connect(
    host="localhost",
    port=5432,
    database="postgres",
    user="postgres",
    password="rudra"
)

@app.get("/users")
def get_users():
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()    #[[102,"Elon","React"],[101,"Steve Jobs","AI"]]
    print(rows)
    result = []
    for row in rows:
        result.append({
            'id': row[0],
            'name': row[1],
            'course': row[2]
        })
    return result       #[{"id":102,"name":"Elon","course":"React"},{"id":101,"name":"Steve Jobs","course":"AI"}]
    cursor.close()
    return rows