"""Data preparation and song recommendations matching MusicMatchAI.ipynb."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler

FEATURES = [
    "danceability",
    "energy",
    "loudness",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
    "tempo",
]
REQUIRED_COLUMNS = ["track_id", "track_name", "artists", "popularity", *FEATURES]


class DatasetError(ValueError):
    """Raised when an uploaded dataset cannot be used by the recommender."""


@dataclass
class SongRecommender:
    """Fit the notebook's seven-cluster K-Means model and recommend by cosine similarity."""

    n_clusters: int = 7

    def fit(self, data: pd.DataFrame) -> "SongRecommender":
        missing_columns = [column for column in REQUIRED_COLUMNS if column not in data.columns]
        if missing_columns:
            raise DatasetError("Missing required columns: " + ", ".join(missing_columns))

        cleaned = data.drop(columns=["Unnamed: 0"], errors="ignore").copy()
        cleaned = cleaned.dropna().drop_duplicates(subset=["track_id"]).reset_index(drop=True)
        if cleaned.empty:
            raise DatasetError("No songs remain after removing missing values and duplicate track IDs.")

        try:
            cleaned[FEATURES] = cleaned[FEATURES].apply(pd.to_numeric, errors="raise")
            cleaned["popularity"] = pd.to_numeric(cleaned["popularity"], errors="raise")
        except (TypeError, ValueError) as exc:
            raise DatasetError("Music features and popularity must contain numeric values.") from exc

        if len(cleaned) < self.n_clusters:
            raise DatasetError(f"At least {self.n_clusters} valid songs are required to train the model.")

        self.scaler = StandardScaler()
        self.scaled_features = self.scaler.fit_transform(cleaned[FEATURES])
        self.kmeans = KMeans(n_clusters=self.n_clusters, random_state=42, n_init=10)
        cleaned["cluster"] = self.kmeans.fit_predict(self.scaled_features)
        self.songs = cleaned
        return self

    @staticmethod
    def _normalized(series: pd.Series) -> pd.Series:
        return series.astype(str).str.strip().str.casefold()

    def song_options(self) -> list[tuple[str, str]]:
        """Return unique (title, artist) pairs for a song picker."""
        pairs = self.songs[["track_name", "artists"]].drop_duplicates()
        return [(str(row.track_name), str(row.artists)) for row in pairs.itertuples(index=False)]

    def recommend(self, track_name: str, artist: str, top_n: int = 5) -> pd.DataFrame:
        title_key = self._normalized(pd.Series([track_name])).iloc[0]
        artist_key = self._normalized(pd.Series([artist])).iloc[0]
        title_match = self._normalized(self.songs["track_name"]) == title_key
        artist_match = self._normalized(self.songs["artists"]) == artist_key
        matches = self.songs[title_match & artist_match]
        if matches.empty:
            raise LookupError("The selected song was not found in the dataset.")

        # Match the notebook: if a song/artist pair has variants, use its most popular row.
        source_index = matches["popularity"].idxmax()
        source = self.songs.loc[source_index]
        in_cluster = self.songs["cluster"].eq(source["cluster"]).to_numpy()
        candidates = self.songs.loc[in_cluster].copy()
        candidates["similarity"] = cosine_similarity(
            self.scaled_features[source_index : source_index + 1], self.scaled_features[in_cluster]
        )[0]

        # Preserve notebook behavior: exclude the selected title/artist, then keep one
        # recommendation per normalized title (the highest similarity wins).
        candidates = candidates[
            ~(
                (self._normalized(candidates["track_name"]) == title_key)
                & (self._normalized(candidates["artists"]) == artist_key)
            )
        ].sort_values("similarity", ascending=False)
        candidates["normalized_title"] = self._normalized(candidates["track_name"])
        candidates = candidates.drop_duplicates(subset=["normalized_title"])
        return candidates[["track_name", "artists", "similarity"]].head(top_n).reset_index(drop=True)
