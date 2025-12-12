#Intro
import sqlite3
import pandas as pd
data = sqlite3.connect("films.db")

age = int(input("Quel est votre age ? "))
if age > 18:
    adult=1
else:
    adult=0
#ajouter la commande pr suppr en fonction age

#Questions
typeQ = input("Recherchez vous un type de film en particulier ? ")
if typeQ == "oui":
    type = input("Choisissez entre: Documentaire - Short - Video - Animation - Film normal > ")

genreQ = input("Recherchez vous un genre de film en particulier ? ")
if genreQ == "oui":
    genre = input("Choisissez entre: Comedy - Romance > oui")

yearQ = input("Avez vous une date de publication idéale ? ")
if yearQ == "oui":
    year = int(input("Format: XXXX > "))

dureeQ = input("Avez vous une durée idéale ? ")
if dureeQ == "oui":
    duree = int(input("Format: XXX en minutes > "))

popQ = input("Recherchez vous un degré de popularité en particulier ? ")
if popQ == "oui":
    pop = input("Choisissez entre: Célèbre - normal - rare > ")

#Suppression
cursor = data.cursor()
cursor.execute(f"""DELETE FROM films_final WHERE startYear > '{year+5}' OR startYear < '{year-5} OR Type ! '{type} OR duree > '{duree+20}' OR duree < '{duree-20}';""")
filmsbis = cursor.fetchall()
data.close()

#Coeffs

#Commandes
#query = f"""
#SELECT primaryTitle, startYear, averageRating
#FROM Films_complets
#WHERE genres LIKE '%{genre}%'
#ORDER BY averageRating DESC
#LIMIT 10;
#"""

#Final
#commande = pd.read_sql_query(query, basedata)
#print(commande)

