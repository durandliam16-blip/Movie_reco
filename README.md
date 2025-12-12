# Movie_reco - Projet Portfolio

**Auteur :** Liam Durand 
**& Début du projet :** 09/07/2025 


## 📖 1 - Introduction
À l'origine, j'ai lancé ce projet pour me préparer avant mon alternance. Mon objectif était de pratiquer **Python**, **SQL** et de découvrir le processus **ELT** sur de grosses bases de données.

L'idée d'un outil de recommandation de films est venue après beaucoup de réflexion. Mon projet se distingue des autres car il compile un système de recommandation avec un outil classique de gestion de films "déjà vus", le tout dans un design simple et classe.

J'ai choisi le nom **"EchoCine"** pour représenter d'un côté la personnalité/l'écho de l'utilisateur, et de l'autre les films.

## ⚙️ 2 - Spécifications
L'idée est de construire un outil pour recommander des films (et séries) en fonction des réponses de l'utilisateur.

Le processus s'articule autour de 4 axes majeurs:
1.  **Préparation :** Base de données & spécifications.
2.  **Transformation :** Création de la table finale.
3.  **Codes :** Mise en place du système de coefficients.
4.  **Produit Final :** Application Movie/Series.

## 🗄️3 - Base de Donnée

### 3.1 - Le choix de la donnée
Pour trouver une base de données open source et complète, je me suis tourné vers **Kaggle** et j'ai choisi le **"IMDb Dataset"**. Ce dataset est souvent mis à jour et contient une table de notes de films, ce qui est parfait pour une recommandation.

### 3.2 - Traitement et Conversion
J'ai récupéré 5 fichiers TSV liés par un identifiant "tconst". Pour les utiliser avec DB Browser, je devais les convertir en CSV. Les outils de conversion en ligne n'étant pas capables de gérer la taille des fichiers, j'ai utilisé ma spécialité : **Python (Pandas)** pour effectuer la conversion et le nettoyage.

### 3.3 - Modélisation et Nettoyage
[cite_start]J'ai utilisé Pandas pour nettoyer les tables et effectuer les jointures[cite: 23]. Voici les étapes clés :
* **title.basics.tsv :** Renommé en `movies`. Renommage des colonnes (`tconst` -> `idmovies`, etc.), suppression de `endYear` et filtrage des valeurs nulles.
* **title.akas.tsv :** Importé et renommé en `country` pour la localisation.
* **title.principals.tsv :** Tentative d'import pour la table `employee`. ❌ Cela a fait planter mon ordinateur car le fichier était trop volumineux ! J'ai dû adapter ma méthode.
* **titles.ratings.tsv :** Jointure avec la table `movies` pour ajouter les notes (`averageRatings`) et les votes.

**Résultat final :** Une table `movies` propre d'environ 12 millions de lignes contenant l'essentiel : id, categorie, titre, date, durée, genres, note et votes.

## 💻 4 - Code et Algorithme

Dès le début, j'ai écrit un script Python pour sélectionner le film selon la réponse de l'utilisateur. Peu importe le langage final, la méthode suit cette logique :

### 4.1 - Suppression des extrêmes ("Hard Filter")
Je filtre la base de données en supprimant les films très éloignés de la demande.
* *Exemple :* Si la date voulue est 2000, je garde uniquement l'intervalle `]1995, 2005[`.
* *Sécurité :* Si l'utilisateur n'est pas majeur, tous les films avec `isAdult=1` sont retirés.

### 4.2 - Système de Coefficients
Un simple système de "Oui/Non" laissait trop de films restants. J'ai donc mis en place des coefficients.
* L'utilisateur indique à quels éléments il accorde le plus d'importance.
* L'algorithme trie les catégories avec des points et multiplie ces points par les coefficients définis.

### 4.3 - Tri Final
Si deux films sont à égalité, le choix se fait par la note des spectateurs.

## 🎨 5 - Interface et Design

Pour l'interface, j'ai hésité entre **Streamlit** (Python) et **HTML/CSS/Java**. J'ai finalement décidé d'utiliser **HTML** car je connaissais déjà les bases et c'est le standard le plus courant.

* **Design :** J'ai essayé des IA comme Natively.dev mais sans succès. J'ai finalement utilisé **Stitch** qui m'a fourni un bon thème CSS.
* **Développement :** Une fois les premières pages bien designées, j'ai pu accélérer le développement en réutilisant le header et le style via un template.

## 🚀 6 - Déploiement et Futur

[cite_start]Mon objectif est de lancer l'application sur le **Play Store** (format .aab) en utilisant **Lovable**.

### Améliorations prévues (Roadmap) :
* [cite_start][ ] Intégration de **Better-Auth** ou TikTok Login Kit pour l'authentification[cite: 92, 93].
* [cite_start][ ] Automatisation de l'ajout des prochains films sortis[cite: 94].
* [cite_start][ ] Intégration de l'**IA** pour analyser les impressions des clients sur leurs précédentes recommandations[cite: 95].
* [cite_start][ ] Adaptation du système pour les **séries**[cite: 96].
* [cite_start][ ] Ajout de **Metabase** pour la Business Intelligence (Dashboard) dans l'app[cite: 97].

---
*Codes et projet complet disponibles sur mon repo Git.* 