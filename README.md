# MusicMatchAI

MusicMatchAI er et Machine Learning-eksamensprojekt, der anbefaler musik ud fra sangenes musikalske egenskaber ved hjælp af K-Means Clustering og Cosine Similarity.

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
- [Screenshots og forklaringer – 16 billeder](docs/screenshots/README.md)

## Projektstatus

Modellen og anbefalingsfunktionen er afprøvet i Colab. En samlet kørsel fra start til slut af den gemte GitHub-version og gennemgang med begge projektdeltagere skal fortsat bekræftes.

## Streamlit webapp

Start the interactive recommendation app locally:

1. Clone the repository and enter the project directory (or use your current checkout):

```bash
git clone https://github.com/Junes2003/MusicMatchAI.git
cd MusicMatchAI
```

2. Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

3. Download the Spotify Tracks Dataset described in [dataset documentation](docs/dataset.md), then start the app:

```bash
streamlit run app.py
```

Upload the CSV in the sidebar, search for a track, and select **Find recommendations**. The app removes missing rows and duplicate `track_id` values just like the notebook, trains K-Means with seven clusters, and ranks same-cluster songs by cosine similarity. It returns up to five distinct song titles. The dataset is not included in this repository.
