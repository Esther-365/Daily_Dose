import requests
from winotify import Notification
import os
from dotenv import load_dotenv
import urllib.parse


load_dotenv()
limit = 1
url = 'https://api.api-ninjas.com/v1/facts'.format(limit)
api_key = os.getenv("API_KEY")
img_location = os.getenv("img_location")
ntfy_address = os.getenv("NTFY_ADDRESS")
response = requests.get(url, headers={"X-Api-Key": api_key}).json()
info = response[0]["fact"]

img_icon = img_location
toast = Notification(app_id = "Daily Fact",
                     title = "Daily Fact",
                     msg = info,
                     icon = img_icon
                    )

encoded_search = urllib.parse.quote(info)
learn_more_url = f"https://www.google.com/search?q={encoded_search}"

requests.post(ntfy_address,info)

toast.add_actions(label = "Learn More", launch = learn_more_url)
toast.show()
