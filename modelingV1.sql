ALTER TABLE Infos_films RENAME COLUMN originalTitle TO VFtitle; --ex rename
SELECT * FROM Infos_films LIMIT 15 OFFSET 5; --pour avoir ex contenu

DELETE FROM Infos_films --nettoyer la table
WHERE startYear IS NULL
   OR genres IS NULL
   OR genres = ''
   OR duree IS NULL
   OR duree = ''
   OR idInfos IS NULL
   OR idInfos = ''
   OR isAdult IS NULL
   OR isAdult = ''
   OR primaryTitle IS NULL
   OR primaryTitle = ''
   OR Type IS NULL
   OR Type = '';
   
DELETE FROM Notes_films --nettoyage deuxieme table
WHERE averageRating IS NULL
   OR tconst IS NULL;
   
SELECT COUNT(*) FROM Infos_films; --Compte lignes total 

SELECT count(idNotes) FROM Notes_films WHERE Grade is 10 --verif notes 

CREATE TABLE Film_all (   --création nouvelle table
    idInfos TEXT,
    Type TEXT,
    VOtitle TEXT,
    VFtitle TEXT,
    isAdult INTEGER,
    startYear INTEGER,
    duree INTEGER,
    genres TEXT
); 

INSERT INTO Film_all --transfere des donnees dans new table
SELECT
    idInfos,
    Type,
    VOtitle,
    VFtitle,
    CAST(isAdult AS INTEGER),
    CAST(startYear AS INTEGER),
    CAST(duree AS INTEGER),
    genres
FROM Infos_films;

SELECT * FROM Film_all WHERE startYear > 2005 and duree > 80 and isAdult = 1 LIMIT 15; --verif types 

SELECT * FROM Film_all LEFT OUTER JOIN Notes_films ON idInfos = idNotes LIMIT 15; -- verif sur internet des notes, tout ok 
*/
CREATE TABLE Films_final AS --Mise en commun des 2 tables
SELECT Type, VOtitle, VFtitle, isAdult, duree, genres, Grade, numVotes, startYear
FROM Film_all
LEFT OUTER JOIN Notes_films
ON idInfos = idNotes;    

SELECT * FROM Films_final LIMIT 10; -- verif  