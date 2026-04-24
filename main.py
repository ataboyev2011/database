# from db import conncet
# conn=conncet()
# cur=conn.cursor()
# conn.autocommit=True

# cur.execute(
#     "CREATE DATABASE avtosalon"
# )
# print("baza yaratildi")

# cur.execute(
#     """CREATE TABLE buyer(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )
#     """
# )
# print("table yaratildi")


# cur.execute(
#     """CREATE TABLE cars(
#     id SERIAL PRIMARY KEY,
#     car VARCHAR(100)
#     )
#     """
# )
# print("cars yaratildi")

# cur.execute(
#     """CREATE TABLE holder(
#     buyer_id INTEGER,
#     car_id INTEGER
#     )
#     """
# )
# print("table yaratildi")

# cur.execute(
#     "INSERT INTO buyer(name) VALUES('Xumoyun')"
# )
# cur.execute(
#     "INSERT INTO cars(car) VALUES('Jentra')"
# )


# cur.execute(
    
#     "INSERT INTO holder(buyer_id ,car_id) VALUES(1 ,1),(2 ,2)"
# )

# cur.execute(
#     "SELECT * FROM buyer"
# )

# cur.execute(
#     "SELECT buyer.name ,cars.car FROM holder JOIN buyer ON buyer.id = holder.buyer_id JOIN cars ON cars.id = holder.car_id"
# )

# rows = cur.fetchall()
# for row in rows:
#     print(row)






# from db import connect
# conn=connect()
# cur=conn.cursor()
# conn.autocommit=True


# cur.execute(
#     "CREATE DATABASE avtosalon"
# )
# print("👌")

# cur.execute(
#     """CREATE TABLE products(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100),
#     madel VARCHAR(100),
#     price NUMERIC (10, 2)
#     )
#     """
# )
# print("👌")

# cur.execute(
#     "INSERT INTO products(name ,madel ,price) VALUES('Jentra' ,'2020' ,10000), ('Cobalt' ,'2021' ,12000), ('Nexia' ,'2022' ,15000), ('Malibu' ,'2023' ,20000)"
# )
# print("👌")

# cur.execute(
#     "SELECT SUM(price) FROM products"
#     "SELECT AVG(price) FROM products"
#     "SELECT MIN(price) FROM products"
#     "SELECT MAX(price) FROM products"
#     "SELECT COUNT(price) FROM products"
#     "SELECT * FROM products WHERE brand NOT IN ('Jentra' , 'Cobalt')"

# )
# rows = cur.fetchall()
# for row in rows:
#     print(row)










































