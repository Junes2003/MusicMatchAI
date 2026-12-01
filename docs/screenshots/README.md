# Screenshots til eksamen

Upload billederne i denne mappe med filnavnene nedenfor. Billedpladserne bliver vist automatisk, når filerne er uploadet.

## 01 – Indlæsning af datasæt
Vi indlæser CSV-filen med Pandas og viser de første fem rækker med `df.head()`.

![Indlæsning af datasæt](01-indlaesning.png)

## 02 – Undersøgelse af datasæt
`df.info()` viser 114.000 rækker, 21 kolonner og datatyper. Der mangler én værdi i hver af kolonnerne artists, album_name og track_name.

![Undersøgelse af datasæt](02-dataundersoegelse.png)

## 03 – Rensning af data
Vi fjerner indekskolonnen, manglende værdier og gentagne track_id. Datasættet går fra 114.000 rækker og 21 kolonner til 89.740 rækker og 20 kolonner.

![Rensning af data](03-datarensning.png)

## 04 – Valg af features
Vi vælger ni numeriske musikalske egenskaber til K-Means-modellen.

![Valg af features](04-features.png)

## 05 – Standardisering
StandardScaler standardiserer de ni features, så forskelle i måleskala ikke dominerer afstandsberegningen.

![Standardisering](05-standardisering.png)
