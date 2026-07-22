# pulls personal listening data from Spotify and saves it to data/raw/ as CSV

import time
import pandas as pd
from pathlib import Path
from spotify_auth import get_spotify_client

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)


def fetch_top_tracks(sp, time_ranges=("short_term", "medium_term", "long_term"), limit=50):
# top tracks for each time range
    rows = []
    for time_range in time_ranges:
        results = sp.current_user_top_tracks(limit=limit, time_range=time_range)
        for rank, item in enumerate(results["items"], start=1):
            rows.append({
                "time_range": time_range,
                "rank": rank,
                "track_id": item["id"],
                "track_name": item["name"],
                "artist_name": item["artists"][0]["name"],
                "artist_id": item["artists"][0]["id"],
                "album_name": item["album"]["name"],
                "release_date": item["album"].get("release_date"),
                "duration_ms": item["duration_ms"],
            })
    df = pd.DataFrame(rows)
    df.to_csv(RAW_DIR / "top_tracks.csv", index=False)
    return df


def fetch_top_artists(sp, time_ranges=("short_term", "medium_term", "long_term"), limit=50):
# top artists for each time range, including genre tags."""
    rows = []
    for time_range in time_ranges:
        results = sp.current_user_top_artists(limit=limit, time_range=time_range)
        for rank, item in enumerate(results["items"], start=1):
            rows.append({
                "time_range": time_range,
                "rank": rank,
                "artist_id": item["id"],
                "artist_name": item["name"],
                "genres": "|".join(item.get("genres", [])),
            })
    df = pd.DataFrame(rows)
    df.to_csv(RAW_DIR / "top_artists.csv", index=False)
    return df


def fetch_recently_played(sp, limit=50):
    """
    Most recent plays with timestamps (max 50 per call - Spotify's cap).
    Run this periodically over time and append if you want a longer history.
    """
    results = sp.current_user_recently_played(limit=limit)
    rows = []
    for item in results["items"]:
        track = item["track"]
        rows.append({
            "played_at": item["played_at"],
            "track_id": track["id"],
            "track_name": track["name"],
            "artist_name": track["artists"][0]["name"],
            "artist_id": track["artists"][0]["id"],
            "album_name": track["album"]["name"],
            "duration_ms": track["duration_ms"],
        })
    df = pd.DataFrame(rows)

    # append to existing history file 
    # runs build up 
    out_path = RAW_DIR / "recently_played.csv"
    if out_path.exists():
        existing = pd.read_csv(out_path)
        df = pd.concat([existing, df]).drop_duplicates(subset=["played_at", "track_id"])
    df.to_csv(out_path, index=False)
    return df


def fetch_saved_tracks(sp, limit=50):
# go through all saved tracks
    rows = []
    offset = 0
    while True:
        results = sp.current_user_saved_tracks(limit=limit, offset=offset)
        items = results["items"]
        if not items:
            break
        for item in items:
            track = item["track"]
            rows.append({
                "added_at": item["added_at"],
                "track_id": track["id"],
                "track_name": track["name"],
                "artist_name": track["artists"][0]["name"],
                "artist_id": track["artists"][0]["id"],
                "album_name": track["album"]["name"],
                "release_date": track["album"].get("release_date"),
                "duration_ms": track["duration_ms"],
            })
        offset += limit
        time.sleep(0.1)  # be polite to the API
        if len(items) < limit:
            break
    df = pd.DataFrame(rows)
    df.to_csv(RAW_DIR / "saved_tracks.csv", index=False)
    return df


def fetch_all(sp=None):
# fetch all data and save to CSV
    sp = sp or get_spotify_client()
    top_tracks = fetch_top_tracks(sp)
    top_artists = fetch_top_artists(sp)
    recent = fetch_recently_played(sp)
    saved = fetch_saved_tracks(sp)
    print(f"top_tracks:       {len(top_tracks)} rows -> data/raw/top_tracks.csv")
    print(f"top_artists:      {len(top_artists)} rows -> data/raw/top_artists.csv")
    print(f"recently_played:  {len(recent)} rows -> data/raw/recently_played.csv")
    print(f"saved_tracks:     {len(saved)} rows -> data/raw/saved_tracks.csv")
    return {
        "top_tracks": top_tracks,
        "top_artists": top_artists,
        "recently_played": recent,
        "saved_tracks": saved,
    }


if __name__ == "__main__":
    fetch_all()
