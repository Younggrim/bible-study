"""New Testament verses that quote the Old Testament, for the OT-quote pop-ups
(build_lookups.py).

Each line: NT verse = OT passage(s), separated by ";". Direct quotations only
(the ones introduced as Scripture or quoted closely enough that the wording is
recognizable), not every echo or allusion. Compiled with AI help from the standard
lists of OT quotations in the NT, then checked by build_lookups.py, which
compares the wording of each pair in the BSB and reports any pair that shares
too few words to be a real quotation.

The card shows the OT text (BSB, public domain) and links to that chapter.
"""
import re

RAW = """
Matthew 1:23 = Isaiah 7:14
Matthew 2:6 = Micah 5:2
Matthew 2:15 = Hosea 11:1
Matthew 2:18 = Jeremiah 31:15
Matthew 3:3 = Isaiah 40:3
Matthew 4:4 = Deuteronomy 8:3
Matthew 4:6 = Psalms 91:11-12
Matthew 4:7 = Deuteronomy 6:16
Matthew 4:10 = Deuteronomy 6:13
Matthew 4:15 = Isaiah 9:1-2
Matthew 4:16 = Isaiah 9:2
Matthew 5:21 = Exodus 20:13
Matthew 5:27 = Exodus 20:14
Matthew 5:31 = Deuteronomy 24:1
Matthew 5:33 = Leviticus 19:12
Matthew 5:38 = Exodus 21:24
Matthew 5:43 = Leviticus 19:18
Matthew 8:17 = Isaiah 53:4
Matthew 9:13 = Hosea 6:6
Matthew 10:35 = Micah 7:6
Matthew 11:10 = Malachi 3:1
Matthew 12:7 = Hosea 6:6
Matthew 12:18 = Isaiah 42:1-4
Matthew 13:14 = Isaiah 6:9-10
Matthew 13:15 = Isaiah 6:10
Matthew 13:35 = Psalms 78:2
Matthew 15:4 = Exodus 20:12; Exodus 21:17
Matthew 15:8 = Isaiah 29:13
Matthew 15:9 = Isaiah 29:13
Matthew 18:16 = Deuteronomy 19:15
Matthew 19:4 = Genesis 1:27
Matthew 19:5 = Genesis 2:24
Matthew 19:18 = Exodus 20:13-16
Matthew 19:19 = Exodus 20:12; Leviticus 19:18
Matthew 21:5 = Zechariah 9:9
Matthew 21:9 = Psalms 118:26
Matthew 21:13 = Isaiah 56:7; Jeremiah 7:11
Matthew 21:16 = Psalms 8:2
Matthew 21:42 = Psalms 118:22-23
Matthew 22:24 = Deuteronomy 25:5
Matthew 22:32 = Exodus 3:6
Matthew 22:37 = Deuteronomy 6:5
Matthew 22:39 = Leviticus 19:18
Matthew 22:44 = Psalms 110:1
Matthew 23:39 = Psalms 118:26
Matthew 24:15 = Daniel 9:27
Matthew 24:29 = Isaiah 13:10
Matthew 26:31 = Zechariah 13:7
Matthew 26:64 = Daniel 7:13; Psalms 110:1
Matthew 27:9 = Zechariah 11:12-13
Matthew 27:46 = Psalms 22:1
Mark 1:2 = Malachi 3:1
Mark 1:3 = Isaiah 40:3
Mark 4:12 = Isaiah 6:9-10
Mark 7:6 = Isaiah 29:13
Mark 7:10 = Exodus 20:12; Exodus 21:17
Mark 9:48 = Isaiah 66:24
Mark 10:6 = Genesis 1:27
Mark 10:7 = Genesis 2:24
Mark 10:19 = Exodus 20:12-16
Mark 11:9 = Psalms 118:26
Mark 11:17 = Isaiah 56:7; Jeremiah 7:11
Mark 12:10 = Psalms 118:22-23
Mark 12:19 = Deuteronomy 25:5
Mark 12:26 = Exodus 3:6
Mark 12:29 = Deuteronomy 6:4-5
Mark 12:31 = Leviticus 19:18
Mark 12:36 = Psalms 110:1
Mark 13:14 = Daniel 9:27
Mark 13:24 = Isaiah 13:10
Mark 14:27 = Zechariah 13:7
Mark 14:62 = Daniel 7:13; Psalms 110:1
Mark 15:34 = Psalms 22:1
Luke 2:23 = Exodus 13:2
Luke 2:24 = Leviticus 12:8
Luke 3:4 = Isaiah 40:3-5
Luke 4:4 = Deuteronomy 8:3
Luke 4:8 = Deuteronomy 6:13
Luke 4:10 = Psalms 91:11-12
Luke 4:12 = Deuteronomy 6:16
Luke 4:18 = Isaiah 61:1-2
Luke 7:27 = Malachi 3:1
Luke 8:10 = Isaiah 6:9
Luke 10:27 = Deuteronomy 6:5; Leviticus 19:18
Luke 13:35 = Psalms 118:26
Luke 18:20 = Exodus 20:12-16
Luke 19:38 = Psalms 118:26
Luke 19:46 = Isaiah 56:7; Jeremiah 7:11
Luke 20:17 = Psalms 118:22
Luke 20:28 = Deuteronomy 25:5
Luke 20:37 = Exodus 3:6
Luke 20:42 = Psalms 110:1
Luke 22:37 = Isaiah 53:12
Luke 23:30 = Hosea 10:8
Luke 23:46 = Psalms 31:5
John 1:23 = Isaiah 40:3
John 2:17 = Psalms 69:9
John 6:31 = Psalms 78:24
John 6:45 = Isaiah 54:13
John 10:34 = Psalms 82:6
John 12:13 = Psalms 118:26
John 12:15 = Zechariah 9:9
John 12:38 = Isaiah 53:1
John 12:40 = Isaiah 6:10
John 13:18 = Psalms 41:9
John 15:25 = Psalms 69:4
John 19:24 = Psalms 22:18
John 19:36 = Exodus 12:46
John 19:37 = Zechariah 12:10
Acts 1:20 = Psalms 69:25; Psalms 109:8
Acts 2:17 = Joel 2:28-32
Acts 2:25 = Psalms 16:8-11
Acts 2:34 = Psalms 110:1
Acts 3:22 = Deuteronomy 18:15
Acts 3:25 = Genesis 22:18
Acts 4:11 = Psalms 118:22
Acts 4:25 = Psalms 2:1-2
Acts 7:3 = Genesis 12:1
Acts 7:6 = Genesis 15:13-14
Acts 7:27 = Exodus 2:14
Acts 7:32 = Exodus 3:6
Acts 7:33 = Exodus 3:5
Acts 7:34 = Exodus 3:7-10
Acts 7:37 = Deuteronomy 18:15
Acts 7:40 = Exodus 32:1
Acts 7:42 = Amos 5:25-27
Acts 7:49 = Isaiah 66:1-2
Acts 8:32 = Isaiah 53:7-8
Acts 13:22 = 1 Samuel 13:14
Acts 13:33 = Psalms 2:7
Acts 13:34 = Isaiah 55:3
Acts 13:35 = Psalms 16:10
Acts 13:41 = Habakkuk 1:5
Acts 13:47 = Isaiah 49:6
Acts 15:16 = Amos 9:11-12
Acts 23:5 = Exodus 22:28
Acts 28:26 = Isaiah 6:9-10
Romans 1:17 = Habakkuk 2:4
Romans 2:24 = Isaiah 52:5
Romans 3:4 = Psalms 51:4
Romans 3:10 = Psalms 14:1-3
Romans 3:13 = Psalms 5:9; Psalms 140:3
Romans 3:14 = Psalms 10:7
Romans 3:15 = Isaiah 59:7-8
Romans 3:18 = Psalms 36:1
Romans 4:3 = Genesis 15:6
Romans 4:7 = Psalms 32:1-2
Romans 4:17 = Genesis 17:5
Romans 4:18 = Genesis 15:5
Romans 7:7 = Exodus 20:17
Romans 8:36 = Psalms 44:22
Romans 9:7 = Genesis 21:12
Romans 9:9 = Genesis 18:10
Romans 9:12 = Genesis 25:23
Romans 9:13 = Malachi 1:2-3
Romans 9:15 = Exodus 33:19
Romans 9:17 = Exodus 9:16
Romans 9:25 = Hosea 2:23
Romans 9:26 = Hosea 1:10
Romans 9:27 = Isaiah 10:22-23
Romans 9:29 = Isaiah 1:9
Romans 9:33 = Isaiah 28:16; Isaiah 8:14
Romans 10:5 = Leviticus 18:5
Romans 10:6 = Deuteronomy 30:12-14
Romans 10:11 = Isaiah 28:16
Romans 10:13 = Joel 2:32
Romans 10:15 = Isaiah 52:7
Romans 10:16 = Isaiah 53:1
Romans 10:18 = Psalms 19:4
Romans 10:19 = Deuteronomy 32:21
Romans 10:20 = Isaiah 65:1-2
Romans 11:3 = 1 Kings 19:10
Romans 11:4 = 1 Kings 19:18
Romans 11:8 = Deuteronomy 29:4; Isaiah 29:10
Romans 11:9 = Psalms 69:22-23
Romans 11:26 = Isaiah 59:20-21
Romans 11:34 = Isaiah 40:13
Romans 11:35 = Job 41:11
Romans 12:19 = Deuteronomy 32:35
Romans 12:20 = Proverbs 25:21-22
Romans 13:9 = Exodus 20:13-17; Leviticus 19:18
Romans 14:11 = Isaiah 45:23
Romans 15:3 = Psalms 69:9
Romans 15:9 = Psalms 18:49
Romans 15:10 = Deuteronomy 32:43
Romans 15:11 = Psalms 117:1
Romans 15:12 = Isaiah 11:10
Romans 15:21 = Isaiah 52:15
1 Corinthians 1:19 = Isaiah 29:14
1 Corinthians 1:31 = Jeremiah 9:24
1 Corinthians 2:9 = Isaiah 64:4
1 Corinthians 2:16 = Isaiah 40:13
1 Corinthians 3:19 = Job 5:13
1 Corinthians 3:20 = Psalms 94:11
1 Corinthians 6:16 = Genesis 2:24
1 Corinthians 9:9 = Deuteronomy 25:4
1 Corinthians 10:7 = Exodus 32:6
1 Corinthians 10:26 = Psalms 24:1
1 Corinthians 14:21 = Isaiah 28:11-12
1 Corinthians 15:27 = Psalms 8:6
1 Corinthians 15:32 = Isaiah 22:13
1 Corinthians 15:45 = Genesis 2:7
1 Corinthians 15:54 = Isaiah 25:8
1 Corinthians 15:55 = Hosea 13:14
2 Corinthians 4:13 = Psalms 116:10
2 Corinthians 6:2 = Isaiah 49:8
2 Corinthians 6:16 = Leviticus 26:12
2 Corinthians 6:17 = Isaiah 52:11
2 Corinthians 8:15 = Exodus 16:18
2 Corinthians 9:9 = Psalms 112:9
2 Corinthians 10:17 = Jeremiah 9:24
2 Corinthians 13:1 = Deuteronomy 19:15
Galatians 3:6 = Genesis 15:6
Galatians 3:8 = Genesis 12:3
Galatians 3:10 = Deuteronomy 27:26
Galatians 3:11 = Habakkuk 2:4
Galatians 3:12 = Leviticus 18:5
Galatians 3:13 = Deuteronomy 21:23
Galatians 3:16 = Genesis 22:18
Galatians 4:27 = Isaiah 54:1
Galatians 4:30 = Genesis 21:10
Galatians 5:14 = Leviticus 19:18
Ephesians 4:8 = Psalms 68:18
Ephesians 4:26 = Psalms 4:4
Ephesians 5:31 = Genesis 2:24
Ephesians 6:2 = Exodus 20:12
Ephesians 6:3 = Deuteronomy 5:16
1 Timothy 5:18 = Deuteronomy 25:4
2 Timothy 2:19 = Numbers 16:5
Hebrews 1:5 = Psalms 2:7; 2 Samuel 7:14
Hebrews 1:6 = Deuteronomy 32:43
Hebrews 1:7 = Psalms 104:4
Hebrews 1:8 = Psalms 45:6-7
Hebrews 1:10 = Psalms 102:25-27
Hebrews 1:13 = Psalms 110:1
Hebrews 2:6 = Psalms 8:4-6
Hebrews 2:12 = Psalms 22:22
Hebrews 2:13 = Isaiah 8:17-18
Hebrews 3:7 = Psalms 95:7-11
Hebrews 3:15 = Psalms 95:7-8
Hebrews 4:3 = Psalms 95:11
Hebrews 4:4 = Genesis 2:2
Hebrews 4:7 = Psalms 95:7-8
Hebrews 5:5 = Psalms 2:7
Hebrews 5:6 = Psalms 110:4
Hebrews 6:14 = Genesis 22:17
Hebrews 7:17 = Psalms 110:4
Hebrews 7:21 = Psalms 110:4
Hebrews 8:5 = Exodus 25:40
Hebrews 8:8 = Jeremiah 31:31-34
Hebrews 9:20 = Exodus 24:8
Hebrews 10:5 = Psalms 40:6-8
Hebrews 10:16 = Jeremiah 31:33
Hebrews 10:17 = Jeremiah 31:34
Hebrews 10:30 = Deuteronomy 32:35-36
Hebrews 10:37 = Habakkuk 2:3-4
Hebrews 11:18 = Genesis 21:12
Hebrews 12:5 = Proverbs 3:11-12
Hebrews 12:20 = Exodus 19:12-13
Hebrews 12:26 = Haggai 2:6
Hebrews 13:5 = Deuteronomy 31:6
Hebrews 13:6 = Psalms 118:6
James 2:8 = Leviticus 19:18
James 2:11 = Exodus 20:13-14
James 2:23 = Genesis 15:6
James 4:6 = Proverbs 3:34
1 Peter 1:16 = Leviticus 11:44
1 Peter 1:24 = Isaiah 40:6-8
1 Peter 2:6 = Isaiah 28:16
1 Peter 2:7 = Psalms 118:22
1 Peter 2:8 = Isaiah 8:14
1 Peter 2:22 = Isaiah 53:9
1 Peter 3:10 = Psalms 34:12-16
1 Peter 4:18 = Proverbs 11:31
1 Peter 5:5 = Proverbs 3:34
2 Peter 2:22 = Proverbs 26:11
"""

