"""Project settings: Riot API key and routing values."""
import os

from dotenv import load_dotenv

# Read variables from the .env file into the environment.
load_dotenv()

# Riot API routing:
# - REGION: continent-level routing, used by account-v1 and match-v5
# - PLATFORM: game server, used by league-v4 (ranks)
REGION = "europe"
PLATFORM = "euw1"

def get_api_key() -> str:
    """Return the Riot API key, or stop with a clear message if it is missing."""
    key = os.getenv("RIOT_API_KEY", "").strip()
    if not key.startswith("RGAPI-") or "xxxx" in key:
        raise RuntimeError(
            "Missing or invalid RIOT_API_KEY. Copy .env.example to .env "
            "and paste your development key from developer.riotgames.com."
        )
    return key

if __name__ == "__main__":
    key = get_api_key()
    print(f"Key loaded: {key[:6]}...{key[-4:]}")
    print(f"Region: {REGION}, platform: {PLATFORM}")