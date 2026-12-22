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
    "covenants": "Covenants", "the-prophets": "The Prophets",
    "feasts-of-israel": "Feasts of Israel", "heaven-and-the-last-things": "Heaven, Hell & the Last Things",
    "leaders-of-the-early-church": "Leaders of the Early Church",
    "holy-week": "Holy Week & the Resurrection", "the-holy-spirit": "The Holy Spirit",
    "angels-and-demons": "Angels, Demons & Spiritual Warfare", "tabernacle-and-temple": "The Tabernacle & Temple",
    "the-church": "The Church & Its Ordinances",
    "creation-and-the-fall": "Creation & the Fall", "exodus-and-wilderness": "The Exodus & Wilderness",
    "names-of-jesus": "Names & Titles of Jesus", "sermon-on-the-mount": "The Sermon on the Mount",
    "kingdom-of-god": "The Kingdom of God", "worship": "Worship",
    "life-of-jesus": "The Life of Jesus", "the-patriarchs": "The Patriarchs",
}

PEOPLE = {
    # The 12 Apostles
    "peter_2745": ["the-12-apostles#simon-peter", "men-of-the-bible#peter", "life-of-jesus#peters-confession"],
    "andrew_264": ["the-12-apostles#andrew"], "james_717": ["the-12-apostles#james"],
    "john_1677": ["the-12-apostles#john"], "philip_2344": ["the-12-apostles#philip"],
    "bartholomew_405": ["the-12-apostles#bartholomew"], "nathanael_2158": ["the-12-apostles#bartholomew"],
    "matthew_1971": ["the-12-apostles#matthew"], "thomas_2851": ["the-12-apostles#thomas"],
    "james_718": ["the-12-apostles#james-son-of-alphaeus"], "lebbaeus_1815": ["the-12-apostles#thaddaeus"],
    "simon_2746": ["the-12-apostles#simon-the-zealot"], "judas_1760": ["the-12-apostles#judas-iscariot", "holy-week#anointing-at-bethany"],
    # Men and women of the Bible
    "abraham_58": ["men-of-the-bible#abraham", "covenants#abrahamic-covenant", "the-patriarchs#call-of-abram"],
    "moses_2108": ["men-of-the-bible#moses", "types-of-christ#moses", "prayers-in-the-bible#moses-intercession", "covenants#mosaic-covenant", "exodus-and-wilderness#call-of-moses"],
    "david_994": ["men-of-the-bible#david", "kings-of-israel#david", "types-of-christ#david-shepherd-king", "prayers-in-the-bible#david-repentance", "covenants#davidic-covenant"],
    "joseph_1710": ["men-of-the-bible#joseph", "types-of-christ#joseph"],
    "daniel_975": ["men-of-the-bible#daniel", "prayers-in-the-bible#daniel", "the-prophets#daniel"],
    "elijah_1131": ["men-of-the-bible#elijah", "the-prophets#elijah"], "paul_2479": ["men-of-the-bible#paul"],
    "joshua_1727": ["men-of-the-bible#joshua", "exodus-and-wilderness#spies-and-unbelief"],
    "gideon_1314": ["men-of-the-bible#gideon", "judges-of-israel#gideon"],
    "ruth_2450": ["women-of-the-bible#ruth"], "esther_1343": ["women-of-the-bible#esther"],
    "mary_1938": ["women-of-the-bible#mary-mother", "life-of-jesus#birth-of-jesus"], "sarah_2473": ["women-of-the-bible#sarah", "the-patriarchs#covenant-and-circumcision"],
    "deborah_997": ["women-of-the-bible#deborah", "judges-of-israel#deborah"],
    "hannah_1400": ["women-of-the-bible#hannah", "prayers-in-the-bible#hannah"],
    "rahab_2388": ["women-of-the-bible#rahab"], "rachab_2385": ["women-of-the-bible#rahab"],
    "mary_1943": ["women-of-the-bible#mary-magdalene", "holy-week#resurrection"], "abigail_26": ["women-of-the-bible#abigail"],
    "priscilla_2370": ["women-of-the-bible#priscilla", "leaders-of-the-early-church#priscilla-and-aquila"],
    # Kings and judges
    "saul_2478": ["kings-of-israel#saul"], "solomon_2762": ["kings-of-israel#solomon", "prayers-in-the-bible#solomon-wisdom"],
    "rehoboam_2412": ["kings-of-israel#rehoboam"], "jeroboam_872": ["kings-of-israel#jeroboam"],
    "ahab_113": ["kings-of-israel#ahab"], "jehoshaphat_808": ["kings-of-israel#jehoshaphat"],
    "hezekiah_1512": ["kings-of-israel#hezekiah"], "josiah_1730": ["kings-of-israel#josiah"],
    "othniel_2259": ["judges-of-israel#othniel"], "ehud_1039": ["judges-of-israel#ehud"],
    "shamgar_2534": ["judges-of-israel#shamgar"], "barak_401": ["judges-of-israel#deborah"],
    "jephthah_839": ["judges-of-israel#jephthah"], "samson_2468": ["judges-of-israel#samson"],
    # Types of Christ, prayers, miracles
    "melchisedec_1991": ["types-of-christ#melchizedek"], "isaac_616": ["types-of-christ#isaac", "the-patriarchs#binding-of-isaac"],
    "jonah_1689": ["types-of-christ#jonah", "the-prophets#jonah"], "jabez_675": ["prayers-in-the-bible#jabez"],
    "stephen_2802": ["prayers-in-the-bible#stephen", "leaders-of-the-early-church#stephen"], "lazarus_1812": ["miracles-of-jesus#raising-lazarus"],
    "jairus_711": ["miracles-of-jesus#jairus-daughter"], "noah_2210": ["covenants#noahic-covenant", "creation-and-the-fall#cain-to-babel"],
    "adam_78": ["covenants#adamic-covenant", "creation-and-the-fall#adam-and-christ"],
    # The Prophets
    "elisha_1153": ["the-prophets#elisha"], "isaiah_617": ["the-prophets#isaiah"], "jeremiah_853": ["the-prophets#jeremiah"],
    "ezekiel_1237": ["the-prophets#ezekiel"], "hosea_1555": ["the-prophets#hosea"], "joel_1660": ["the-prophets#joel"],
    "amos_238": ["the-prophets#amos"], "obadiah_2226": ["the-prophets#obadiah"], "micah_2053": ["the-prophets#micah"],
    "nahum_2145": ["the-prophets#nahum"], "habakkuk_1334": ["the-prophets#habakkuk"], "zephaniah_3040": ["the-prophets#zephaniah"],
    "haggai_1349": ["the-prophets#haggai"], "zechariah_3016": ["the-prophets#zechariah"], "malachi_1899": ["the-prophets#malachi"],
    # Leaders of the Early Church
    "barnabas_1722": ["leaders-of-the-early-church#barnabas"], "silas_2740": ["leaders-of-the-early-church#silas"],
    "timotheus_2863": ["leaders-of-the-early-church#timothy"], "titus_2869": ["leaders-of-the-early-church#titus"],
    "luke_1836": ["leaders-of-the-early-church#luke"], "mark_1679": ["leaders-of-the-early-church#john-mark"],
    "aquila_279": ["leaders-of-the-early-church#priscilla-and-aquila"], "apollos_276": ["leaders-of-the-early-church#apollos"],
    "philip_2347": ["leaders-of-the-early-church#philip-the-evangelist"], "lydia_1837": ["leaders-of-the-early-church#lydia"],
    "james_719": ["leaders-of-the-early-church#james-brother-of-jesus"],
    # Holy Week
    "pilate_2365": ["holy-week#arrest-and-trials"], "caiaphas_532": ["holy-week#arrest-and-trials"],
    "annas_269": ["holy-week#arrest-and-trials"], "barabbas_399": ["holy-week#arrest-and-trials"],
    "joseph_1716": ["holy-week#burial"], "simon_2749": ["holy-week#crucifixion"],
    "mary_1939": ["holy-week#anointing-at-bethany"], "simon_2748": ["holy-week#anointing-at-bethany"],
    # Angels and the temple
    "michael_2068": ["angels-and-demons#michael-and-gabriel"], "gabriel_1261": ["angels-and-demons#michael-and-gabriel"],
    "satan_2476": ["angels-and-demons#satan"], "zerubbabel_3054": ["tabernacle-and-temple#second-temple"],
    # Creation and the Exodus
    "eve_1231": ["creation-and-the-fall#the-temptation"], "cain_533": ["creation-and-the-fall#cain-to-babel"],
    "abel_13": ["creation-and-the-fall#cain-to-babel"], "enoch_1192": ["creation-and-the-fall#cain-to-babel"],
    "aaron_1": ["exodus-and-wilderness#golden-calf"], "miriam_2087": ["exodus-and-wilderness#red-sea"],
    "caleb_537": ["exodus-and-wilderness#spies-and-unbelief"], "pharaoh_2331": ["exodus-and-wilderness#ten-plagues"],
    "pharaoh_2330": ["exodus-and-wilderness#israel-in-egypt"], "zipporah_3095": ["exodus-and-wilderness#call-of-moses"],
    "jethro_2431": ["exodus-and-wilderness#call-of-moses"],
    # The Patriarchs (Jacob the patriarch is israel_682; Judah's Tamar is tamar_2821)
    "israel_682": ["the-patriarchs#jacob-wrestles"], "esau_1216": ["the-patriarchs#birthright"],
    "rebekah_2401": ["the-patriarchs#isaac-and-rebekah"], "rachel_2386": ["the-patriarchs#leah-and-rachel"],
    "leah_1813": ["the-patriarchs#leah-and-rachel"], "laban_1803": ["the-patriarchs#leah-and-rachel"],
    "lot_1830": ["the-patriarchs#abraham-and-lot"], "hagar_1348": ["the-patriarchs#hagar-and-ishmael"],
    "ishmael_630": ["the-patriarchs#hagar-and-ishmael"], "judah_1751": ["the-patriarchs#judah-and-tamar"],
    "tamar_2821": ["the-patriarchs#judah-and-tamar"],
    # Life of Jesus and the miracles
    "john_1676": ["life-of-jesus#john-the-baptist"], "zacharias_2971": ["life-of-jesus#birth-of-jesus"],
    "elisabeth_1152": ["life-of-jesus#birth-of-jesus"], "joseph_1715": ["life-of-jesus#birth-of-jesus"],
    "herod_1504": ["life-of-jesus#birth-of-jesus"], "zacchaeus_2961": ["life-of-jesus#zacchaeus"],
    "simeon_2742": ["life-of-jesus#birth-of-jesus"], "anna_268": ["life-of-jesus#birth-of-jesus"],
    "bartimaeus_406": ["miracles-of-jesus#bartimaeus"], "malchus_1916": ["miracles-of-jesus#malchus-ear"],
}

