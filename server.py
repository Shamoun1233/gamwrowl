from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import feedparser

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add more company RSS feeds here
COMPANIES = {
    "Rockstar Games": "https://www.rockstargames.com/newswire/",
    "Ubisoft": "https://www.ubisoft.com/en-us/news/",
    "EA": "https://www.ea.com/en-gb/news/",
    "Epic Games": "https://store.epicgames.com/en-US/news/"
}

@app.get("/api/updates")
def get_update_links():
    update_links = []
    for company, rss_url in COMPANIES.items():
        feed = feedparser.parse(rss_url)
        for entry in feed.entries:
            update_links.append({
                "link": entry.link,
                "company": company
            })
    return update_links
