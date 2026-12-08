from __future__ import annotations

import pandas as pd
import streamlit as st
from html import escape

from model import DatasetError, SongRecommender

st.set_page_config(page_title="MusicMatch AI", page_icon="♫", layout="wide")
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
    .stApp { background: radial-gradient(ellipse at 75% -10%, #183b30 0%, #111713 38%, #0b0f0d 75%); color: #f4f7f4; }
    [data-testid="stSidebar"] { background: #101713; border-right: 1px solid #26342c; }
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    h1, h2, h3 { font-family: 'Space Grotesk', sans-serif !important; }
    .hero { padding: 3.2rem 0 1.4rem; }
    .eyebrow { color:#1ed760; font-size:.78rem; font-weight:700; letter-spacing:.18em; text-transform:uppercase; }
    .hero h1 { font-size: clamp(2.6rem, 6vw, 4.7rem); line-height:1.04; margin:.5rem 0 1rem; letter-spacing:-.055em; }
    .hero p { color:#aab8ae; font-size:1.05rem; max-width:620px; }
    .song-card { background:linear-gradient(135deg,#19251e,#121915); border:1px solid #304136; border-radius:18px; padding:1.2rem 1.4rem; margin:.8rem 0; }
    .rank { color:#1ed760; font-weight:700; font-size:.82rem; letter-spacing:.12em; }
    .song-title { color:#f5f8f5; font:600 1.15rem 'Space Grotesk',sans-serif; margin:.3rem 0; }
    .song-artist { color:#aab8ae; font-size:.94rem; }
    .similarity { color:#1ed760; font-size:.85rem; font-weight:600; }
    div.stButton > button[kind="primary"] { background:#1ed760; color:#071109; border:0; border-radius:999px; font-weight:700; padding:.7rem 1.5rem; }
    div.stButton > button[kind="primary"]:hover { background:#37e878; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## ♫ MusicMatch **AI**")
    st.caption("PERSONALIZED DISCOVERY")
    st.markdown("---")
    st.markdown("### Your music library")
    st.write("Upload the Spotify Tracks CSV to build your recommendation engine.")
    uploaded = st.file_uploader("Choose a CSV file", type=["csv"], label_visibility="collapsed")
    st.caption("Your file is processed in this session and is not included in the repository.")

st.markdown(
    '<div class="hero"><div class="eyebrow">A new track is one match away</div>'
    '<h1>Find your next<br><span style="color:#1ed760">favorite song.</span></h1>'
    '<p>Pick a track you love. We’ll find five songs with a similar sound, using the musical features in your dataset.</p></div>',
    unsafe_allow_html=True,
)

if uploaded is None:
    st.info("Upload your Spotify Tracks CSV from the sidebar to get started.")
    st.markdown("**Works with the project dataset** · 9 audio features · 7 music clusters")
    st.stop()

@st.cache_data(show_spinner=False)
def load_csv(file_bytes: bytes) -> pd.DataFrame:
    return pd.read_csv(pd.io.common.BytesIO(file_bytes))

try:
    with st.spinner("Preparing tracks and training the recommendation model…"):
        raw_data = load_csv(uploaded.getvalue())
        recommender = SongRecommender().fit(raw_data)
except (pd.errors.ParserError, UnicodeDecodeError, OSError) as exc:
    st.error(f"We couldn’t read that CSV file: {exc}")
    st.stop()
except DatasetError as exc:
    st.error(f"This dataset can’t be used: {exc}")
    st.stop()
except Exception as exc:
    st.error(f"The model could not be prepared: {exc}")
    st.stop()

st.success(f"Ready · {len(recommender.songs):,} unique tracks · 7 clusters")
options = recommender.song_options()
labels = {f"{title} — {artist}": (title, artist) for title, artist in options}
label = st.selectbox("Choose a song", list(labels), placeholder="Search for a song or artist…")
if st.button("Find recommendations", type="primary"):
    title, artist = labels[label]
    try:
        recommendations = recommender.recommend(title, artist, top_n=5)
        if recommendations.empty:
            st.warning("No similar tracks were found in this song’s cluster. Try another song.")
        else:
            st.markdown("### Made for your next listening session")
            st.caption(f"Because you picked **{title}** by **{artist}**")
            for index, row in recommendations.iterrows():
                st.markdown(
                    f'<div class="song-card"><div class="rank">MATCH {index + 1:02d}</div>'
                    f'<div class="song-title">{escape(str(row.track_name))}</div>'
                    f'<div class="song-artist">{escape(str(row.artists))}</div>'
                    f'<div class="similarity">{row.similarity:.0%} audio-feature similarity</div></div>',
                    unsafe_allow_html=True,
                )
    except LookupError as exc:
        st.warning(str(exc))
    except Exception as exc:
        st.error(f"Recommendations could not be generated: {exc}")