TERMS = {
    "apostles": ["the-12-apostles#importance"], "passover": ["types-of-christ#passover-lamb", "feasts-of-israel#passover", "holy-week#last-supper"],
    "mustard_seed": ["parables-of-jesus#mustard-seed"], "talent": ["parables-of-jesus#talents"],
    "samaritans": ["parables-of-jesus#good-samaritan"], "tax_collectors": ["parables-of-jesus#pharisee-tax-collector"],
    "pharisees": ["parables-of-jesus#pharisee-tax-collector"], "leprosy": ["miracles-of-jesus#healing-leper"],
    "crucifixion": ["prophecy-and-fulfillment#crucifixion", "holy-week#crucifixion"], "atonement": ["types-of-christ#scapegoat", "feasts-of-israel#day-of-atonement"],
    "unleavened": ["feasts-of-israel#unleavened-bread"], "firstfruits": ["feasts-of-israel#firstfruits"],
    "pentecost": ["feasts-of-israel#pentecost", "the-holy-spirit#pentecost"], "tabernacles": ["feasts-of-israel#booths"],
    "dedication": ["feasts-of-israel#hanukkah"], "sabbath": ["feasts-of-israel#sabbath"],
    "feast_general": ["feasts-of-israel#overview"],
    "sanhedrin": ["holy-week#arrest-and-trials"], "high_priest": ["tabernacle-and-temple#the-priesthood"],
    "priests": ["tabernacle-and-temple#the-priesthood"], "levites": ["tabernacle-and-temple#the-priesthood"],
    "elders_church": ["the-church#elders-and-pastors"], "deacons": ["the-church#deacons"],
    "centurion": ["miracles-of-jesus#centurions-servant"],
}

