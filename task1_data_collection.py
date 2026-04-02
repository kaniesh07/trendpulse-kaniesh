import requests
import json
import os
import time
from datetime import datetime

#Category keyword map
CATEGORIES = {
    "technology":    ["AI", "software", "tech", "code", "computer",
                      "data", "cloud", "API", "GPU", "LLM"],
    "worldnews":     ["war", "government", "country", "president",
                      "election", "climate", "attack", "global"],
    "sports":        ["NFL", "NBA", "FIFA", "sport", "game", "team",
                      "player", "league", "championship"],
    "science":       ["research", "study", "space", "physics", "biology",
                      "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game",
                      "book", "show", "award", "streaming"],
}

HEADERS        = {"User-Agent": "TrendPulse/1.0"}
MAX_PER_CAT    = 25          # up to 25 stories per category
TOP_N_IDS      = 500         # how many IDs to pull from HN

BASE_URL       = "https://hacker-news.firebaseio.com/v0"


#Helper-assigning category
def assign_category(title: str) -> str | None:
    title_lower = title.lower()
    for category, keywords in CATEGORIES.items():
        for kw in keywords:
            if kw.lower() in title_lower:
                return category
    return None


#Step 1: Fetch top 500 story IDs 
def fetch_top_ids() -> list[int]:
    url = f"{BASE_URL}/topstories.json"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        ids = resp.json()
        print(f"Fetched {len(ids[:TOP_N_IDS])} story IDs from HackerNews.")
        return ids[:TOP_N_IDS]
    except requests.RequestException as e:
        print(f"[ERROR] Could not fetch top story IDs: {e}")
        return []


#Step 2: Fetch a single story's details
def fetch_story(story_id: int) -> dict | None:
    url = f"{BASE_URL}/item/{story_id}.json"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as e:
        print(f"[WARNING] Failed to fetch story {story_id}: {e}")
        return None


#Step 3: Collect up to 25 posts per category 
def collect_posts(story_ids: list[int]) -> list[dict]:
    # Pre-bucket IDs by category (scan titles efficiently)
    category_buckets: dict[str, list[int]] = {cat: [] for cat in CATEGORIES}

    print("\nPre-fetching story titles for categorisation...")
    for story_id in story_ids:
        story = fetch_story(story_id)
        if not story or story.get("type") != "story":
            continue
        title = story.get("title", "")
        cat   = assign_category(title)
        if cat and len(category_buckets[cat]) < MAX_PER_CAT:
            category_buckets[cat].append(story)   # store the full object

        # Stop early if all categories are full
        if all(len(v) >= MAX_PER_CAT for v in category_buckets.values()):
            print("All categories full — stopping early.")
            break

    #Build final post list with sleep between categories
    all_posts      = []
    collected_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for category, stories in category_buckets.items():
        print(f"\n[{category.upper()}] Processing {len(stories)} stories...")
        for story in stories:
            post = {
                "post_id":      story.get("id"),
                "title":        story.get("title", ""),
                "subreddit":    category,                    # category label
                "score":        story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author":       story.get("by", ""),
                "collected_at": collected_time,
            }
            all_posts.append(post)

        time.sleep(2)   # ← one sleep per category, as required

    return all_posts


#Step 4: Save to data/trends_YYYYMMDD.json 
def save_posts(posts: list[dict]) -> str:
    os.makedirs("data", exist_ok=True)                       # create data/ if needed
    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(posts, f, indent=2, ensure_ascii=False)

    return filename


#Main 
def main():
    print("=== TrendPulse — Task 1: Data Collection ===\n")

    story_ids = fetch_top_ids()
    if not story_ids:
        print("No story IDs retrieved. Exiting.")
        return

    posts    = collect_posts(story_ids)
    filename = save_posts(posts)

    print(f"\nCollected {len(posts)} posts. Saved to {filename}")


if __name__ == "__main__":
    main()