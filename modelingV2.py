import pandas as pd
import sqlite3

# Create/open DB SQLite
conn = sqlite3.connect("movie_data.db")

#Check tables
tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)
print("Tables présentes dans la base :", tables)

#Charge TSV
df = pd.read_csv("archive/name.basics.tsv", sep="\t")
#Create table from Dataframe
df.to_sql("employee", conn, if_exists="replace", index=False)

#Modeling
conn.execute("ALTER TABLE employee RENAME COLUMN nconst TO idEmployee;")

#Check table
df_sql = pd.read_sql("SELECT * FROM employee LIMIT 5;", conn)
print(df_sql.head())

# Fermer proprement la connexion
conn.close()