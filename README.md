# Spotify Listening Analysis

Exploratory analysis of my own Spotify listening data. I look at how my library was
built over time, top tracks/artists, and listening patterns by time of day.


## What's in the analysis

**Library composition** — what's in my saved library, and how it came to be

- Library growth over time — added tracks per month, observing if growth is steady or in buches
- New artist discovery — does growth of saved libary size come from new artists or just more of ones I already had
- Artist concentration — how much of the library comes from a handful of favorites vs. how spread out it is
- Album vs. singles listener — do I save whole albums, just a couple of tracks
- Release date distribution — how old the music in my library skews
- Track duration by era — whether the songs I save have gotten longer or shorter across decades

**Listening behavior** — how I engage with music day to day

- Time-of-day / day-of-week patterns — when I listen most
- Repeat-listen behavior — how much of recent listening is the same tracks on loop vs. new plays
- Long-time favorites vs. new discoveries — comparing short-term and long-term top artists and tracks


## Known Spotify API limitations

**Audio features:** Spotify deprecated the `audio-features` and 
`audio-analysis` endpoints for all apps created after
November 27, 2024. Since this is a new app, that data isn't accessible, so
the analysis sticks to catalog and behavioral data instead: timestamps,
release dates, durations, and time-range comparisons.

**Artist genres:** Spotify has also been stripping genre tags from
the `artists` endpoint since early 2025. This is undocumented and inconsistent,
with most artists returning none. Genre coverage on this account currently
sits at 0%, so genre-based analysis isn't included here at all rather than
shipping a chart that has nothing to show.

## Setup

1. Create a Spotify app at the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   and add `http://127.0.0.1:8888/callback` as a Redirect URL.
2. Clone this repo and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a .env file and fill in your Client ID / Secret:
   ```bash
   touch .env
   ```
   - within the .env file place the following:
   ```
   SPOTIPY_CLIENT_ID=your_client_id_here
   SPOTIPY_CLIENT_SECRET=your_client_secret_here
   SPOTIPY_REDIRECT_URI=http://127.0.0.1:8888/callback
   ```
4. Run the notebooks in order:
   - `notebooks/Data_Collection.ipynb` — to authenticates and pull data
     into `data/raw/`
   - `notebooks/Data_Analysis.ipynb` — analysis of the collected data

First run of the collection notebook opens a browser window for Spotify
login/consent. After that, the token is cached locally (`.cache`, gitignored)
until it expires.

## Notes on data collection

`recently_played` only returns your last 50 plays per API call. The
collection notebook appends new results to `data/raw/recently_played.csv`
rather than overwriting, so re-running it periodically (daily/weekly) builds
up a good sized time series.

## Project structure

```
├── notebooks/
│   ├── Data_Collection.ipynb
│   └── Data_Analysis.ipynb
├── src/
│   ├── spotify_auth.py
│   └── data_fetch.py
├── data/
│   ├── raw/         # gitignored
│   └── processed/   # gitignored
├── requirements.txt
└── .env.example
```

## Stack

Python, Spotipy, pandas, matplotlib/seaborn, Jupyter.