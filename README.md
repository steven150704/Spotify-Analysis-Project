# Spotify Listening Analysis

Exploratory analysis of my own Spotify listening data. I look at how my library was
built over time, top tracks/artists, and listening patterns by time of day.


## What's in the analysis

**Library composition** — what's in my saved library, and how it came to be

- Library growth over time — added tracks per month, observing if growth is steady or in bunches
- New artist discovery — does growth of saved library size come from new artists or just more of ones I already had
- Artist concentration — how much of the library comes from a handful of favorites vs. how spread out it is
- Album vs. singles listener — do I save whole albums, just a couple of tracks
- Release date distribution — how old the music in my library skews
- Track duration by era — whether the songs I save have gotten longer or shorter across decades

**Listening behavior** — how I engage with music day to day

- Time-of-day / day-of-week patterns — when I listen most
- Repeat-listen behavior — how much of recent listening is the same tracks on loop vs. new plays
- Long-time favorites vs. new discoveries — comparing short-term and long-term top artists and tracks

## Findings

A few things this analysis surfaced about my own listening:

- **2,192 saved tracks** from **641 unique artists** (3.4 tracks/artist on
  average) — a fairly wide-spread library, with my top 10 artists making up
  only 18.6% of the total

![Most-saved artists in library](images/artist_concentration.png)

- **June 2023 was my biggest month** for adding tracks (160) and
  discovering new artists (59)

![Library growth over time](images/library_growth_over_time.png)

- **73.8% of albums in my library have just one saved track** — most of what
  I listen to isn't entire albums
- **Median release year: 2016** — despite long-time favorites like Led
  Zeppelin and Guns N' Roses, the library skews toward recent music overall,
  which makes sense given my age
- **36 long-time favorite artists** show up in both my short-term and
  long-term top artists, vs. 14 recent discoveries like Radiohead and Black
  Sabbath actively breaking into rotation
- Only **10.6% of recent plays were repeats** — I mostly move through new
  tracks rather than looping the same songs

![When I listen](images/time_distrobution.png)

*It would be interesting to compare this album-vs-singles split against
other listeners' libraries — is a ~74% singles rate typical, or unusually
high/low? Without access to aggregate Spotify data, that's outside what
this project can answer, but is a future direction*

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
   - `notebooks/Data_Collection.ipynb` — authenticates and pulls data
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
├── scripts/
│   ├── spotify_auth.py
│   └── data_fetch.py
├── data/
│   ├── raw/         # gitignored
│   └── processed/   # gitignored
├── requirements.txt
└── .env.example
```

## Resources

For more context on how the Spotify API authentication and data fetching works, check out these resources:

- [Spotify API OAuth - Automate Getting User Playlists (Complete Tutorial)](https://www.youtube.com/watch?v=olY_2MW4Eik) — walks through building a Python program to fetch user playlists using OAuth.
- [How to Use Spotify's API with Python (Tech With Tim)](https://www.youtube.com/watch?v=WAmEZBEeNmg) — covers getting an access token and writing a program to pull artist/track data.
- [Python Spotify API Tutorials (Playlist)](https://www.youtube.com/playlist?list=PL1TBkFFBtagorhLzvm5dCA1cOqJKxnWNz) — full series covering the API reference, authorization flows, and rate limits.
- [Official Spotify Web API Documentation](https://developer.spotify.com/documentation/web-api) — the source of truth for endpoints, scopes, and authentication flows.

## Stack

Python, Spotipy, pandas, matplotlib/seaborn, Jupyter.