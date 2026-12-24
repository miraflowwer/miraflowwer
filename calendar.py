"""Lay GitHub's rolling contribution calendar over the pond scene."""
import datetime
import json
import pathlib
import sys

SCENE = pathlib.Path(__file__).parent / 'assets/calendar-scene.svg'
LEVELS = ['NONE', 'FIRST_QUARTILE', 'SECOND_QUARTILE', 'THIRD_QUARTILE', 'FOURTH_QUARTILE']
LEFT, TOP, STEP, SIZE = 38, 98, 19, 16
RIGHT = LEFT + 53*STEP - (STEP-SIZE)

calendar = json.load(sys.stdin)['data']['user']['contributionsCollection']['contributionCalendar']
heading = f"{calendar['totalContributions']:,} contributions in the last year"
tiles = [[(RIGHT - 142 + STEP*level, 47)] for level in range(len(LEVELS))]
months = []
for i, week in enumerate(calendar['weeks']):
    x = LEFT + i*STEP
    for day in week['contributionDays']:
        date = datetime.date.fromisoformat(day['date'])
        if date.day == 1 and x < 1010:
            months.append(f'<text x="{x}" y="{TOP - 11}">{date:%b}</text>')
        tiles[LEVELS.index(day['contributionLevel'])].append((x, TOP + (date.weekday()+1) % 7*STEP))

layer = [
    f'<g class="ink" font-size="16" font-weight="560"><text class="title" x="{LEFT}" y="60">{heading}</text>',
    f'<text x="{RIGHT - 150}" y="60" text-anchor="end">Less</text><text x="{RIGHT}" y="60" text-anchor="end">More</text>',
    *months, '</g>']
for level, places in enumerate(tiles):
    layer.append(f'<g class="l{level}">')
    layer += [f'<rect x="{x}" y="{y}" width="{SIZE}" height="{SIZE}" rx="3"/>' for x, y in places]
    layer.append('</g>')

scene = SCENE.read_text(encoding='utf-8')
scene = scene.replace('<defs>', f'<title>{heading}</title>\n<defs>', 1)
print(scene.replace('<!--days-->', '\n'.join(layer), 1), end='')
