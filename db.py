import psycopg2
def db_connect():
    conn = psycopg2.connect(
        host = "localhost",
        database = "postgres",
        user = "postgres",
        password = "lazizbek010"
    )
    return conn