PLACES = {
    "bethlehem_218": ["prophecy-and-fulfillment#bethlehem", "life-of-jesus#birth-of-jesus"], "bethlehem_ephrathah_220": ["prophecy-and-fulfillment#bethlehem"],
    "eden_354": ["creation-and-the-fall#eden-and-work"], "babel_150": ["creation-and-the-fall#cain-to-babel"],
    "mount_sinai_855": ["exodus-and-wilderness#mount-sinai"], "nebo_883": ["exodus-and-wilderness#edge-of-the-land"],
    "marah_765": ["exodus-and-wilderness#manna-and-water"], "rephidim_996": ["exodus-and-wilderness#manna-and-water"],
    "mount_hor_842": ["exodus-and-wilderness#bronze-serpent"],
    "bethesda_205": ["miracles-of-jesus#pool-of-bethesda"], "nazareth_878": ["life-of-jesus#rejected-at-nazareth"],
    "capernaum_274": ["life-of-jesus#galilean-ministry"], "bethel_202": ["the-patriarchs#jacobs-ladder"],
    "peniel_930": ["the-patriarchs#jacob-wrestles"], "penuel_931": ["the-patriarchs#jacob-wrestles"],
    "sodom_1107": ["the-patriarchs#abraham-and-lot"], "gomorrah_489": ["the-patriarchs#abraham-and-lot"],
    "moriah_821": ["the-patriarchs#binding-of-isaac"], "haran_527": ["the-patriarchs#call-of-abram"],
    "machpelah_748": ["the-patriarchs#isaac-and-rebekah"],
}

