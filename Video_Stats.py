# Importing the necessary libraries
import requests
import json
import os
from dotenv import load_dotenv

# Path where the .env file will read the API key
load_dotenv(dotenv_path="./.env")

# Creating Variables
API_KEY = os.getenv("API_KEY")
CHANNEL_HANDLE = "MrBeast"


# Creating a function to get the playlist ID
def get_playlist_id():
    try:
        # Inputing the video URL
        url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"

        # Making the API request- Using the Get method
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad responses (4xx and 5xx)

        # Parsing the JSON response
        data = response.json()
        # print(json.dumps(data, indent=4))

        # Json Full Path- Splitting it into 2 steps
        ## data = ["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]- Original Path
        channel_items = data["items"][0]
        chanel_playlistId = channel_items["contentDetails"]["relatedPlaylists"][
            "uploads"
        ]
        print(chanel_playlistId)

        return chanel_playlistId

    except requests.exceptions.RequestException as e:
        raise e  # Re-raise the exception for the caller to handle


# excecuting the function
if __name__ == "__main__":
    get_playlist_id()
