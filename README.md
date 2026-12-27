# Spotify Listening Analysis

Exploratory analysis of my own Spotify listening data. I look at how my library was
built over time, top tracks/artists, and listening patterns by time of day.


## What's in the analysis

**Library composition** — what's in my saved library, and how it came to be

- Library growth over time — added tracks per month, observing if growth is steady or in bunches
- New-to-library artists — when artists first appear in the saved-track collection
- Artist concentration — how much of the library comes from a handful of favorites vs. how spread out it is
- Tracks saved per album — how many tracks I have saved from each artist/album combination
- Release date distribution — how old the music in my library skews
- Track duration by era — whether the songs I save have gotten longer or shorter across decades

**Listening behavior** — how I engage with music day to day

- Time-of-day / day-of-week patterns — when I listen most (timestamps shown in UTC)
- Repeat-listen behavior — how often the same Spotify track appears more than once in the collected recent-play history
- Short-term vs. long-term favorites — comparing artists and tracks in Spotify’s short-term and long-term top lists

## Findings

A few things this analysis surfaced about my own listening:

- **2,192 saved tracks** from **641 unique artists** (3.4 tracks/artist on
  average) — a fairly wide-spread library, with my top 10 artists making up
  only 18.6% of the total

![Most-saved artists in library](images/artist_concentration.png)

- **June 2023 was my biggest month** for adding tracks (160) and
  adding artists not previously represented in my saved library (59)

![Library growth over time](images/library_growth_over_time.png)

- **73.8% of artist/album combinations have just one saved track** — a rough indicator of single-track saving, not a definitive measure of whether I listened to an entire album
- **Median release year: 2016** — despite long-time favorites like Led
  Zeppelin and Guns N' Roses, the library skews toward recent music overall,
  which makes sense given my age
- The short-term and long-term top lists show both overlapping favorites and artists or tracks appearing only in the short-term rankings. These comparisons use Spotify IDs to distinguish artists and recordings reliably.
- Repeat listening is calculated using Spotify track IDs, so different recordings with the same title are not treated as the same track. Rerun the notebook against the local listening-history data before reporting a percentage.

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
3. Copy the example environment file and add your Spotify app credentials:
   ```bash
   cp .env.example .env
   ```
   Open `.env` and replace the placeholder values with your Client ID and Client Secret. Keep this file local; it is excluded from Git by `.gitignore`.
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