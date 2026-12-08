# MusicMatchAI

MusicMatchAI er et Machine Learning-eksamensprojekt, der anbefaler musik ud fra sangenes musikalske egenskaber ved hjælp af K-Means Clustering og Cosine Similarity.

## Prøv webapplikationen online

**[Åbn MusicMatchAI](https://musicmatchai.streamlit.app/)**

Webapplikationen er publiceret på Streamlit Community Cloud. Download [Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset), upload CSV-filen i sidebaren, vælg en sang og tryk på Find recommendations. Der kræves ingen lokal installation eller API-nøgle.

## Problem og formål

Formålet er at hjælpe brugeren med at finde lignende sange ved at vælge en sang og kunstner. Systemet finder kandidater i samme cluster og returnerer op til fem anbefalinger rangeret efter lighed.

## Kom godt i gang

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Junes2003/MusicMatchAI/blob/main/MusicMatchAI.ipynb)

1. Åbn den officielle notebook via knappen ovenfor.
2. Download CSV-filen fra [Spotify Tracks Dataset på Kaggle](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset).
3. Navngiv CSV-filen `dataset[1].csv`, så den matcher den nuværende notebook.
4. Vælg Runtime → Run all (eller kør cellerne i rækkefølge), og upload CSV-filen, når den første kodecelle beder om det.
5. Når modellen og anbefalingsfunktionen er kørt, kan du afprøve en sang, eksempelvis:

```python
recommend_songs("Feliz Cumpleaños Ferxxo", "Feid")
```

Notebooken anvender Python, Pandas, scikit-learn og Matplotlib i Google Colab. Der kræves ingen API-nøgle eller database. CSV-filen er ikke inkluderet i repositoryet; se [datasætdokumentationen](docs/dataset.md) for adgang og licensstatus.

## Machine Learning-forløb

| Trin | Metode og resultat |
| --- | --- |
| Problemformulering | Find musik med lignende egenskaber |
| Datasæt | Spotify Tracks Dataset, 114.000 rækker og 21 kolonner |
| Dataforberedelse | Fjern indekskolonne, manglende værdier og gentagne track_id; 89.740 sange tilbage |
| Features | Ni numeriske musikfeatures, standardiseret med StandardScaler |
| Modeltræning | Unsupervised Learning med K-Means; først fem, derefter syv clusters |
| Evaluering | Elbow Method, Silhouette Score og PCA |
| Anbefalinger | Cosine Similarity inden for samme cluster |
| Test | Tre kendte sange og én ukendt sang |

## Resultater og begrænsninger

Vi valgte syv clusters som et kompromis mellem en nuanceret gruppering og gruppernes adskillelse. Silhouette Score er 0.1923 for syv clusters mod 0.1734 for fem og 0.2595 for to. PCA med to komponenter forklarer 47,99 % af variansen.

De tre kendte tests returnerer hver fem forskellige sangtitler rangeret efter lighed. En ukendt sang giver beskeden "Sangen blev ikke fundet." Grupperne overlapper, og høj featurelighed dokumenterer ikke i sig selv brugerens musiksmag. Titelbaseret dubletkontrol kan også frasortere forskellige sange med samme titel. Der er ikke dokumenteret en lyttetest eller brugerundersøgelse.

## Dokumentation

- [Officiel notebook](MusicMatchAI.ipynb)
- [Problemformulering](docs/problemformulering.md)
- [Datasæt](docs/dataset.md)
- [Screenshots og forklaringer – 20 billeder](docs/screenshots/README.md)

## Projektstatus

Modellen og anbefalingsfunktionen er afprøvet i Colab. Den gemte GitHub-notebook er ifølge projektets afprøvning kørt fra start til slut. Streamlit-applikationen er testet lokalt og publiceret online; gennemgang med begge projektdeltagere og test af CSV-filer med forkert struktur mangler fortsat at blive bekræftet. Afvisning af en ikke-CSV-fil er dokumenteret i screenshot 20.

## Streamlit webapp

Start den interaktive webapplikation lokalt:

1. Klon repositoryet og åbn projektmappen (eller brug din eksisterende kopi):

```bash
git clone https://github.com/Junes2003/MusicMatchAI.git
cd MusicMatchAI
```

2. Opret et virtuelt miljø og installer bibliotekerne:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

3. Download Spotify Tracks Dataset som beskrevet i [datasætdokumentationen](docs/dataset.md), og start applikationen:

```bash
python -m streamlit run app.py
```

Upload CSV-filen i sidebaren, søg efter en sang, og vælg **Find recommendations**. Applikationen fjerner manglende værdier og gentagne `track_id`-værdier, træner K-Means med syv clusters og rangerer sange inden for samme cluster efter Cosine Similarity. Den returnerer op til fem forskellige sangtitler. Datasættet er ikke inkluderet i repositoryet.
