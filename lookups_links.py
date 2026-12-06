"""Links from the pop-up cards to the site's own study pages (build_lookups.py).

When a person, term, place or quoted prophecy has a section on a topical page
(The 12 Apostles, Men of the Bible, Kings of Israel, Types of Christ...), its
card ends with a "Study more" link that opens that section. Keys are the same
ids the cards use: Theographic slugs for people and places, term ids from
lookups_terms.py, and OT references for quotes. Anchors are the section ids on
each page; check_links() in build_lookups.py fails the build if one goes missing.
"""

PAGES = {
    "the-12-apostles": "The 12 Apostles", "men-of-the-bible": "Men of the Bible",
    "women-of-the-bible": "Women of the Bible", "kings-of-israel": "Kings of Israel",
    "judges-of-israel": "Judges of Israel", "types-of-christ": "Types of Christ",
    "prayers-in-the-bible": "Prayers in the Bible", "miracles-of-jesus": "Miracles of Jesus",
    "parables-of-jesus": "Parables of Jesus", "prophecy-and-fulfillment": "Prophecy and Fulfillment",
    "covenants": "Covenants",
}

PEOPLE = {
    # The 12 Apostles
    "peter_2745": ["the-12-apostles#simon-peter", "men-of-the-bible#peter"],
    "andrew_264": ["the-12-apostles#andrew"], "james_717": ["the-12-apostles#james"],
    "john_1677": ["the-12-apostles#john"], "philip_2344": ["the-12-apostles#philip"],
    "bartholomew_405": ["the-12-apostles#bartholomew"], "nathanael_2158": ["the-12-apostles#bartholomew"],
    "matthew_1971": ["the-12-apostles#matthew"], "thomas_2851": ["the-12-apostles#thomas"],
    "james_718": ["the-12-apostles#james-son-of-alphaeus"], "lebbaeus_1815": ["the-12-apostles#thaddaeus"],
    "simon_2746": ["the-12-apostles#simon-the-zealot"], "judas_1760": ["the-12-apostles#judas-iscariot"],
    # Men and women of the Bible
    "abraham_58": ["men-of-the-bible#abraham", "covenants#abrahamic-covenant"],
    "moses_2108": ["men-of-the-bible#moses", "types-of-christ#moses", "prayers-in-the-bible#moses-intercession", "covenants#mosaic-covenant"],
    "david_994": ["men-of-the-bible#david", "kings-of-israel#david", "types-of-christ#david-shepherd-king", "prayers-in-the-bible#david-repentance", "covenants#davidic-covenant"],
    "joseph_1710": ["men-of-the-bible#joseph", "types-of-christ#joseph"],
    "daniel_975": ["men-of-the-bible#daniel", "prayers-in-the-bible#daniel"],
    "elijah_1131": ["men-of-the-bible#elijah"], "paul_2479": ["men-of-the-bible#paul"],
    "joshua_1727": ["men-of-the-bible#joshua"],
    "gideon_1314": ["men-of-the-bible#gideon", "judges-of-israel#gideon"],
    "ruth_2450": ["women-of-the-bible#ruth"], "esther_1343": ["women-of-the-bible#esther"],
    "mary_1938": ["women-of-the-bible#mary-mother"], "sarah_2473": ["women-of-the-bible#sarah"],
    "deborah_997": ["women-of-the-bible#deborah", "judges-of-israel#deborah"],
    "hannah_1400": ["women-of-the-bible#hannah", "prayers-in-the-bible#hannah"],
    "rahab_2388": ["women-of-the-bible#rahab"], "rachab_2385": ["women-of-the-bible#rahab"],
    "mary_1943": ["women-of-the-bible#mary-magdalene"], "abigail_26": ["women-of-the-bible#abigail"],
    "priscilla_2370": ["women-of-the-bible#priscilla"],
    # Kings and judges
    "saul_2478": ["kings-of-israel#saul"], "solomon_2762": ["kings-of-israel#solomon", "prayers-in-the-bible#solomon-wisdom"],
    "rehoboam_2412": ["kings-of-israel#rehoboam"], "jeroboam_872": ["kings-of-israel#jeroboam"],
    "ahab_113": ["kings-of-israel#ahab"], "jehoshaphat_808": ["kings-of-israel#jehoshaphat"],
    "hezekiah_1512": ["kings-of-israel#hezekiah"], "josiah_1730": ["kings-of-israel#josiah"],
    "othniel_2259": ["judges-of-israel#othniel"], "ehud_1039": ["judges-of-israel#ehud"],
    "shamgar_2534": ["judges-of-israel#shamgar"], "barak_401": ["judges-of-israel#deborah"],
    "jephthah_839": ["judges-of-israel#jephthah"], "samson_2468": ["judges-of-israel#samson"],
    # Types of Christ, prayers, miracles
    "melchisedec_1991": ["types-of-christ#melchizedek"], "isaac_616": ["types-of-christ#isaac"],
    "jonah_1689": ["types-of-christ#jonah"], "jabez_675": ["prayers-in-the-bible#jabez"],
    "stephen_2802": ["prayers-in-the-bible#stephen"], "lazarus_1812": ["miracles-of-jesus#raising-lazarus"],
    "jairus_711": ["miracles-of-jesus#jairus-daughter"], "noah_2210": ["covenants#noahic-covenant"],
    "adam_78": ["covenants#adamic-covenant"],
}

