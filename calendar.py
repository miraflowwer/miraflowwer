"""Render GitHub's rolling contribution calendar in the portfolio palette."""
import datetime
import json
import sys

calendar = json.load(sys.stdin)['data']['user']['contributionsCollection']['contributionCalendar']
levels = ['NONE', 'FIRST_QUARTILE', 'SECOND_QUARTILE', 'THIRD_QUARTILE', 'FOURTH_QUARTILE']
colors = ['#fff9e5', '#ffce49', '#fa873f', '#32727c', '#0c2731']
total = calendar['totalContributions']
print(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 300" fill="#0c2731" font-family="Arial,sans-serif">
<title>{total:,} contributions in the last year</title>
<linearGradient id="sky" x2="0" y2="1">
<stop stop-color="#94cddd"/><stop offset=".76" stop-color="#ffe3bd"/></linearGradient>
<rect width="1080" height="300" fill="url(#sky)"/>
<circle cx="917" cy="245" r="48" fill="#ff855b"/>
<path fill="#b2b7ac" d="M0 211l103 28 84-18 130 36 133-18 90 19 213-28 111 29 100-26 116-31v98H0Z"/>
<path fill="#547b83" d="M0 230l80 9 110 34 250-15 203 22 160-31 140 13 137-43v81H0Z"/>
<path d="M0 244l82 23 132 11 250 13 258-6 196-14 162-32v61H0Z"/>
<text x="37" y="42" font-family="Georgia,serif" font-size="29" font-style="italic">{total:,} contributions in the last year</text>
<text x="817" y="39" font-size="16">Less</text><text x="970" y="39" font-size="16">More</text>''')


def tile(x, y, level):
    print(f'<rect x="{x}" y="{y}" width="16" height="16" rx="3" fill="{colors[level]}"/>')


for i in range(5):
    tile(861 + 20*i, 25, i)
for i, week in enumerate(calendar['weeks']):
    x = 37 + i*19
    for day in week['contributionDays']:
        date = datetime.date.fromisoformat(day['date'])
        if date.day == 1 and x < 1010:
            print(f'<text x="{x}" y="75" font-size="16">{date:%b}</text>')
        tile(x, 87 + (date.weekday()+1)%7*19, levels.index(day['contributionLevel']))
print('</svg>')
