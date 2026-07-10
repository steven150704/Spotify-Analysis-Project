# Spotify Listening Analysis

Exploratory analysis of my own Spotify listening data — top tracks/artists,
genre distribution, listening patterns by time of day, and how my library's
taste has evolved.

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
   - `notebooks/01_data_collection.ipynb` — authenticates and pulls your data
     into `data/raw/`
   - `notebooks/02_exploratory_analysis.ipynb` — the actual analysis

First run of the collection notebook opens a browser window for Spotify
login/consent. After that, the token is cached locally (`.cache`, gitignored)
until it expires.






## Stack

Python, Spotipy, pandas, matplotlib/seaborn, Jupyter.