import json, os, sys, time, urllib.request

URL = os.environ["DISCORD_WEBHOOK_URL"]
LIMIT = 2000  # Discord's max characters per message

def chunks(text):
    while len(text) > LIMIT:
        cut = text.rfind("\n", 1, LIMIT)
        if cut == -1:
            cut = LIMIT
        yield text[:cut]
        text = text[cut:].lstrip("\n")
    if text:
        yield text

def send(content):
    body = {
        "username": "Announcements",
        "content": content,
        "allowed_mentions": {"parse": []},  # blocks accidental @everyone
    }
    req = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "announcer/1.0"},
    )
    urllib.request.urlopen(req).close()
    time.sleep(1)  # stay under the rate limit

for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as f:
        for part in chunks(f.read().strip()):
            send(part)
