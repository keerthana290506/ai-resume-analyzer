import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="Project1",
    user="postgres",
    password="keerthana"
)

print("Database connected successfully!")