import pandas as pd

#doss = pd.read_csv("title.akas.tsv", sep="\t", na_values="\\N") #Charge le fichier TSV

#V2: dtype=str pour éviter les erreurs de type (int, float, etc)
doss = pd.read_csv("title.akas.tsv", sep="\t", na_values="\\N", dtype=str, low_memory=False)

print(doss.head()) #Afficher un aperçu 

doss.to_csv("title.akas.csv", index=False) #Sauvegarde au format CSV
