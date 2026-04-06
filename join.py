import sqlite3 as yay
import pandas as pd
pd.set_option('display.max_rows', None)
conn=yay.connect(r"database.sqlite")

tables=pd.read_sql("""SELECT * FROM sqlite_master WHERE type = "table";""",conn)

print(tables)

inner=pd.read_sql("""SELECT c.Country_Id,c.Country_Name,ci.City_Name FROM country c INNER JOIN city ci ON c.Country_Id=ci.Country_Id;""",conn)

print(inner)

cross=pd.read_sql("""SELECT c.Country_Id,c.Country_Name,ci.City_Name FROM country c CROSS JOIN city ci ;""",conn)
print(cross)


left=pd.read_sql("""SELECT c.Country_Id,c.Country_Name,ci.City_Name FROM country c LEFT JOIN city ci ON c.Country_Id=ci.Country_Id;""",conn)
print(left)


union=pd.read_sql("""SELECT Country_Name FROM Country UNION SELECT City_Name FROM City;""",conn)
print(union)