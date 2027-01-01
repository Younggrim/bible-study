#!/usr/bin/env python3
"""Search and link-preview metadata for every page, plus sitemap.xml and
robots.txt.

Each page gets, fenced between <!-- seo --> and <!-- /seo --> right after its
<title>:

    <meta name="description">      what a search result shows under the title
    <link rel="canonical">         the one URL search engines should index
    og:title / og:description / og:url / og:type / og:site_name / og:image
    twitter:card                    what a shared link previews as (a large card, from site/share/)

Descriptions come from the page itself: a chapter page uses its Summary tab
(verse ranges dropped, cut at a word boundary), the topical, life-study and
home pages use the hand-written lines in PAGE_DESCRIPTIONS below.

The domain comes from docs/CNAME. New River's sync rewrites it, and the
"Bible Study" site name, for its own deployment, so this script only ever
runs in bible-study.

Idempotent: the fenced block is replaced, never duplicated.

    python3 add_seo_meta.py [--check]
"""
import glob
import html
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(BASE, "docs")
SITE_NAME = "Bible Study"
MAX_DESC = 155

PAGE_DESCRIPTIONS = {
    "index.html": "Study every book and chapter of the Bible in six translations, with background, maps, commentary, videos, reflection questions and a daily devotional.",
    "404.html": "The page you were looking for could not be found. Return to the home page to browse every book and chapter of the Bible.",
    "devotional.html": "A short daily devotional: a passage of Scripture, a reflection, a prayer and one way to apply it today.",
    "search.html": "Search the Bible by story, parable, topic, word or reference, along with every chapter study, topical and life study and devotional on this site.",
    "memory.html": "Memorize Scripture: fade a verse out word by word, then review it on a spaced schedule so it stays with you.",
    "topical-studies.html": "Topical Bible studies on the names of God, covenants, parables, miracles, prophecy, the Trinity, the gospel and more.",
    "life-studies.html": "What the Bible says about the struggles of real life: anxiety, anger, grief, loneliness, addiction, doubt, temptation and more.",
    "addiction.html": "What the Bible says about addiction: why it takes hold, how Scripture describes freedom in Christ, and practical steps toward lasting change.",
    "anger.html": "What the Bible says about anger: when it is righteous, when it becomes sin, and how Scripture teaches us to handle it.",
    "anxiety-and-fear.html": "What the Bible says about anxiety and fear, and how Scripture points worried hearts toward prayer, trust and God's peace.",
    "armor-of-god.html": "A study of the armor of God in Ephesians 6: the belt of truth, breastplate of righteousness, shield of faith, sword of the Spirit and the rest.",
    "beatitudes.html": "A study of the Beatitudes from the Sermon on the Mount: what each blessing means and how it describes life in the kingdom of God.",
    "covenants.html": "The covenants of the Bible, from Noah, Abraham, Moses and David to the new covenant in Christ, and how they tie Scripture together.",
    "depression-and-hopelessness.html": "What the Bible says about depression and hopelessness, the honest laments of Scripture, and where it points for hope.",
    "doubt-and-unbelief.html": "What the Bible says about doubt and unbelief, how God met doubters in Scripture, and how faith can grow through questions.",
    "fruits-of-the-spirit.html": "A study of the fruit of the Spirit in Galatians 5: love, joy, peace, patience, kindness, goodness, faithfulness, gentleness and self-control.",
    "greed-and-materialism.html": "What the Bible says about greed and materialism, contentment, generosity, and treasure that lasts.",
    "grief-and-loss.html": "What the Bible says about grief and loss, how Scripture gives permission to mourn, and the hope it holds out in sorrow.",
    "i-am-statements.html": "A study of the seven I AM statements of Jesus in John's Gospel, from the bread of life to the true vine.",
    "identity-and-self-worth.html": "What the Bible says about identity and self-worth: being made in God's image and who we are in Christ.",
    "kings-of-israel.html": "The kings of Israel and Judah, from Saul, David and Solomon through the divided kingdom to the exile.",
    "loneliness.html": "What the Bible says about loneliness, God's presence with His people, and the gift of community.",
    "lust-and-sexual-sin.html": "What the Bible says about lust and sexual sin, God's design for sexuality, and the path to purity and forgiveness.",
    "marriage-and-family.html": "What the Bible teaches about marriage and family: God's design, love and respect, raising children, and grace at home.",
    "men-of-the-bible.html": "Studies of men of the Bible, from Abraham, Moses and David to Peter and Paul: flawed, faithful and used by God.",
    "miracles-of-jesus.html": "The miracles of Jesus and what they reveal about His authority over nature, sickness, evil spirits and death.",
    "names-of-god.html": "The names of God in Scripture, from Elohim and Yahweh to Adonai, El Shaddai and Immanuel, and what each reveals about Him.",
    "parables-of-jesus.html": "The parables of Jesus explained: the stories He told about the kingdom of God and what they mean today.",
    "prayers-in-the-bible.html": "Great prayers in the Bible, from Abraham and Hannah to David, Daniel, Jesus and Paul, and what they teach about prayer.",
    "pride.html": "What the Bible says about pride, why Scripture calls it the root of so much sin, and the way of humility.",
    "promises-of-god.html": "The promises of God in Scripture: His presence, provision, forgiveness, strength and hope, kept across every generation.",
    "prophecy-and-fulfillment.html": "Old Testament prophecies fulfilled in Jesus: His birth, ministry, death and resurrection foretold centuries before.",
    "shame-and-guilt.html": "What the Bible says about shame and guilt: true guilt versus condemning shame, conviction versus condemnation, and how the cross of Christ covers both.",
    "spiritual-disciplines.html": "The spiritual disciplines: prayer, Bible reading, fasting, worship, solitude, service and more, and how they help believers grow.",
    "suffering.html": "What the Bible says about suffering, why God allows it, and how Scripture sustains faith and hope through it.",
    "temptation.html": "What the Bible says about temptation, how Jesus resisted it, and the way of escape God provides.",
    "ten-commandments.html": "A study of the Ten Commandments: what each commandment means and how Jesus fulfilled and deepened the law.",
    "the-12-apostles.html": "The twelve apostles of Jesus: who they were, how they were called, and what tradition says became of them.",
    "the-gospel.html": "The gospel explained from Scripture: God's holiness, human sin, Christ's death and resurrection, and salvation by faith.",
    "the-prophets.html": "The prophets of the Bible, from Elijah and Elisha through Isaiah, Jeremiah, Ezekiel and Daniel to the twelve Minor Prophets: who they were, what they preached, and how they point to Christ.",
    "the-trinity.html": "What the Bible teaches about the Trinity: one God in three persons, Father, Son and Holy Spirit.",
    "unforgiveness-and-bitterness.html": "What the Bible says about unforgiveness and bitterness, and how the forgiveness of God makes forgiving others possible.",
    "women-of-the-bible.html": "Studies of women of the Bible, from Sarah, Ruth and Esther to Mary and Priscilla: courage, faith and devotion.",
    "envy-and-comparison.html": "What the Bible says about envy and comparison: Cain, Saul and David, Asaph in Psalm 73, Jesus' word to Peter, the body of Christ, and the secret of contentment.",
    "fear-of-man.html": "What the Bible says about the fear of man and people-pleasing: why craving approval is a snare, what Saul and Peter teach us, and how the fear of God sets us free.",
    "feasts-of-israel.html": "The feasts of Israel: the Sabbath, Passover, Unleavened Bread, Firstfruits, Pentecost, Trumpets, the Day of Atonement and Booths, plus Purim and Hanukkah, and how each points to Christ.",
    "heaven-and-the-last-things.html": "What the Bible teaches about the last things: death and the intermediate state, the resurrection of the body, Christ's return, the final judgment, heaven and hell, the main views of the millennium, and the new heavens and new earth.",
    "leaders-of-the-early-church.html": "The leaders of the early church beyond the Twelve: Barnabas, Silas, Timothy, Titus, Luke, John Mark, Priscilla and Aquila, Apollos, Stephen, Philip, Lydia and James the brother of Jesus, and what their lives teach.",
    "work-rest-and-burnout.html": "What the Bible says about work, rest and burnout: work as a calling from God, the gift of Sabbath rest, Elijah's exhaustion, Martha's distraction, and the rest Jesus offers the weary.",
    "holy-week.html": "Holy Week and the Resurrection day by day: the triumphal entry, the temple, the Last Supper, Gethsemane, the trials, the cross and the seven sayings, the burial, the empty tomb, and the evidence that Jesus rose.",
    "the-holy-spirit.html": "Who the Holy Spirit is and what He does: the Spirit in the Old Testament, Jesus' promise of the Helper, Pentecost, new birth, indwelling and sealing, being filled with the Spirit, conviction, assurance, and the warnings about grieving and blaspheming the Spirit.",
    "angels-and-demons.html": "What the Bible teaches about angels, demons and spiritual warfare: who angels are, Michael and Gabriel, the Angel of the LORD, cherubim and seraphim, Satan and his limits, Jesus' authority over demons, the armor of God, and Satan's final defeat.",
    "tabernacle-and-temple.html": "The tabernacle and temple in the Bible: the courts, the altar and laver, the lampstand, the showbread, the incense altar, the veil, the ark and mercy seat, the priesthood and sacrifices, Solomon's and Herod's temples, and how each points to Christ.",
    "words-of-salvation.html": "The great words of salvation in the Bible: grace, faith, repentance, regeneration, justification, redemption, propitiation, reconciliation, forgiveness, adoption, sanctification, perseverance and glorification, and what each means for the believer.",
    "the-church.html": "What the Bible teaches about the church: the body and bride of Christ, the household and temple of God, elders and deacons, gathering and discipline, baptism and the Lord's Supper, and the mission Christ gave His people.",
    "how-we-got-the-bible.html": "How we got the Bible: revelation and inspiration, inerrancy, the Old and New Testament canons, the Apocrypha, the manuscripts behind our text, English translations, and how to read Scripture well.",
    "waiting-and-uncertainty.html": "What the Bible says about waiting and uncertainty: Joseph, Abraham and David waiting on God's timing, what waiting is for, and how to trust the Lord when the future is unclear.",
    "the-tongue.html": "What the Bible says about the tongue and our words: James 3, gossip, lying and harsh words, why speech reveals the heart, and how to speak words that give grace and life.",
    "friendship-and-community.html": "What the Bible says about friendship and community: David and Jonathan, Ruth and Naomi, iron sharpening iron, Jesus calling us friends, and the one-another life of the church.",
    "conflict-and-reconciliation.html": "What the Bible says about conflict and reconciliation: where quarrels come from, Jesus' steps in Matthew 18, Jacob and Esau, Paul and Mark, and how to be a peacemaker without ignoring wrong or danger.",
    "knowing-gods-will.html": "What the Bible says about knowing God's will: His revealed will in Scripture, wisdom and counsel, a renewed mind, open and closed doors, Gideon's fleece, and freedom in everyday decisions.",
    "money-and-generosity.html": "What the Bible says about money and generosity: stewardship, work and provision, debt and planning, contentment, the tithe and New Testament giving, and storing up treasure in heaven.",
    "sickness-and-healing.html": "What the Bible says about sickness and healing: illness in a fallen world, Jesus the healer, praying for healing in James 5, Paul's thorn, doctors and medicine as God's gifts, and the hope of resurrection.",
    "creation-and-the-fall.html": "Creation and the fall in Genesis 1-11: God creating by His word, the days of creation and the main views of them, the image of God, Eden, marriage, the temptation and the curse, the first gospel promise, and Adam and Christ.",
    "exodus-and-wilderness.html": "The exodus and the wilderness journey: Israel in Egypt, the call of Moses, the plagues and Passover, the Red Sea, manna, Sinai and the golden calf, the tabernacle, the spies, the bronze serpent, and how Christ fulfills the exodus.",
    "names-of-jesus.html": "The names and titles of Jesus in the Bible: Jesus, Christ, Immanuel, Son of God, Son of Man, Lord, the Word, Lamb of God, Son of David, Savior, High Priest, Prophet, King of kings, Alpha and Omega, the Last Adam and the Prince of Peace.",
    "sermon-on-the-mount.html": "The Sermon on the Mount, Matthew 5-7: the Beatitudes, salt and light, Christ fulfilling the law, anger, lust, divorce, oaths, loving enemies, giving, prayer and fasting, treasure and worry, judging, the Golden Rule and the two builders.",
    "kingdom-of-god.html": "The kingdom of God in the Bible: God's reign in the Old Testament, the promised kingdom of David's Son, Jesus' announcement that the kingdom has come near, the already and not yet, the parables, entering the kingdom, kingdom ethics, the church, seeking first the kingdom, and the kingdom still to come.",
    "worship.html": "What the Bible teaches about worship: a whole-life response to God, from the altars of the patriarchs and the tabernacle to the Psalms, worship in spirit and truth, singing, prayer and praise, gathering on the Lord's Day, giving, obedience, the danger of idolatry, and the worship of heaven.",
    "sharing-your-faith.html": "What the Bible says about sharing your faith: the Great Commission, being ready to give a reason for your hope, Philip, Paul in Athens and the woman at the well, and how to speak of Jesus with boldness and grace.",
    "parenting.html": "What the Bible says about parenting: teaching children to love God, discipline with love and without harshness, Hannah, Eli and the prodigal's father, praying for our children, and grace for parents.",
    "singleness-and-dating.html": "What the Bible says about singleness and dating: singleness as a gift, Jesus and Paul, contentment, purity, wisdom in choosing a spouse, Ruth and Boaz, and the church as family.",
    "hope.html": "What the Bible says about hope: hope as a sure anchor, hope that grows through suffering, Abraham hoping against hope, the living hope of the resurrection, and the God of hope who fills us with joy and peace.",
    "gratitude-and-joy.html": "What the Bible says about gratitude and joy: giving thanks in all circumstances, the one leper who returned, Paul's joy in prison, joy versus happiness, and the joy of the Lord as our strength.",
    "courage.html": "What the Bible says about courage: be strong and courageous, David before Goliath, Esther, Daniel and his friends, the apostles' boldness, Peter's restoration, and the God whose presence drives out fear.",
    "aging-and-finishing-well.html": "What the Bible says about aging and finishing well: God's care in old age, numbering our days, Caleb at eighty-five, Anna and Simeon, passing faith to the next generation, and facing death with hope.",
    "about.html": "How this Bible study site is made: who built it, how AI helps write the study notes and Deep Dives, and where the sources come from.",
    "attributes-of-god.html": "A study of the attributes of God — His holiness, sovereignty, omniscience, love, justice, mercy and more — and what each reveals about who He is.",
    "contact.html": "Report an issue or suggest a feature for the Bible Study site.",
    "gifts-of-the-holy-spirit.html": "A study of the gifts of the Holy Spirit in 1 Corinthians 12, Romans 12 and Ephesians 4 — what each gift is, and how it builds up the church.",
    "judges-of-israel.html": "The judges of Israel — Othniel, Ehud, Deborah, Gideon, Jephthah, Samson and the rest — deliverers God raised up in the cycle of sin, oppression and rescue.",
    "plans.html": "Follow a Bible reading plan one day at a time: the Gospels, Psalms and Proverbs, the whole Bible in a year, and more. Your place is kept on every device.",
    "privacy.html": "What this Bible study site stores about you, where it is kept, who can see it, and how to delete it.",
    "types-of-christ.html": "Old Testament people, objects and events that foreshadow Jesus Christ — the Passover Lamb, Melchizedek, Joseph, the bronze serpent and more.",
    "the-patriarchs.html": "The patriarchs of Genesis 12-50: Abraham's call and covenant, Lot and Sodom, Hagar, the binding of Isaac, Isaac and Rebekah, Jacob and Esau, Bethel and Peniel, Leah and Rachel, Judah and Tamar, Joseph, and how God's promise points to Christ.",
    "the-book-of-revelation.html": "The Book of Revelation section by section: how to read it, the risen Christ, the letters to the seven churches, the throne room and the Lamb, the seals and the four horsemen, the trumpets, the dragon and the mark of the beast, the bowls and Babylon, Christ's return, the thousand years, and the new creation.",
    "samuel-saul-and-david.html": "Samuel, Saul and David in 1 and 2 Samuel: Hannah's prayer, God's call to Samuel, Israel's demand for a king, Saul's fall, David and Goliath, David and Jonathan, David sparing Saul, the medium of Endor, God's covenant with David, Mephibosheth, Bathsheba and Nathan, Absalom, and the Son of David who is Christ.",
    "the-wisdom-books.html": "The Wisdom Books of the Bible: Job's suffering and God's answer from the whirlwind, the Psalms as Israel's prayer book, the fear of the LORD in Proverbs, Ecclesiastes and a time for everything, the Song of Songs, and Christ the wisdom of God.",
    "joshua-and-the-promised-land.html": "Joshua and the conquest of Canaan: be strong and courageous, Rahab and the spies, crossing the Jordan, Jericho, Achan and Ai, the Gibeonites, the sun standing still, the hard questions about the conquest, Caleb, the cities of refuge, and Joshua as a picture of Jesus.",
    "return-from-exile.html": "The return from exile in Ezra, Nehemiah, Esther, Haggai, Zechariah and Malachi: Cyrus's decree, the second temple, Esther's courage, Ezra the scribe, Nehemiah's prayer and the rebuilt wall, revival under the Word, and the silent years before Christ.",
    "the-book-of-acts.html": "The Book of Acts section by section: the ascension, Pentecost, the lame man healed, Ananias and Sapphira, Stephen, Philip, Saul's conversion, Peter and Cornelius, Paul's journeys, his trials, the shipwreck and Rome.",
    "the-letters-of-paul.html": "The thirteen letters of Paul one by one, from Romans to Philemon: how they fit the story of Acts, when and why each was written, its big idea, outline, key verses and how to read it today, Paul's gospel in brief, and why Hebrews is not on the list.",
    "heroes-of-faith.html": "The heroes of faith in Hebrews 11: what faith is, and the faith of Abel, Enoch, Noah, Abraham, Sarah, Isaac, Jacob, Joseph, Moses, Rahab, Gideon, Barak, Samson, Jephthah, David, Samuel and the prophets, those who suffered, and Jesus the founder and perfecter of our faith.",
    "advent-and-the-incarnation.html": "Advent and the incarnation: the promises of a coming Savior, the long wait, Zechariah and Elizabeth, the annunciation and Mary's song, Joseph, the birth in Bethlehem, the shepherds, Simeon and Anna, the Magi, the Word made flesh, why God became man, and waiting for Christ's return.",
    "law-and-grace.html": "Law and grace in the Bible: what the Law was for, moral, ceremonial and civil law, how the Law shows our sin and cannot save, Christ fulfilling the Law, grace defined, why grace is not license, how grace teaches, legalism, the law written on the heart, and living under grace today.",
    "holiness-and-sanctification.html": "Holiness and sanctification: God's holiness, the three tenses of salvation, positional and progressive holiness, union with Christ, putting off and putting on, the Spirit and the flesh, the means of grace, fighting sin, slow growth, holiness without legalism, and glorification.",
    "assurance-of-salvation.html": "Assurance of salvation: how a Christian can know, assurance resting on Christ's work and God's promises, the witness of the Spirit, the fruit of a changed life, false assurance, weak assurance, whether salvation can be lost, and resting in Christ.",
    "baptism-and-the-lords-supper.html": "Baptism and the Lord's Supper: where they come from, what they mean, whether baptism saves, whether to be baptized, how Passover became the Supper, how to examine yourself, and practical questions about the table.",
    "reasons-to-believe.html": "Reasons to believe: evidence for God from the world and the conscience, Jesus in history, whether the Gospels can be trusted, the resurrection, why God allows suffering, hard questions, and how to answer a friend with gentleness.",
    "divorce-and-separation.html": "What the Bible says about divorce and separation: God's design for marriage, the grounds Scripture gives, where Christians differ, safety from abuse, healing after divorce, and caring for children.",
    "church-history.html": "Church history from Pentecost to today: the apostolic church, the martyrs, the creeds and councils, Augustine, monks and missionaries, the Great Schism, the medieval church, the Reformation, the Puritans, the Great Awakenings, the modern missions movement and the global church, with a timeline and a map of the gospel's early spread.",
    "heroes-of-church-history.html": "Heroes of church history from Polycarp to Billy Graham: the stories of Athanasius, Augustine, Patrick, Wycliffe, Hus, Luther, Tyndale, Calvin, Knox, Bunyan, Edwards, Whitefield, Wesley, Carey, the Judsons, Spurgeon, Hudson Taylor, Müller, Moody, Fanny Crosby, Amy Carmichael, Bonhoeffer, Corrie ten Boom, C.S. Lewis and the Elliots, with what God did through them and a lesson from each.",
    "denominations.html": "Christian denominations explained fairly: what nearly all Christians share, why the church divided, and what Catholic, Orthodox, Lutheran, Reformed, Anglican, Anabaptist, Baptist, Methodist, Pentecostal and non-denominational churches believe about authority, salvation, baptism, the Lord's Supper and church government.",
    "the-crusades.html": "The Crusades, told honestly: the Muslim conquests and the Byzantine appeal that came before, the First Crusade and the fall of Jerusalem, the crusader states, Saladin and the later crusades, the sack of Constantinople, crusades within Europe, what went wrong by Scripture's standard, common myths on both sides, and how Christians can answer the objection today.",
    "study-path-2027.html": "A month-by-month 2027 study path: read the Bible in a year in chronological order and pick up the topical, life and church-history studies that match each month's reading, with the dates for Lent, Easter, Pentecost, Reformation Day, Thanksgiving and Advent.",
    "caring-for-aging-parents.html": "What the Bible says about caring for aging parents: honoring father and mother at every age, hard decisions about care, caregiver burnout, sibling tension, difficult histories, spiritual care at the end of life, and the grief that follows.",
    "infertility-and-pregnancy-loss.html": "What the Bible says about infertility, miscarriage and stillbirth: the God who sees, Hannah, Sarah, Rachel and Elizabeth, permission to lament, hope in Christ, and how husbands, couples, friends and the church can walk through this grief.",
    "job-loss-and-career-change.html": "What the Bible says about losing a job and changing careers: God as provider, identity apart from work, Joseph's and Ruth's seasons of loss, anxiety and waiting, a wise job search, and how to help a friend.",
    "technology-and-social-media.html": "What the Bible says about technology, screens and social media: stewarding time, guarding the heart and eyes, comparison, words online, purity, and wise boundaries for families and kids.",
    "life-of-jesus.html": "The life of Jesus in the Gospels: His genealogy and birth, childhood, baptism and temptation, the Galilean ministry, Peter's confession, the Transfiguration, Zacchaeus, the greatest commandment, the High Priestly Prayer and the Ascension.",
    "spiritual-dryness.html": "What the Bible says about spiritual dryness: when God feels distant and prayer feels empty, how Psalm 42, Psalm 13 and Elijah point us to God's faithful presence.",
    "perfectionism.html": "What the Bible says about perfectionism and performance: why we can never earn God's approval, what Jesus meant by be perfect, and how grace frees us to work hard without fear.",
    "church-hurt.html": "What the Bible says about church hurt: betrayal by fellow believers, God's anger at abusive shepherds, when to forgive and when to seek help or leave, and finding healing in Christ and His church.",
    "honesty-and-integrity.html": "What the Bible says about honesty and integrity: being the same person in private and public, honest work and honest numbers, and how Christ makes liars truthful.",
    "seven-sayings-from-the-cross.html": "The seven sayings of Jesus from the cross, one by one: Father, forgive them; today in paradise; behold your son; why have you forsaken me; I thirst; it is finished; into your hands.",
    "encounters-with-jesus.html": "How Jesus met Nicodemus, the woman at the well, the rich young ruler, Mary and Martha, the Syrophoenician woman, the Emmaus travelers, Thomas and Peter, and brought each to a decision about Himself.",
    "hard-sayings-of-jesus.html": "Hard sayings of Jesus explained: hating father and mother, letting the dead bury the dead, not peace but a sword, the other cheek, the unforgivable sin, eating His flesh, and this generation.",
    "the-apostles-creed.html": "The Apostles' Creed line by line: where it came from, what each article confesses, the Scripture behind it, and the debated line about Christ's descent to the dead, explained for Bible study.",
}

