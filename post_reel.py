import os
import time
import requests

IG_USER_ID = os.environ["IG_USER_ID"]
ACCESS_TOKEN = os.environ["IG_ACCESS_TOKEN"]

VIDEO_URL = "https://এখানে_আপনার_ভিডিওর_HTTPS_লিংক_বসাবেন.mp4"
CAPTION = "নতুন রিল আপডেট! #reels #instagram"

# ১. Media Container তৈরি করা
create_url = f"https://graph.facebook.com/v21.0/{IG_USER_ID}/media"
create_payload = {
    "media_type": "REELS",
    "video_url": VIDEO_URL,
    "caption": CAPTION,
    "share_to_feed": "true",
    "access_token": ACCESS_TOKEN,
}

res = requests.post(create_url, data=create_payload).json()
print("Create response:", res)

creation_id = res.get("id")
if not creation_id:
    raise RuntimeError("Media container তৈরি হয়নি। টোকেন বা VIDEO_URL চেক করুন।")

# ২. ভিডিও প্রসেস হওয়া পর্যন্ত অপেক্ষা করা
status_url = f"https://graph.facebook.com/v21.0/{creation_id}"
for _ in range(20):
    status_res = requests.get(
        status_url,
        params={"fields": "status_code", "access_token": ACCESS_TOKEN},
    ).json()
    status = status_res.get("status_code")
    print("Processing status:", status)
    if status == "FINISHED":
        break
    if status == "ERROR":
        raise RuntimeError(f"
