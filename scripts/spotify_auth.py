# handles Spotify authentication and returns a Spotipy client
import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()


SCOPES = " ".join([
    "user-top-read",
    "user-read-recently-played",
    "user-library-read",
    "user-read-playback-state",
])


def get_spotify_client() -> spotipy.Spotify:
#returns a Spotipy client with the necessary scopes for fetching user data
    client_id = os.getenv("SPOTIPY_CLIENT_ID")
    client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
    redirect_uri = os.getenv("SPOTIPY_REDIRECT_URI")

    if not all([client_id, client_secret, redirect_uri]):
        raise EnvironmentError(
            "Missing Spotify credentials. Copy .env.example to .env and "
            "fill in your Client ID / Secret from "
            "https://developer.spotify.com/dashboard"
        )

    auth_manager = SpotifyOAuth(
        client_id=client_id,
        client_secret=client_secret,
        redirect_uri=redirect_uri,
        scope=SCOPES,
        cache_path=".cache",
    )

    return spotipy.Spotify(auth_manager=auth_manager)


if __name__ == "__main__":
    # run python scripts/spotify_auth.py to confirm auth works
    sp = get_spotify_client()
    me = sp.current_user()
    print(f"Authenticated as: {me['display_name']} ({me['id']})")
