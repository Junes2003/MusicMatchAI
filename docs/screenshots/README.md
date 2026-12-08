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

## 06 – Træning af K-Means-modellen
Vi træner modellen på de standardiserede musikfeatures med `n_clusters=5`, `random_state=42` og `n_init=10`. Med `fit_predict()` tildeles alle 89.740 sange et cluster. `value_counts().sort_index()` viser fordelingen.

![Træning af K-Means-modellen](06-modeltraening.png)

| Cluster | Antal sange |
| --- | ---: |
| 0 | 26.856 |
| 1 | 20.830 |
| 2 | 33.656 |
| 3 | 7.296 |
| 4 | 1.102 |
| **I alt** | **89.740** |

## 07 – Analyse af clusters
Vi bruger `groupby("cluster")[features].mean().round(2)` til at beregne de gennemsnitlige musikalske egenskaber for hver gruppe. Det hjælper os med at forstå de mønstre, modellen har fundet.

![Analyse af clusters](07-clusteranalyse.png)

| Cluster | Fortolkning |
| --- | --- |
| 0 | Energisk og hurtig musik |
| 1 | Rolig og akustisk musik |
| 2 | Positiv og dansevenlig musik |
| 3 | Rolig og instrumental musik |
| 4 | Taledomineret musik og lyd |

Navnene er vores fortolkninger af gruppernes gennemsnit, ikke genrer eller navne, som modellen selv har valgt. Fem clusters er vores foreløbige valg; det undersøges nærmere i Issue #6 med Elbow Method og Silhouette Score.

## 08 – Elbow Method
Vi træner K-Means med 1 til 10 clusters på de standardiserede features og sammenligner modellernes inertia. Inertia er summen af de kvadrerede afstande fra sangene til deres respektive clustercentre. Kurven har ikke et entydigt knæk, men begynder at flade mere ud omkring syv clusters.

![Elbow Method](08-elbow-method.png)

## 09 – Silhouette Score
Vi træner modeller med 2 til 10 clusters og beregner Silhouette Score på en stikprøve på 5.000 sange med `random_state=42`. Modellerne trænes stadig på alle 89.740 sange. Scoren måler, hvor godt sangene passer i deres egen gruppe sammenlignet med andre grupper.

![Silhouette Score](09-silhouette-score.png)

| Antal clusters | Silhouette Score |
| ---: | ---: |
| 2 | 0.2595 |
| 3 | 0.1634 |
| 4 | 0.1706 |
| 5 | 0.1734 |
| 6 | 0.1859 |
| 7 | 0.1923 |
| 8 | 0.1769 |
| 9 | 0.1810 |
| 10 | 0.1686 |

### Valg af antal clusters
To clusters giver den højeste score, men vi vælger at gå videre med syv clusters som et kompromis mellem gruppedeling og en mere nuanceret inddeling af musikken. Syv har den højeste score blandt modellerne med mindst tre clusters, og Elbow Method viser en aftagende forbedring omkring syv. Scoren på 0.1923 er dog relativt lav og tyder på overlap mellem grupperne. Evalueringen dokumenterer ikke i sig selv kvaliteten af de endelige musikanbefalinger.
