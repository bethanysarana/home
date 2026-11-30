# Generates src/data/research.json for The Research page.
# Every sentence is copied exactly from its source; this script only selects.
# Sources: WordPress export (post 90) and Report 4 (not in this repo).
# Usage: python3 -I scripts/make_research.py <wordpress.xml> <report4.md> <out.json>
import html, json, re, sys
xml, rep_path, out = sys.argv[1:4]

x = open(xml, encoding='utf-8').read()
post = next(c for c in re.findall(r'<content:encoded><!\[CDATA\[(.*?)\]\]></content:encoded>', x, re.S)
            if 'How I make sense of it all' in c)
t = re.sub(r'<script.*?</script>', '', post, flags=re.S)
t = re.sub(r'<style.*?</style>', '', t, flags=re.S)
t = re.sub(r'<(br|/p|/h\d|/li|/div|/summary|/span)[^>]*>', '\n', t)
t = html.unescape(re.sub(r'<[^>]+>', '', t))
wp = [l.strip() for l in t.split('\n') if l.strip()]

def after(marker, n):
    i = wp.index(marker)
    return wp[i + 1:i + 1 + n]

def between(start, end):
    i = wp.index(start); j = wp.index(end, i)
    return wp[i + 1:j]

steps = json.loads('{' + re.search(r'var stepData = \{(.*?)\};', post, re.S).group(1) + '}')
step_out = []
for k in sorted(steps, key=int):
    m = re.match(r'<strong>(.*?)</strong><br>(.*)$', steps[k], re.S)
    step_out.append({'n': int(k), 'title': html.unescape(m.group(1)), 'text': html.unescape(m.group(2))})
pos = re.findall(r'class="process-pulse-btn" data-step="(\d)"[^>]*style="top: ([\d.]+)%; left: ([\d.]+)%;"', post)
for n, top, left in pos:
    step_out[int(n) - 1].update(top=float(top), left=float(left))

rep = open(rep_path, encoding='utf-8').read().split('\n')
def section(title):
    s = next(i for i, l in enumerate(rep) if re.match(r'^#+ ' + re.escape(title) + r'\s*$', l))
    lines = []
    for l in rep[s + 1:]:
        if l.startswith('#'): break
        lines.append(l)
    return lines
def paras(title):
    return [re.sub(r'^\*(.*)\*$', r'\1', l.strip()) for l in section(title)
            if l.strip() and not l.startswith('|') and not l.startswith('- ') and not l.startswith('**')]

analysis = section('Data analysis')
table = [[c.strip().strip('*') for c in l.strip().strip('|').split('|')] for l in analysis if l.startswith('|')]
table = [r for r in table if not set(''.join(r)) <= set('-: ')]
limits = paras('4.7 Strengths, limitations, and what a visual gallery is actually made of')

data = {
  'background': paras('Project background'),
  'objectives': [l[2:].strip() for l in section('Objectives') if l.startswith('- ')],
  'groups': {
    'phase1': 'Phase 1: Complete',   # Bethany, 30 Nov 2026 (WordPress: 'Phase 1: In progress')
    'travellers': after('Travellers', 3),
    'phase2': 'Phase 2: Upcoming comparative enquiry',
    'locals': after('Locals', 4),
    'between': after('People in between', 3),
    'note': next(l for l in wp if l.startswith('Every conversation so far has been with a traveller')),
  },
  'demographicsHeading': next(l for l in wp if l.startswith('Demographics from all')),
  'conversation': {
    'intro': between('How a conversation works', 'Some questions I keep coming back to:'),
    'questionsLead': 'Some questions I kept coming back to:',   # past tense, Bethany 30 Nov 2026
    'questions': [{'label': a, 'text': b} for a, b in zip(*[iter(between('Some questions I keep coming back to:', 'How I make sense of it all'))] * 2)],
    'participation': paras('Participation'),
    'interviews': paras('Interviews'),
  },
  'process': {
    'intro': wp[wp.index(next(l for l in wp if l.startswith('There is a method'))):][:3],
    'steps': step_out,
  },
  'analysis': {
    'paragraphs': paras('Data analysis'),
    'table': {'head': table[0], 'rows': table[1:]},
  },
  'position': paras('4.4 The researcher, the setting, and a planned test of both'),
  'limitations': {
    'noteOnMe': between('A note on me', "A note on who I've spoken to (and who I haven't yet)"),
    'report': {'proximity': limits[2], 'sample': limits[3], 'coverage': limits[4],
               'quotes': limits[5], 'gallery': limits[1]},
    'organising': between("How I'm starting to organise what I'm hearing", 'Where will this go?'),
  },
}
# Past tense for the completed traveller conversations (Bethany, 26 Nov 2026).
# Report 4's "Interviews" text was written as a plan; only the verbs change.
TENSE = [
 ('It will use informal', 'It used informal'),
 ('Prospective participants will be invited', 'Prospective participants were invited'),
 ('which may take place over coffee', 'which took place over coffee'),
 ('Conversations will be immersive, and follow an', 'Conversations were immersive, and followed an'),
 ('structure that broadly encompasses the', 'structure that broadly encompassed the'),
 ('Conversation audio will be recorded with consent.', 'Conversation audio was recorded with consent.'),
 ('Insights and reflections will be documented', 'Insights and reflections were documented'),
]
joined = '\n'.join(data['conversation']['interviews'])
for old, new in TENSE:
    assert old in joined, old
    joined = joined.replace(old, new)
