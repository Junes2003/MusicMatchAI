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
Begge projektdeltagere kan hente CSV-filen fra Kaggle-linket ovenfor og uploade den til Google Colab. Selve CSV-filen uploades ikke til det offentlige repository, før licensvilkårene er verificeret. Licensen er endnu ikke bekræftet.
