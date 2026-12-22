"""Checks the YouTube secrets without uploading anything: gets an access token and prints its scope."""
import json, os, urllib.request, sys
sys.path.insert(0, os.path.dirname(__file__))
import yt_upload
for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
    print(k, "set" if os.environ.get(k) else "MISSING")
tok = yt_upload.access_token()
with urllib.request.urlopen("https://oauth2.googleapis.com/tokeninfo?access_token=" + tok, timeout=30) as r:
    info = json.load(r)
print("YT_OK scope:", info.get("scope"), "expires_in:", info.get("expires_in"))