FENCE = re.compile(r"\n?[ \t]*<!-- seo -->.*?<!-- /seo -->", re.S)
CHAPTER = re.compile(r"^[1-3]?[a-z]+\d+\.html$")


def clip(text, limit=MAX_DESC):
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    cut = text[:limit - 1]
    cut = cut[:cut.rfind(" ")].rstrip(",;:—- ")
    return cut + "…"


def chapter_description(h):
    m = re.search(r'id="tab-summary">\s*<h3>Summary</h3>\s*<p>(.*?)</p>', h, re.S)
    if not m:
        return None
    t = html.unescape(re.sub(r"<[^>]*>", "", m.group(1)))
    t = re.sub(r"\s*\((?:vv?\.|verses?)\s*[\d,:\s–-]+[a-c]?\)", "", t)
    return clip(t)


def attr(s):
    return html.escape(s, quote=True)


def share_card(name):
    """The page's own 1200x630 card in site/share/ (make_cards.py); a chapter page
    uses its book's card; anything else gets the default."""
    stem = name[:-5]
    share = os.path.join(DOCS, "site", "share")
    if stem != "default" and os.path.exists(os.path.join(share, stem + ".png")):
        return stem
    m = re.match(r"^(.+?)\d+$", stem)
    if m and os.path.exists(os.path.join(share, f"book-{m.group(1)}.png")):
        return f"book-{m.group(1)}"
    return "default"


