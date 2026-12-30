"""Creates the practice data for this project. Every row is invented.

Three problems are planted on purpose, because they happen on real websites:
  1. a few visitors click the same button many times
  2. bots send spam through the contact form
  3. the team sends test messages when something changes
"""
import csv
import random
from datetime import datetime, timedelta

random.seed(7)
SITES = [("flower-shop", 26), ("music-lessons", 20), ("book-shop", 34), ("yoga-studio", 17), ("pottery-studio", 9)]
CHANNELS = ["Google Search", "Direct", "Social", "Google Maps"]
KINDS = ["whatsapp", "email", "phone", "form"]
START = datetime(2026, 9, 1)
DAYS = 61  # September and October

clicks, inbox = [], []
visitor = 0


def add_click(day, site, person, channel, kind):
    when = START + timedelta(days=day, minutes=random.randint(480, 1320))
    clicks.append([when.strftime("%Y-%m-%d %H:%M"), site, person, channel, kind])


def add_message(day, site, kind, status):
    inbox.append([(START + timedelta(days=day)).strftime("%Y-%m-%d"), site, kind, status])


for site, per_week in SITES:
    for day in range(DAYS):
        for _ in range(per_week):
            if random.random() > 1 / 7:
                continue
            visitor += 1
            channel = random.choices(CHANNELS, [55, 20, 15, 10])[0]
            kind = random.choices(KINDS, [50, 15, 10, 25])[0]
            for _ in range(random.choices([1, 2, 3], [78, 16, 6])[0]):
                add_click(day, site, f"v{visitor:04d}", channel, kind)
            if random.random() < 0.62:
                add_message(day, site, kind, "real")

# Problem 1: two people click the same WhatsApp button again and again on one day
for clicks_made in (23, 18):
    visitor += 1
    for _ in range(clicks_made):
        add_click(51, "pottery-studio", f"v{visitor:04d}", "Social", "whatsapp")
add_message(51, "pottery-studio", "whatsapp", "real")

# Problem 2: a spam bot uses one contact form
for _ in range(88):
    day = random.randint(30, 50)
    visitor += 1
    add_click(day, "yoga-studio", f"v{visitor:04d}", "Direct", "form")
    add_message(day, "yoga-studio", "form", "spam")

# Problem 3: test messages after a website change
for _ in range(14):
    add_click(40, "book-shop", "v-team", "Direct", "form")
    add_message(40, "book-shop", "form", "test")

clicks.sort()
inbox.sort()
for name, header, rows in [
    ("clicks.csv", ["clicked_at", "site", "visitor_id", "channel", "contact_type"], clicks),
    ("inbox.csv", ["received_on", "site", "contact_type", "status"], inbox),
]:
    with open(f"data/{name}", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    print(name, len(rows), "rows")
