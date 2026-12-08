# Datasæt

Vi anvender [Spotify Tracks Dataset af Maharshi Pandya på Kaggle](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset).

Den undersøgte CSV-fil (`dataset.csv`) indeholder 114.000 rækker og 21 kolonner og fylder 20.118.244 bytes.

## Relevante features
- danceability
- energy
- tempo
- acousticness
- valence
- loudness
- speechiness
- instrumentalness
- liveness

Titel, kunstner og track_id bruges til at identificere sangene. Der er én manglende værdi i hver af kolonnerne artists, album_name og track_name. Disse håndteres under dataforberedelsen.

## Download og adgang
Begge projektdeltagere kan downloade ZIP-arkivet fra Kaggle-linket ovenfor, udpakke CSV-filen og uploade den til Google Colab eller Streamlit. Til den nuværende notebook navngives filen `dataset[1].csv`.

## Licens og kildeangivelse

Kontrolleret 8. december 2026:

- Udgiver: Maharshi Pandya.
- [Kaggle – Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset).
- [Hugging Face – udgiverens dataset card](https://huggingface.co/datasets/maharshipandya/spotify-tracks-dataset/blob/main/README.md).
- Hugging Face-versionen angiver `license: bsd` og nævner anbefalingssystemer som et anvendelsesformål. Den præcise BSD-variant og fulde licenstekst er ikke identificeret. Kaggle-versionens licensfelt kunne ikke verificeres ved opslaget.
- Udgiveren oplyser, at data er indsamlet og renset med Spotify Web API og Python. Licensangivelsen er ikke i sig selv en bekræftelse af alle rettigheder eller eventuelle tredjepartsvilkår.

Projektet krediterer udgiveren og inkluderer ikke CSV-filen i det offentlige repository. Brugeren henter selv datasættet fra kilden. Endelig kontrol af licensvilkårene for Kaggle-versionen udestår.