TERMS = {
    "apostles": ["the-12-apostles#importance"], "passover": ["types-of-christ#passover-lamb"],
    "mustard_seed": ["parables-of-jesus#mustard-seed"], "talent": ["parables-of-jesus#talents"],
    "samaritans": ["parables-of-jesus#good-samaritan"], "tax_collectors": ["parables-of-jesus#pharisee-tax-collector"],
    "pharisees": ["parables-of-jesus#pharisee-tax-collector"], "leprosy": ["miracles-of-jesus#healing-leper"],
    "crucifixion": ["prophecy-and-fulfillment#crucifixion"], "atonement": ["types-of-christ#scapegoat"],
}

PLACES = {
    "bethlehem_218": ["prophecy-and-fulfillment#bethlehem"], "bethlehem_ephrathah_220": ["prophecy-and-fulfillment#bethlehem"],
}

# OT passage quoted in the NT -> study pages about that prophecy
QUOTES = {
    "Isaiah 7:14": ["prophecy-and-fulfillment#virgin-birth"], "Micah 5:2": ["prophecy-and-fulfillment#bethlehem"],
    "Zechariah 9:9": ["prophecy-and-fulfillment#triumphal-entry"], "Psalms 41:9": ["prophecy-and-fulfillment#betrayed"],
    "Zechariah 11:12-13": ["prophecy-and-fulfillment#betrayed"], "Psalms 22:1": ["prophecy-and-fulfillment#crucifixion"],
    "Psalms 22:18": ["prophecy-and-fulfillment#crucifixion"], "Zechariah 12:10": ["prophecy-and-fulfillment#pierced"],
    "Psalms 16:10": ["prophecy-and-fulfillment#resurrection"], "Psalms 16:8-11": ["prophecy-and-fulfillment#resurrection"],
    "Isaiah 53:1": ["prophecy-and-fulfillment#suffering-servant"], "Isaiah 53:4": ["prophecy-and-fulfillment#suffering-servant"],
    "Isaiah 53:7-8": ["prophecy-and-fulfillment#suffering-servant"], "Isaiah 53:9": ["prophecy-and-fulfillment#suffering-servant"],
    "Isaiah 53:12": ["prophecy-and-fulfillment#suffering-servant"], "Isaiah 49:6": ["prophecy-and-fulfillment#light-to-gentiles"],
    "Isaiah 42:1-4": ["prophecy-and-fulfillment#light-to-gentiles"], "Jeremiah 31:31-34": ["prophecy-and-fulfillment#new-covenant", "covenants#new-covenant"],
    "Jeremiah 31:33": ["prophecy-and-fulfillment#new-covenant"], "Jeremiah 31:34": ["prophecy-and-fulfillment#new-covenant"],
    "Genesis 12:3": ["covenants#abrahamic-covenant"], "Genesis 22:18": ["covenants#abrahamic-covenant"],
    "2 Samuel 7:14": ["covenants#davidic-covenant"], "Exodus 12:46": ["types-of-christ#passover-lamb"],
}


def resolve(hrefs):
    """['men-of-the-bible#david'] -> [["Men of the Bible", "men-of-the-bible.html#david"]]"""
    out = []
    for h in hrefs:
        page, _, anchor = h.partition("#")
        out.append([PAGES[page], page + ".html" + ("#" + anchor if anchor else "")])
    return out