data['conversation']['interviews'] = joined.split('\n')

# Past tense and first person throughout (Bethany, 30 Nov 2026). Exact substitutions only.
EDITS = [
 ('Conversations happen casually over coffee', 'Conversations happened casually over coffee'),
 ('They move through memories, places,', 'They moved through memories, places,'),
 ('conversation data goes through a rigorous', 'conversation data went through a rigorous'),
 ("I record each conversation, listen back for patterns, group similar ideas together, and slowly build shared themes across everyone I've spoken to.",
  'I recorded each conversation, listened back for patterns, grouped similar ideas together, and slowly built shared themes across everyone I spoke to.'),
 ('as more transcripts are analysed.', 'as more transcripts were analysed.'),
 ("I'm not a neutral outsider asking these questions. I live in this community too. Every conversation ends with a debrief, where I share a little of what I'm noticing across the project so far. This is partly because people are genuinely curious",
  "I wasn't a neutral outsider asking these questions. I lived in this community too. Every conversation ended with a debrief, where I shared a little of what I was noticing across the project. This was partly because people were genuinely curious"),
 ("That means the person I'm talking to isn't just a source of data. By the end of each conversation, they know a bit about the emerging picture too, and that is deliberate.",
  "That meant the person I was talking to wasn't just a source of data. By the end of each conversation, they knew a bit about the emerging picture too, and that was deliberate."),
 ("someone who's inside the thing she's describing, and who talks to her participants about it too. I'm not observing from a clean, silent distance.",
  "someone who was inside the thing she's describing, and who talked to her participants about it too. I wasn't observing from a clean, silent distance."),
 ("The honest shape of what I'm finding isn't neat categories. It's closer to one dominant pattern with real texture underneath it. The overwhelming majority of people so far (more than 9 in 10) land somewhere in the relational and emotional register when you ask them what home really is.",
  "The honest shape of what I found wasn't neat categories. It was closer to one dominant pattern with real texture underneath it. The overwhelming majority of people (more than 9 in 10) landed somewhere in the relational and emotional register when I asked them what home really is."),
 ("Underneath that, there's genuine variety in how people carry or rebuild that feeling while they're on the move.",
  "Underneath that, there was genuine variety in how people carried or rebuilt that feeling while they were on the move."),
 ("And then there's a small, powerful handful of stories where home isn't something to find or build anymore,",
  "And then there was a small, powerful handful of stories where home wasn't something to find or build anymore,"),
 ("So rather than sorting people into boxes, I'm holding onto one dominant pattern, the many different ways people enact it, and the exceptions that show what happens when it isn't available at all. That feels truer to what's actually in front of me than any tidy structure would.",
  "So rather than sorting people into boxes, I held onto one dominant pattern, the many different ways people enacted it, and the exceptions that showed what happens when it isn't available at all. That felt truer to what was actually in front of me than any tidy structure would."),
 ("where a code reflects the researcher's holistic reading", "where a code reflects my holistic reading"),
 ('Second, the researcher is an embedded member of the community', 'Second, I was an embedded member of the community'),
 ('in which the researcher shared emerging patterns', 'in which I shared emerging patterns'),
 ('Themes are defined by size, hierarchy, and description; the researcher decides.', 'Themes were defined by size, hierarchy, and description; I decided.'),
 ("while the researcher's own influence on the interaction is treated as", 'while my own influence on the interaction was treated as'),
 ('This project does not separate the person asking what home means from the person who has spent recent years dismantling her own fixed structures',
  'This project does not separate me, the person asking what home means, from the person who has spent recent years dismantling my own fixed structures'),
 ('when the person doing the asking is herself experimenting with its dissolution', 'when I, the person doing the asking, am experimenting with its dissolution'),
 ("which accounts ran against the researcher's own expectations, and whether any specific conversation revised her thinking",
  'which accounts ran against my own expectations, and whether any specific conversation revised my thinking'),
 ("The researcher's embeddedness within the community studied enabled", 'My embeddedness within the community studied enabled'),
 ('The same proximity means the researcher is not a neutral instrument: every conversation concludes with a structured debrief in which emerging patterns are shared',
  'The same proximity means I was not a neutral instrument: every conversation concluded with a structured debrief in which emerging patterns were shared'),
 ("filtered through the researcher's visual and aesthetic judgement", 'filtered through my visual and aesthetic judgement'),
]
raw = json.dumps(data, ensure_ascii=False)
for old, new in EDITS:
    old_j, new_j = json.dumps(old, ensure_ascii=False)[1:-1], json.dumps(new, ensure_ascii=False)[1:-1]
    assert old_j in raw, old
    raw = raw.replace(old_j, new_j)
data = json.loads(raw)

for check in ['travellers', 'locals', 'between']: assert data['groups'][check], check
assert len(data['process']['intro']) == 3 and len(step_out) == 7 and all('top' in s for s in step_out)
json.dump(data, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