def block(name, h, domain):
    title = html.unescape(re.search(r"<title>(.*?)</title>", h, re.S).group(1)).strip()
    desc = PAGE_DESCRIPTIONS.get(name) or chapter_description(h)
    if not desc:
        return None
    url = f"https://{domain}/" + ("" if name == "index.html" else name)
    lines = [
        "<!-- seo -->",
        f'<meta name="description" content="{attr(desc)}">',
        f'<link rel="canonical" href="{url}">',
        f'<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{SITE_NAME}">',
        f'<meta property="og:title" content="{attr(title)}">',
        f'<meta property="og:description" content="{attr(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="https://{domain}/site/share/{share_card(name)}.png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        "<!-- /seo -->",
    ]
    return "\n    ".join(lines)


def main():
    check = "--check" in sys.argv
    domain = open(os.path.join(DOCS, "CNAME")).read().strip()
    changed, missing, urls = 0, [], []
    for path in sorted(glob.glob(os.path.join(DOCS, "*.html"))):
        name = os.path.basename(path)
        h = open(path, encoding="utf-8").read()
        b = block(name, h, domain)
        if b is None:
            missing.append(name)
            continue
        if name != "404.html":
            urls.append(f"https://{domain}/" + ("" if name == "index.html" else name))
        stripped = FENCE.sub("", h)
        new = re.sub(r"(</title>)", r"\1\n    " + b.replace("\\", r"\\"), stripped, count=1)
        if new != h:
            changed += 1
            if not check:
                open(path, "w", encoding="utf-8").write(new)

    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
               + "</urlset>\n")
    robots = f"User-agent: *\nAllow: /\n\nSitemap: https://{domain}/sitemap.xml\n"
    for fname, content in (("sitemap.xml", sitemap), ("robots.txt", robots)):
        p = os.path.join(DOCS, fname)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old != content:
            changed += 1
            if not check:
                open(p, "w", encoding="utf-8").write(content)

    print(f"{len(urls)} URLs in sitemap, {changed} file(s) {'to change' if check else 'changed'}")
    if missing:
        print("no description for: " + ", ".join(missing))


if __name__ == "__main__":
    main()
