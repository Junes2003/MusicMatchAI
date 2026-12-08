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

## 12 – Visualisering med PCA
Vi bruger Principal Component Analysis (PCA) til at reducere de ni standardiserede musikfeatures til to dimensioner med `PCA(n_components=2)`. Hvert punkt repræsenterer en sang, og farven viser dens cluster. PCA bruges kun til visualisering og ændrer ikke den trænede K-Means-model.

![Visualisering af de syv clusters med PCA](12-pca-visualisering.png)

De to hovedkomponenter forklarer tilsammen 47,99 % af variansen i de standardiserede data. Grafen viser både grupperinger og overlap mellem clusters. Da 52,01 % af variansen ikke er repræsenteret i grafen, kan visualiseringen ikke alene afgøre, hvor godt grupperne er adskilt i de ni oprindelige dimensioner.

## Konklusion på modellens evaluering (Issue #6)
Vi har evalueret K-Means med Elbow Method og Silhouette Score samt visualiseret resultatet med PCA. Elbow-kurven har ikke et entydigt knæk, men flader mere ud omkring syv clusters. To clusters opnår den højeste Silhouette Score (0.2595), mens syv clusters opnår 0.1923 mod 0.1734 for vores oprindelige model med fem clusters. Vi vælger syv clusters som et kompromis mellem adskillelse og en mere nuanceret inddeling af musikken.

Den relativt lave Silhouette Score indikerer, at grupperne ikke er tydeligt adskilt. PCA-visualiseringen viser også overlap, men bevarer kun 47,99 % af variansen. Sange kan derfor have lignende egenskaber på tværs af grupperne. Modellen tager ikke højde for individuelle brugeres musiksmag og bygger alene på de valgte musikfeatures. Vi kan ikke konkludere, at syv clusters giver bedre anbefalinger alene ud fra disse målinger. Anbefalingssystemets kvalitet skal undersøges særskilt i de næste issues.

## 13 – Implementering af musikanbefalingssystemet (Issue #7)
Funktionen `recommend_songs(track_name, artist, top_n=5)` søger efter en sang ud fra titel og kunstner uden forskel på store og små bogstaver. Hvis sangen ikke findes, returneres en besked. Hvis der findes flere udgivelser, vælges den med højest popularity.

Vi finder derefter sange i samme cluster som den valgte sang og beregner Cosine Similarity mellem deres standardiserede featurevektorer. Kandidaterne sorteres efter faldende lighed. Udgaver med samme titel og kunstner som den valgte sang fjernes, og gentagne sangtitler udelades efter normalisering med `str.strip().str.casefold()` og `drop_duplicates(subset=["normalized_title"])`. Funktionen returnerer som standard op til fem anbefalinger med titel, kunstner og similarity-score.

![Anbefalingsfunktionen](13-anbefalingsfunktion.png)

### Håndtering af dubletter
Under afprøvningen fandt vi 12 udgivelser af Feliz Cumpleaños Ferxxo af Feid med forskellige track_id. Derfor ændrede vi funktionen fra at kræve præcis ét match til automatisk at vælge den mest populære udgave. Vi fandt også, at It Wasn't Me optrådte to gange med forskellige kunstnerangivelser. Derfor fjernes gentagne titler efter sortering, så den kandidat med størst lighed beholdes. Begrænsningen er, at forskellige sange med samme titel også kan blive frasorteret, selvom normaliseringen nu håndterer forskelle på store og små bogstaver samt mellemrum i starten og slutningen af titlen. Brugeren kan endnu ikke selv vælge mellem forskellige udgivelser af samme sang.

## 14 – Resultat af musikanbefalinger
Vi afprøver funktionen med `recommend_songs("Feliz Cumpleaños Ferxxo", "Feid")`. Den valgte sang tilhører cluster 2. Resultatet viser fem forskellige sangtitler, sorteret efter faldende Cosine Similarity.

![Resultat af musikanbefalinger](14-anbefalingsresultat.png)

| Sang | Kunstner | Cosine Similarity |
| --- | --- | ---: |
| Rude Boy Dreams | The Skatalites | 0.989113 |
| It Wasn't Me | Shaggy;Rik Rok | 0.980159 |
| Elevated | Shubh | 0.979717 |
| Take It All | Kado | 0.971590 |
| LA PLAYA | Nil Moliner | 0.961886 |

Den oprindelige sang indgår ikke i resultatet, og der er ingen gentagne titler i denne test. De høje similarity-scorer viser stor retningsmæssig lighed mellem de standardiserede musikfeatures, men er ikke procentvise sandsynligheder for, at brugeren vil kunne lide sangene. Yderligere test med andre sange og ugyldigt input gennemføres i Issue #8.

## 15 – Test af musikanbefalingssystemet (Issue #8)
Vi afprøver funktionen med tre forskellige sange fra datasættet. Under den første test af Oblivion fandt vi to næsten identiske titler, Huysuz ve Tatlı Kadın og Huysuz Ve Tatlı Kadın. Vi forbedrede derfor dubletkontrollen ved at normalisere titlerne med `str.strip().str.casefold()` inden `drop_duplicates()`. Efter ændringen kørte vi alle tre tests igen.

![Test med tre forskellige sange](15-test-musikanbefalinger.png)

| Valgt sang | Kunstner | Antal anbefalinger | Højeste similarity | Laveste similarity | Resultat |
| --- | --- | ---: | ---: | ---: | --- |
| Feliz Cumpleaños Ferxxo | Feid | 5 | 0.989113 | 0.961886 | Bestået |
| Romaria - Remasterizado | Renato Teixeira | 5 | 0.979908 | 0.975532 | Bestået |
| Oblivion | Esteban Morgado | 5 | 0.962302 | 0.944633 | Bestået |