SLUGS = None  # filled by build_lookups


def _parse():
    from build_lookups import NAMES, SLUGS as S
    names = {n: s for n, s in zip(NAMES, S)}
    out = {}
    for line in RAW.strip().splitlines():
        nt, ot = [x.strip() for x in line.split("=")]
        m = re.match(r"(.+?) (\d+):(\d+)$", nt)
        page = names[m.group(1)] + m.group(2)
        out.setdefault(page, {}).setdefault(int(m.group(3)), []).extend(x.strip() for x in ot.split(";"))
    return out


class _Lazy(dict):
    def get(self, k, d=None):
        if not len(self):
            self.update(_parse())
        return dict.get(self, k, d)


QUOTES = _Lazy()


def resolve(oref, read_texts):
    """'Isaiah 7:14' or 'Psalms 91:11-12' -> [page, first verse, label, BSB text]."""
    from build_lookups import NAMES, SLUGS as S
    m = re.match(r"(.+?) (\d+):(\d+)(?:-(\d+))?$", oref)
    book, ch, v1 = m.group(1), int(m.group(2)), int(m.group(3))
    v2 = int(m.group(4) or v1)
    slug = S[NAMES.index(book)]
    page = "%s%d" % (slug, ch)
    texts = read_texts(page)
    if not texts:
        return None
    bsb = []
    for v in range(v1, v2 + 1):
        t = texts.get(v, "").split(" || ")[0]
        if t:
            bsb.append(t)
    if not bsb:
        return None
    label = oref.replace("Psalms ", "Psalm ")
    return [page, v1, label, " ".join(bsb)]
