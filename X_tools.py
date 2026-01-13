from dotenv import load_dotenv
import os
import tweepy
from State import info

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
ACCESS_TOKEN_SECRET = os.getenv("ACCESS_TOKEN_SECRET")
BEARER_TOKEN = os.getenv("BEARER_TOKEN")


# --- Authenticate ---
user_client = tweepy.Client(
        consumer_key=API_KEY,
        consumer_secret=API_SECRET,
        access_token=ACCESS_TOKEN,
        access_token_secret=ACCESS_TOKEN_SECRET
    )

def get_tweets(username):
    # --- Create a Tweepy Client ---
    client = tweepy.Client(bearer_token=BEARER_TOKEN)


    # First, get the user's ID by username
    user = client.get_user(username="elonmusk")
    user_id = user.data.id

    tweets = client.get_users_tweets(
        id=user_id,
        tweet_fields=["created_at", "public_metrics"],
        max_results=10
    )

    for t in tweets.data:
        print(f"{t.text[:100]}")


def post_tweet(state:info):

    # --- Post a tweet ---
    response = user_client.create_tweet(text=state["tweet"])
    print(f"Tweet posted! URL: https://twitter.com/user/status/")