Alle tre tests returnerer fem forskellige titler i faldende rækkefølge efter similarity-score, uden den valgte sang. I test 3 beholdes Huysuz ve Tatlı Kadın af Zeki Müren, mens den gentagne titel erstattes af Deus Resolve. Dette viser, at den forbedrede dubletkontrol virker i det konkrete eksempel.

Testene viser, at funktionen returnerer anbefalinger med høj lighed i de valgte musikfeatures. Det er dog ikke i sig selv bevis for, at anbefalingerne matcher brugerens personlige smag.

## 16 – Test med ukendt sang
Vi tester `recommend_songs("Ukendt sang 123", "Ukendt kunstner")` for at kontrollere, at funktionen håndterer en sang, der ikke findes i datasættet.

![Test med ukendt sang](16-test-ukendt-sang.png)

| Forventet resultat | Faktisk resultat | Status |
| --- | --- | --- |
| Sangen blev ikke fundet. | Sangen blev ikke fundet. | Bestået |

Funktionen returnerer den forventede besked uden nedbrud i dette testtilfælde.

## Konklusion på test af anbefalingssystemet (Issue #8)
De tre kendte sange giver hver fem anbefalinger med forskellige titler, sorteret efter faldende Cosine Similarity. Testen med en ukendt sang giver den forventede fejlbesked. Testforløbet førte desuden til en forbedring af dubletkontrollen.

### Kvalitativ vurdering
Feids Feliz Cumpleaños Ferxxo får blandt andet anbefalet Rude Boy Dreams og It Wasn't Me, hvilket viser, at systemet kan finde musik med lignende featureprofiler på tværs af kunstnere. Renato Teixeiras Romaria - Remasterizado får blandt andet anbefalet A Viagem og Andante, Andante, mens Esteban Morgados Oblivion får anbefalet Huysuz ve Tatlı Kadın og Tetap Setia. Resultaterne viser variation på tværs af kunstnere og sprog, men en høj similarity-score er ikke nødvendigvis ensbetydende med samme genre, lydoplevelse eller personlig præference. Der er ikke dokumenteret en lyttetest eller brugerundersøgelse, så den kvalitative vurdering er foreløbig og baseret på de viste anbefalinger og deres featurelighed.

De fire konkrete funktionelle tests er bestået. Fremtidige forbedringer kan omfatte brugerfeedback, mere præcis identifikation af dubletter, valg mellem forskellige udgivelser og søgning med delvise sangtitler. Den seneste notebook er gemt på GitHub, og en samlet kørsel er bekræftet af Junes. Gennemgang af den anden projektdeltager udestår.

## 17 – Streamlit-webapplikation: Forside (Issue #10)
Vi har udviklet en webbaseret demonstration af MusicMatchAI med Streamlit, så brugeren kan anvende anbefalingssystemet uden at skrive Python-kode. På forsiden uploades projektets Spotify Tracks CSV-fil via sidebaren. Applikationen anvender ni musikfeatures og syv clusters.

![Streamlit-forside](17-streamlit-forside.png)

## 18 – Valg af sang
Efter upload viser applikationen, at 89.740 unikke tracks og syv clusters er klar. Brugeren vælger en sang og kunstner fra dropdown-menuen og trykker på Find recommendations. I eksemplet vælges Comedy af Gen Hoshino.

![Valg af sang i Streamlit](18-streamlit-sangvalg.png)

## 19 – Visning af musikanbefalinger
Applikationen viser fem anbefalinger med sangtitel, kunstner og afrundet audio-feature similarity. Dermed præsenteres resultatet af anbefalingssystemet i en brugervenlig grænseflade.

![Musikanbefalinger i Streamlit](19-streamlit-anbefalinger.png)

| Anbefaling | Kunstner | Vist similarity |
| --- | --- | ---: |
| Skylight | Gramatik | 95 % |
| Look For The Good (Single Version) | Jason Mraz | 93 % |
| That Certain Female | Charlie Feathers | 93 % |
| Monde de fous | Danakil | 93 % |
| Blink 182 | Trille | 93 % |

Procentvisningen er en afrundet visning af lighedsscoren, ikke en sandsynlighed for, at brugeren vil kunne lide sangen. Screenshots dokumenterer det fungerende lokale brugerflow fra upload til anbefalinger. Applikationen er efterfølgende publiceret på [Streamlit Community Cloud](https://musicmatchai.streamlit.app/), og det normale onlineflow er bekræftet af Junes. Kontrasten i sidebaren kan forbedres.


## 20 – Fejlhåndtering ved ugyldig CSV (Issue #10)
Vi uploader en CSV-fil, der mangler de nødvendige kolonner. Applikationen afviser datasættet og viser beskeden `This dataset can’t be used: Missing required columns:` efterfulgt af de manglende kolonner, herunder track_id, popularity og de ni musikfeatures.

![Fejlhåndtering ved ugyldig CSV](20-streamlit-fejlhaandtering.png)

| Forventet resultat | Faktisk resultat | Status |
| --- | --- | --- |
| Ugyldig CSV afvises med en forståelig fejlbesked | Manglende kolonner vises i en fejlbesked | Bestået |

Testen dokumenterer validering af datasættets struktur. En tidligere test viste også afvisning af en .exe-fil, men screenshot 20 er nu erstattet med dokumentation af CSV-testen.
