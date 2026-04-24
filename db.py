# import psycopg2
# def conncet():
#     conn=psycopg2.connect(
#         host="localhost",
#         database="avtosalon",
#         user="postgres",
#         password="vorislar2026"
#     )
#     return conn





# from main import connect
# conn = connect()
# cur = conn.cursor()
# conn.autocommit = True








import psycopg2
def connect():
    conn = psycopg2.connect(
        host="localhost",
        database="postgres",
        user="postgres",
        password="vorislar2026"
    )
    return conn

























