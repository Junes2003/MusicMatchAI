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

## 10 – Træning af den endelige model
På baggrund af evalueringen træner vi K-Means igen med `n_clusters=7`, `random_state=42` og `n_init=10`. Med `fit_predict(X_scaled)` opdaterer vi clusterkolonnen for alle 89.740 sange. Den tidligere model med fem clusters bevares i dokumentationen som udgangspunkt for evalueringen.

![Træning af den endelige model](10-endelig-model.png)

| Cluster | Antal sange |
| --- | ---: |
| 0 | 18.118 |
| 1 | 20.205 |
| 2 | 27.506 |
| 3 | 6.206 |
| 4 | 6.551 |
| 5 | 1.045 |
| 6 | 10.109 |
| **I alt** | **89.740** |

## 11 – Analyse af de syv clusters
Vi beregner gennemsnittet af de ni musikalske features for hvert cluster med `groupby("cluster")[features].mean().round(2)`. På den måde kan vi fortolke grupperne ud fra deres musikalske egenskaber på den oprindelige måleskala.

![Analyse af de syv clusters](11-endelig-clusteranalyse.png)

| Cluster | Fortolkning | Kendetegn |
| --- | --- | --- |
| 0 | Rolig og akustisk musik | Lav energi (0.37), høj acousticness (0.69) |
| 1 | Energisk og hurtig musik | Høj energi (0.82), tempo på 139.66 BPM |
| 2 | Positiv og dansevenlig musik | Danceability på 0.71 og valence på 0.70 |
| 3 | Musik med livepræg | Høj liveness (0.75) og energi (0.75) |
| 4 | Rolig akustisk instrumentalmusik | Lav energi (0.17), høj acousticness (0.86) og instrumentalness (0.78) |
| 5 | Taledomineret lyd | Høj speechiness (0.85) og acousticness (0.75) |
| 6 | Energisk instrumentalmusik | Høj instrumentalness (0.80) og energi (0.74) |

Gruppernes navne er vores fortolkninger af gennemsnittene, ikke faste musikgenrer eller labels fra K-Means. Cluster-ID'erne i modellen med syv grupper kan ikke direkte sammenlignes med ID'erne i den tidligere model med fem grupper. De nye grupper giver mulighed for en mere nuanceret inddeling, men anbefalingernes kvalitet skal stadig undersøges særskilt.
