"""Add the Constitution's own parts that the consolidated text in PIS leaves out, and the constitutional acts it rests on.

What it writes (all from PIS, the Register of Regulations of the Republic of Slovenia, https://pisrs.si/api):
  ustava/1991/usta1/uvod.md              the Preamble, from the text as enacted (PIS "Osnovni"); the consolidated
                                         texts (NPB 1 to 12) omit it, though no constitutional act removed it.
  ustava/1991/usta1/koncne/<SOP>.md      the final provisions of each amending constitutional act, as PIS printed them
                                         after the Constitution until NPB 10 (2016); for UZ62a (2021) and UZ74a (2025),
                                         which PIS no longer prints there, the same note made from the act's own text.
  ustava/1991/usta1/notes.json           PIS's list of the acts the current consolidated text comprises, and its notice.
  ustava/1991/drug74/                    Temeljna ustavna listina o samostojnosti in neodvisnosti Republike Slovenije
                                         (Uradni list RS, št. 1/91-I), named in the Preamble.
  ustava/1991/ustz8/                     Ustavni zakon za izvedbo Ustave Republike Slovenije (UZIU, Uradni list RS,
                                         št. 33/91-I), as enacted and as amended by UZIU-A (Uradni list RS, št. 21/94).
Files use the layout of tools/build.py (read_version): uvod, naslov, one file per člen, podpis, koncne/<SOP>.

Run from the repository root (stdlib only; imports tools/build.py for the same parsing and date rules):
  python -X utf8 tools/constitution/append.py --check     fetch, write the files, compare each with the source
  python -X utf8 tools/constitution/append.py --commit    the same, then one commit per act, oldest first
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import build  # noqa: E402

API = 'https://pisrs.si/api'
H = {'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'}
U = 'ustava/1991/usta1'
AMENDING = ['1997-01-2341', '2000-01-3052', '2003-01-0899', '2004-01-3088', '2004-01-3090', '2004-01-3092',
            '2006-01-2951', '2013-01-1777', '2013-01-1779', '2016-01-3208', '2021-01-1970', '2025-01-3369']
ROMAN = re.compile(r'[IVX]+\.?')


def get(path):
    time.sleep(0.7)
    for n in range(4):
        try:
            req = urllib.request.Request(API + path, headers=H)
            return json.load(urllib.request.urlopen(req, timeout=120))['data']
        except Exception:
            if n == 3:
                raise
            time.sleep(5)


def act(sop):
    d = get('/rezultat/zbirka/sop/' + sop)
    e = d['evidencniPodatki']
    vs = {v['naziv']: v['id'] for v in d['besedilo']['npbVerzije']}
    return {'sop': sop, 'id': e['zunanjiID'], 'short': e.get('kratica') or '', 'title': build.clean(e['naslov']),
            'ul': e.get('ulStLeto'), 'adopted': e.get('sprejeto'), 'published': e.get('objavljeno'),
            'in_force': e.get('veljaOd'), 'versions': vs, 'url': f'https://pisrs.si/pregledPredpisa?id={e["zunanjiID"]}'}


def text(vid):
    return get(f'/rezultat/neuradno-precisceno-besedilo/{vid}')


def roman_units(elements):
    """Acts numbered I, II, ... (the Basic Constitutional Charter): uvod, naslov, one unit per part, podpis."""
    units, cur = {}, 'uvod'
    for x in elements:
        s, t = x['struktura'], build.clean(x['vsebina'] or '')
        if s == 'opozorilo' or not t:
            continue
        if s == 'naslov':
            units.setdefault('naslov', []).append(t)
            cur = None
            continue
        if s == 'clen' and ROMAN.fullmatch(t):
            cur = 'clen-' + t.rstrip('.')
            units[cur] = ['# ' + t]
            continue
        if s in ('podpisnik', 'evidencna_stevilka', 'kraj_datum_sprejetja'):
            cur = 'podpis'
        units.setdefault(cur or 'podpis', []).append(t)
    return {k: '\n\n'.join(v) + '\n' for k, v in units.items()}


def own_note(a, elements):
    """The note PIS printed after the Constitution for an amending act, made from the act: its parts after I."""
    units = roman_units(elements)
    tail = [v.replace('# ', '', 1) for k, v in units.items() if k.startswith('clen-') and k != 'clen-I']
    word = 'naslednjo končno določbo' if len(tail) == 1 else 'naslednje končne določbe'
    title = a['title'].replace(' (' + a['short'] + ')', '')
    return (f'{title} – {a["short"]} (Uradni list RS, št. {a["ul"]}) '
            f'vsebuje {word}:\n\n»' + '\n'.join(tail).rstrip('\n') + '«.\n')


def plan():
    """Every commit: (act, files {path: text}, source element texts, subject, source url)."""
    commits = []
    urs = act('1991-01-1409')
    osn = text(urs['versions']['Osnovni'])
    u = build.read_version(osn)
    commits.append((urs, {f'{U}/uvod.md': u['uvod']['text']}, osn,
                    'URS: Uvod (preamble of the text as enacted; the consolidated texts omit it)'))
    tul = act('1991-01-0004')
    tel = text(tul['versions']['Osnovni'])
    tu = roman_units(tel)
    files = {f'ustava/1991/drug74/{"uvod" if k == "uvod" else k}.md': v for k, v in tu.items()}
    files['ustava/1991/drug74/README.md'] = readme(tul, tu, 'Named in the Preamble of the Constitution (ustava/1991/usta1).')
    commits.append((tul, files, tel, 'Temeljna ustavna listina o samostojnosti in neodvisnosti Republike Slovenije'))
    uz = act('1991-01-1411')
    for name in ('Osnovni', 'NPB 1'):
        el = text(uz['versions'][name])
        vu = build.read_version(el)
        files = {f'ustava/1991/ustz8/{build.file_name(k)}': v['text'] for k, v in vu.items()}
        files['ustava/1991/ustz8/README.md'] = readme(uz, {k: 1 for k in vu}, 'Adopted with the Constitution (Article 174).')
        if name == 'Osnovni':
            commits.append((uz, files, el, 'UZIU: izvirno besedilo (Uradni list RS, št. 33/91-I)'))
        else:
            ua = act('1994-01-0895')
            commits.append((ua, files, el, f'UZIU: NPB 1 (Uradni list RS, št. {ua["ul"]} – {ua["short"]})', 'replace'))
    npb10 = text(build_npb(urs, 'NPB 10'))
    k10 = build.read_version(npb10)
    by_ul = {}
    for k, v in k10.items():
        if k.startswith('koncne/ul-47-13'):
            by_ul['2013-01-1777' if '148. člen' in v['text'] else '2013-01-1779'] = v['text']
        elif k.startswith('koncne/'):
            by_ul[k[7:]] = v['text']
    for sop in AMENDING:
        a = act(sop)
        if sop in by_ul:
            t, src = by_ul[sop], npb10
        else:
            src = text(a['versions']['Osnovni'])
            t = own_note(a, src)
        commits.append((a, {f'{U}/koncne/{sop}.md': t}, src,
                        f'URS: končne določbe {sop} (Uradni list RS, št. {a["ul"]} – {a["short"]})'))
    last = text(build_npb(urs, max(urs['versions'], key=build.npb_number)))
    notes = {'status': [], 'notes': [
        {'provision': 'Ustava (celota)', 'note': ' '.join(build.clean(x['vsebina']) for x in last
                                                         if x['struktura'] in ('odstavek', 'alinea') and x is not last[-1]
                                                         and (x['struktura'] == 'alinea' or 'obsega' in (x['vsebina'] or ''))),
         'source': urs['url']},
        {'provision': 'Ustava (celota)', 'note': next(build.clean(x['vsebina']) for x in last if x['struktura'] == 'opozorilo'),
         'source': urs['url']},
        {'provision': 'Uvod', 'note': 'The consolidated texts NPB 1 to 12 omit the Preamble; no constitutional act removed it. uvod.md holds it from the text as enacted (Uradni list RS, št. 33/91-I).',
         'source': urs['url']},
        {'provision': 'koncne/', 'note': 'Final provisions of the amending constitutional acts: PIS printed them after the Constitution until NPB 10; from NPB 11 it no longer does. koncne/<SOP>.md holds them.',
         'source': urs['url']}]}
    commits.append((None, {f'{U}/notes.json': json.dumps(notes, ensure_ascii=False, indent=1) + '\n'}, last,
                    'URS: notes.json (PIS list of the acts in the consolidated text, notice, Preamble and final provisions)'))
    return commits


def build_npb(a, name):
    return a['versions'][name]


def readme(a, units, why):
    rows = ''.join(f'- {k}\n' for k in units if k != 'README')
    return (f'# {a["title"]}\n\n{a["short"] or a["id"]} · Uradni list RS, št. {a["ul"]} · <{a["url"]}>\n\n'
            f'Adopted {a["adopted"]}, published {a["published"]}, in force {a["in_force"]}. {why} '
            f'Text from PIS (Register of Regulations of the Republic of Slovenia); reproduce with '
            f'tools/constitution/append.py.\n')


def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'[»«]|^#+ ', '', s, flags=re.M)).strip()


def check(files, src):
    hay = norm(' '.join(build.clean(x['vsebina'] or '') for x in src))
    ok = 0
    for p, t in files.items():
        if p.endswith(('README.md', 'notes.json')):
            continue
        paras = [norm(x) for x in t.split('\n\n') if norm(x)]
        if p.endswith(('2021-01-1970.md', '2025-01-3369.md')):
            paras = paras[1:]           # the introductory line is ours; the quoted provisions must be in the act
        ok += all(x.rstrip('.') in hay for x in paras)
    return ok, sum(1 for p in files if not p.endswith(('README.md', 'notes.json')))


def main():
    commits = plan()
    total = good = 0
    for c in commits:
        files, src = c[1], c[2]
        if len(c) > 4:      # a new version of the act: files no longer in it go
            folder = os.path.dirname(next(iter(files)))
            for root, _, names in os.walk(folder):
                for n in names:
                    p = os.path.join(root, n).replace('\\', '/')
                    if p not in files:
                        os.remove(p)
        if any(p.endswith('notes.json') for p in files):
            line = ('\nnotes.json: PIS notes (the acts the consolidated text comprises, its notice) and why uvod.md and '
                    'koncne/ are held; see tools/constitution/append.py.\n')
            with open(f'{U}/README.md', encoding='utf8') as fh:
                r = fh.read()
            if 'notes.json' not in r:
                files[f'{U}/README.md'] = r.rstrip('\n') + '\n' + line
        for p, t in files.items():
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'w', encoding='utf8', newline='\n') as fh:
                fh.write(t)
        g, n = check(files, src)
        good, total = good + g, total + n
        if '--commit' in sys.argv:
            commit(c)
    print(f'{good}/{total} match')


def commit(c):
    a, files, _, subject = c[:4]
    day = a['in_force'] if a else dt.date.today().isoformat()
    off = build.ljubljana_offset(dt.date.fromisoformat(day))
    folder = sorted({os.path.dirname(p) for p in files})
    msg = subject + '\n\n'
    if a:
        msg += (f'{a["title"]}\nAdopted: {a["adopted"]}\nPublished: {a["published"]} (Uradni list RS, št. {a["ul"]})\n'
                f'In-force: {day}\nSource: {a["url"]}\nKind: constitution\n')
        name, mail = f'Uradni list RS, št. {a["ul"]} ({a["short"] or a["id"]})', f'{a["id"].lower()}@pisrs.invalid'
    else:
        msg += f'In-force: {day}\nSource: https://pisrs.si/pregledPredpisa?id=USTA1\nKind: documentation\n'
        name, mail = 'PIS RS (neuradno prečiščeno besedilo)', 'pis@pisrs.invalid'
    env = dict(os.environ, GIT_AUTHOR_NAME=name, GIT_AUTHOR_EMAIL=mail,
               GIT_AUTHOR_DATE=f'{day}T12:00:00+0{off}:00',
               GIT_COMMITTER_DATE=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
    subprocess.check_call(['git', 'add', '-A', '--', *folder, 'tools/constitution'], env=env)
    subprocess.check_call(['git', '-c', 'user.name=Lexifina', '-c', 'user.email=slovenia-law@lexifina.com',
                           'commit', '-q', '-m', msg], env=env)
    time.sleep(1.1)


if __name__ == '__main__':
    main()
