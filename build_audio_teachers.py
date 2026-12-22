#!/usr/bin/env python3
"""Build docs/site/audio-teachers.json, the data behind the chapter Audio tab.

The Audio tab (site/extras.js) shows up to four "Teaching on this chapter"
rows that open on Blue Letter Bible, in this order:

    David Guzik, Raul Ries, J. Vernon McGee, Jon Courson, Chuck Smith

A teacher's row appears only where BLB actually has that teacher's audio for
the chapter. That coverage is recorded below, by hand, from BLB's own pages
(Dec 2026): every book page of every teacher was read, and a chapter counts as
covered only when a teaching's title or scripture link names it.

LINKS ONLY. BLB's per-chapter URLs are links to the Bible text, not to the
teaching, so each row links to the teacher's BLB book page for that book (the
deepest stable page that lists the teaching). Never link the MP3 files, never
play them in the site's own player, and never link Enduring Word, Thru the
Bible or Searchlight files directly: that needs permission Jeremy hasn't asked
for. Going through BLB pages keeps this inside BLB's published sharing policy.

To re-check a book: open the teacher's BLB book page (URL pattern below), list
the chapters its teachings name, and update MISSING / GUZIK_BOOKS.

    python3 build_audio_teachers.py          # writes docs/site/audio-teachers.json
    python3 build_audio_teachers.py --check  # exit 1 if the JSON is stale
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'docs' / 'site' / 'audio-teachers.json'
AV = 'https://www.blueletterbible.org/audio_video/'

# site slug, display name, chapters, BLB code (Ries & /kjv/ links), BLB alt code
# (McGee, Courson, Smith), SermonAudio code (USFM)
BOOKS = [
    ('genesis', 'Genesis', 50, 'gen', 'gen', 'GEN'), ('exodus', 'Exodus', 40, 'exo', 'exd', 'EXO'),
    ('leviticus', 'Leviticus', 27, 'lev', 'lev', 'LEV'), ('numbers', 'Numbers', 36, 'num', 'num', 'NUM'),
    ('deuteronomy', 'Deuteronomy', 34, 'deu', 'deu', 'DEU'), ('joshua', 'Joshua', 24, 'jos', 'jos', 'JOS'),
    ('judges', 'Judges', 21, 'jdg', 'jdg', 'JDG'), ('ruth', 'Ruth', 4, 'rth', 'rth', 'RUT'),
    ('1samuel', '1 Samuel', 31, '1sa', '1sa', '1SA'), ('2samuel', '2 Samuel', 24, '2sa', '2sa', '2SA'),
    ('1kings', '1 Kings', 22, '1ki', '1ki', '1KI'), ('2kings', '2 Kings', 25, '2ki', '2ki', '2KI'),
    ('1chronicles', '1 Chronicles', 29, '1ch', '1ch', '1CH'), ('2chronicles', '2 Chronicles', 36, '2ch', '2ch', '2CH'),
    ('ezra', 'Ezra', 10, 'ezr', 'ezr', 'EZR'), ('nehemiah', 'Nehemiah', 13, 'neh', 'neh', 'NEH'),
    ('esther', 'Esther', 10, 'est', 'est', 'EST'), ('job', 'Job', 42, 'job', 'job', 'JOB'),
    ('psalms', 'Psalms', 150, 'psa', 'psa', 'PSA'), ('proverbs', 'Proverbs', 31, 'pro', 'pro', 'PRO'),
    ('ecclesiastes', 'Ecclesiastes', 12, 'ecc', 'ecc', 'ECC'), ('songofsolomon', 'Song of Solomon', 8, 'sng', 'sgs', 'SNG'),
    ('isaiah', 'Isaiah', 66, 'isa', 'isa', 'ISA'), ('jeremiah', 'Jeremiah', 52, 'jer', 'jer', 'JER'),
    ('lamentations', 'Lamentations', 5, 'lam', 'lam', 'LAM'), ('ezekiel', 'Ezekiel', 48, 'eze', 'eze', 'EZK'),
    ('daniel', 'Daniel', 12, 'dan', 'dan', 'DAN'), ('hosea', 'Hosea', 14, 'hos', 'hsa', 'HOS'),
    ('joel', 'Joel', 3, 'joe', 'joe', 'JOL'), ('amos', 'Amos', 9, 'amo', 'amo', 'AMO'),
    ('obadiah', 'Obadiah', 1, 'oba', 'oba', 'OBA'), ('jonah', 'Jonah', 4, 'jon', 'jon', 'JON'),
    ('micah', 'Micah', 7, 'mic', 'mic', 'MIC'), ('nahum', 'Nahum', 3, 'nah', 'nah', 'NAM'),
    ('habakkuk', 'Habakkuk', 3, 'hab', 'hab', 'HAB'), ('zephaniah', 'Zephaniah', 3, 'zep', 'zep', 'ZEP'),
    ('haggai', 'Haggai', 2, 'hag', 'hag', 'HAG'), ('zechariah', 'Zechariah', 14, 'zec', 'zec', 'ZEC'),
    ('malachi', 'Malachi', 4, 'mal', 'mal', 'MAL'), ('matthew', 'Matthew', 28, 'mat', 'mat', 'MAT'),
    ('mark', 'Mark', 16, 'mar', 'mar', 'MRK'), ('luke', 'Luke', 24, 'luk', 'luk', 'LUK'),
    ('john', 'John', 21, 'jhn', 'jhn', 'JHN'), ('acts', 'Acts', 28, 'act', 'act', 'ACT'),
    ('romans', 'Romans', 16, 'rom', 'rom', 'ROM'), ('1corinthians', '1 Corinthians', 16, '1co', '1cr', '1CO'),
    ('2corinthians', '2 Corinthians', 13, '2co', '2cr', '2CO'), ('galatians', 'Galatians', 6, 'gal', 'gal', 'GAL'),
    ('ephesians', 'Ephesians', 6, 'eph', 'eph', 'EPH'), ('philippians', 'Philippians', 4, 'phl', 'phl', 'PHP'),
    ('colossians', 'Colossians', 4, 'col', 'col', 'COL'), ('1thessalonians', '1 Thessalonians', 5, '1th', '1th', '1TH'),
    ('2thessalonians', '2 Thessalonians', 3, '2th', '2th', '2TH'), ('1timothy', '1 Timothy', 6, '1ti', '1ti', '1TI'),
    ('2timothy', '2 Timothy', 4, '2ti', '2ti', '2TI'), ('titus', 'Titus', 3, 'tit', 'tts', 'TIT'),
    ('philemon', 'Philemon', 1, 'phm', 'phm', 'PHM'), ('hebrews', 'Hebrews', 13, 'heb', 'hbr', 'HEB'),
    ('james', 'James', 5, 'jas', 'jam', 'JAS'), ('1peter', '1 Peter', 5, '1pe', '1pe', '1PE'),
    ('2peter', '2 Peter', 3, '2pe', '2pe', '2PE'), ('1john', '1 John', 5, '1jo', '1jo', '1JN'),
    ('2john', '2 John', 1, '2jo', '2jo', '2JN'), ('3john', '3 John', 1, '3jo', '3jo', '3JN'),
    ('jude', 'Jude', 1, 'jde', 'jud', 'JUD'), ('revelation', 'Revelation', 22, 'rev', 'rev', 'REV'),
]


def file_name(name):
    return name.lower().replace(' ', '-')


# David Guzik's BLB audio covers only these books, and every chapter of each.
GUZIK_BOOKS = {
    '1samuel': '1sa/1-samuel.cfm', 'isaiah': 'isa/isaiah.cfm',
    '1corinthians': '1cr/1-corinthians.cfm', '2corinthians': '2cr/2-corinthians.cfm',
    'galatians': 'gal/galatians.cfm', '1john': '1jo/1-2-and-3-john.cfm',
    '2john': '1jo/1-2-and-3-john.cfm', '3john': '1jo/1-2-and-3-john.cfm',
    'jude': 'jud/jude.cfm', 'revelation': 'rev/revelation.cfm',
}
GUZIK_PSALM_116 = AV + 'guzik_david/misc/psalm-116.cfm'   # a single message, Psalm 116 only

# Chapters inside a covered book that a teacher's BLB page has no teaching for.
MISSING = {
    'ries': {'1chronicles': [18]},
    'mcgee': {},
    'courson': {
        'genesis': [36], 'leviticus': [12], 'numbers': [17, 25], 'judges': [11, 12],
        '1samuel': [17, 30, 31], '2samuel': [24], '2kings': [1], 'psalms': [33],
        'daniel': [4, 5, 10], 'micah': [7], 'zechariah': [4], 'matthew': [15], 'john': [16],
    },
    'smith': {'genesis': [46], '1chronicles': [18, 19], 'psalms': [116]},
}
# Whole books a teacher has no BLB page for.
NO_BOOK = {'courson': {'obadiah'}, 'smith': {'haggai'}}

TEACHERS = [
    ('guzik', 'David Guzik', 'Enduring Word'),
    ('ries', 'Raul Ries', 'Through the Bible · Calvary Chapel Golden Springs'),
    ('mcgee', 'J. Vernon McGee', 'Thru the Bible'),
    ('courson', 'Jon Courson', 'Searchlight'),
    ('smith', 'Chuck Smith', 'Verse by verse'),
    ('macarthur', 'John MacArthur', 'Grace to You'),
]

# John MacArthur preached verse by verse through the whole New Testament. His
# sermons are on SermonAudio under the broadcaster "johnmacarthur", listed by
# book (added Dec 2026 at Jeremy's request; New Testament only). Links only, the
# same rule as Blue Letter Bible.
SA_SOLO = 'https://www.sermonaudio.com/solo/johnmacarthur/sermons/scripture/'
SITE = {'macarthur': 'SermonAudio'}   # every other teacher: Blue Letter Bible


def book_url(teacher, slug, name, code, alt):
    f = file_name(name)
    if teacher == 'guzik':
        return AV + 'guzik_david/' + GUZIK_BOOKS[slug] if slug in GUZIK_BOOKS else None
    if slug in NO_BOOK.get(teacher, ()):
        return None
    if teacher == 'ries':
        return AV + f'ries_raul/{code}/{f}.cfm'
    if teacher == 'mcgee':
        return AV + f'mcgee_j_vernon/english/{alt}/{f}.cfm'
    if teacher == 'courson':
        if slug in ('2john', '3john'):
            return AV + 'courson_jon/2jo/2-john-and-3-john.cfm'
        return AV + f'courson_jon/{alt}/{f}.cfm'
    if teacher == 'smith':
        if slug == '3john':
            alt = '2jo'
        return AV + f'smith_chuck/5000/{alt}/verse-by-verse-study.cfm'


def build():
    books, teachers = {}, []
    slugs = [b[0] for b in BOOKS]
    nt = set(slugs[slugs.index('matthew'):])
    first = 0   # BLB numbers chapters across the whole Bible: Genesis 1 is 1, Psalm 1 is 479
    for slug, name, chapters, code, alt, sa in BOOKS:
        books[slug] = {'n': name, 'c': chapters, 'b': code, 'i': first, 's': sa}
        first += chapters
    for tid, name, series in TEACHERS:
        cover = {}
        for slug, bname, chapters, code, alt, sa in BOOKS:
            url = book_url(tid, slug, bname, code, alt)
            if tid == 'macarthur':
                url = SA_SOLO + sa.lower() + '/' if slug in nt else None
            if url:
                entry = {'u': url}
                if MISSING.get(tid, {}).get(slug):
                    entry['x'] = MISSING[tid][slug]
                cover[slug] = entry
        if tid == 'guzik':
            cover['psalms'] = {'u': GUZIK_PSALM_116, 'only': [116]}
        t = {'id': tid, 'name': name, 'series': series, 'books': cover}
        if tid in SITE:
            t['site'] = SITE[tid]
        teachers.append(t)
    return {'_note': 'Generated by build_audio_teachers.py. Edit that, not this.',
            'books': books, 'teachers': teachers}


def main():
    text = json.dumps(build(), ensure_ascii=False, separators=(',', ':')) + '\n'
    if '--check' in sys.argv:
        ok = OUT.exists() and OUT.read_text() == text
        print('audio-teachers.json is', 'up to date' if ok else 'STALE')
        sys.exit(0 if ok else 1)
    OUT.write_text(text)
    print(f'wrote {OUT.relative_to(ROOT)} ({len(text):,} bytes)')


if __name__ == '__main__':
    main()