# OT passage quoted in the NT -> study pages about that prophecy
QUOTES = {
    "Genesis 1:27": ["creation-and-the-fall#marriage-at-creation"], "Genesis 2:24": ["creation-and-the-fall#marriage-at-creation"],
    "Genesis 2:7": ["creation-and-the-fall#adam-and-christ"], "Exodus 3:6": ["exodus-and-wilderness#call-of-moses"],
    "Deuteronomy 8:3": ["exodus-and-wilderness#manna-and-water"], "Exodus 12:46": ["exodus-and-wilderness#passover"],
    "Deuteronomy 18:15": ["exodus-and-wilderness#edge-of-the-land", "names-of-jesus#prophet"],
    "Psalms 110:1": ["names-of-jesus#lord"], "Psalms 2:7": ["names-of-jesus#son-of-god", "kingdom-of-god#the-promised-kingdom"],
    "Isaiah 53:7": ["names-of-jesus#lamb-of-god"], "Isaiah 29:13": ["worship#worship-and-obedience"],
    "Exodus 20:13": ["sermon-on-the-mount#anger"], "Exodus 20:14": ["sermon-on-the-mount#lust"],
    "Deuteronomy 24:1": ["sermon-on-the-mount#divorce"], "Exodus 21:24": ["sermon-on-the-mount#retaliation-and-enemies"],
    "Psalms 118:22-23": ["holy-week#palm-sunday"], "Psalms 118:22": ["holy-week#palm-sunday"],
    "Isaiah 56:7": ["holy-week#cleansing-the-temple"], "Jeremiah 7:11": ["holy-week#cleansing-the-temple"],
    "Zechariah 13:7": ["holy-week#arrest-and-trials"], "Psalms 31:5": ["holy-week#crucifixion"],
    "Isaiah 25:8": ["heaven-and-the-last-things#resurrection-of-the-body"], "Hosea 13:14": ["heaven-and-the-last-things#resurrection-of-the-body"],
    "Isaiah 66:24": ["heaven-and-the-last-things#hell"], "Daniel 7:13": ["heaven-and-the-last-things#christs-return", "names-of-jesus#son-of-man", "kingdom-of-god#the-promised-kingdom"],
    "Isaiah 7:14": ["prophecy-and-fulfillment#virgin-birth", "names-of-jesus#immanuel"], "Micah 5:2": ["prophecy-and-fulfillment#bethlehem", "the-prophets#micah"],
    "Zechariah 9:9": ["prophecy-and-fulfillment#triumphal-entry", "the-prophets#zechariah", "holy-week#palm-sunday"], "Psalms 41:9": ["prophecy-and-fulfillment#betrayed"],
    "Zechariah 11:12-13": ["prophecy-and-fulfillment#betrayed", "holy-week#anointing-at-bethany"], "Psalms 22:1": ["prophecy-and-fulfillment#crucifixion", "holy-week#crucifixion"],
    "Psalms 22:18": ["prophecy-and-fulfillment#crucifixion"], "Zechariah 12:10": ["prophecy-and-fulfillment#pierced"],
    "Psalms 16:10": ["prophecy-and-fulfillment#resurrection"], "Psalms 16:8-11": ["prophecy-and-fulfillment#resurrection"],
    "Isaiah 53:1": ["prophecy-and-fulfillment#suffering-servant"], "Isaiah 53:4": ["prophecy-and-fulfillment#suffering-servant"],
    "Isaiah 53:7-8": ["prophecy-and-fulfillment#suffering-servant"], "Isaiah 53:9": ["prophecy-and-fulfillment#suffering-servant"],
    "Isaiah 53:12": ["prophecy-and-fulfillment#suffering-servant"], "Isaiah 49:6": ["prophecy-and-fulfillment#light-to-gentiles"],
    "Isaiah 42:1-4": ["prophecy-and-fulfillment#light-to-gentiles"], "Jeremiah 31:31-34": ["prophecy-and-fulfillment#new-covenant", "covenants#new-covenant"],
    "Jeremiah 31:33": ["prophecy-and-fulfillment#new-covenant"], "Jeremiah 31:34": ["prophecy-and-fulfillment#new-covenant"],
    "Genesis 12:3": ["covenants#abrahamic-covenant"], "Genesis 22:18": ["covenants#abrahamic-covenant"],
    "2 Samuel 7:14": ["covenants#davidic-covenant", "names-of-jesus#son-of-david"], "Exodus 12:46": ["types-of-christ#passover-lamb"],
    # The Prophets
    "Isaiah 6:9-10": ["the-prophets#isaiah"], "Isaiah 6:9": ["the-prophets#isaiah"], "Isaiah 40:3": ["the-prophets#isaiah"],
    "Isaiah 40:3-5": ["the-prophets#isaiah"], "Hosea 11:1": ["the-prophets#hosea"], "Hosea 6:6": ["the-prophets#hosea"],
    "Hosea 1:10": ["the-prophets#hosea"], "Hosea 2:23": ["the-prophets#hosea"], "Joel 2:28-32": ["the-prophets#joel"],
    "Joel 2:32": ["the-prophets#joel"], "Amos 9:11-12": ["the-prophets#amos"], "Amos 5:25-27": ["the-prophets#amos"],
    "Habakkuk 2:4": ["the-prophets#habakkuk"], "Habakkuk 2:3-4": ["the-prophets#habakkuk"], "Habakkuk 1:5": ["the-prophets#habakkuk"],
    "Haggai 2:6": ["the-prophets#haggai"], "Malachi 3:1": ["the-prophets#malachi"], "Malachi 1:2-3": ["the-prophets#malachi"],
}


def resolve(hrefs):
    """['men-of-the-bible#david'] -> [["Men of the Bible", "men-of-the-bible.html#david"]]"""
    out = []
    for h in hrefs:
        page, _, anchor = h.partition("#")
        out.append([PAGES[page], page + ".html" + ("#" + anchor if anchor else "")])
    return out
