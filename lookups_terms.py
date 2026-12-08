"""Groups & titles, money/measures/customs, and feasts & holy days for the pop-ups
(build_lookups.py). Written with AI help.

Each entry:
  n      the card's title
  b      two or three sentences: who or what, and why it matters for reading the passage
  x      optional one-line "in today's terms" or "where it comes from" note
  forms  spellings to match in the text, across the ESV, BSB, KJV, ASV, NET and WEB
  case   True when the form is a proper name and must match its capital (Pharisees);
         common nouns match any case (denarius, Denarius)

  nt     True when the card only makes sense in the New Testament (Magi, synagogue, denarius),
         so it is not linked in Old Testament chapters

A form is only linked once per verse, and the longest form wins where two overlap
("chief priests" before "priests").
"""

GROUPS = {
    "pharisees": {"nt": True, "n": "Pharisees", "case": True,
        "forms": ["Pharisees", "Pharisee", "Pharisees’", "Pharisees'"],
        "b": "A lay movement devoted to keeping the law of Moses in daily life, including the oral traditions of the elders about Sabbath, tithing and purity. "
             "Respected by ordinary people, they clashed with Jesus over what the law was for. Nicodemus, Gamaliel and Paul were Pharisees."},
    "sadducees": {"nt": True, "n": "Sadducees", "case": True, "forms": ["Sadducees", "Sadducee"],
        "b": "The wealthy priestly party that ran the temple and worked with Rome. They accepted only the five books of Moses as binding and denied the resurrection and angels, "
             "which is why they tried to trap Jesus with a riddle about seven husbands."},
    "scribes": {"nt": True, "n": "Scribes (teachers of the law)", "forms": ["scribes", "scribe", "teachers of the law", "teacher of the law", "lawyers", "lawyer", "experts in the law", "expert in the law"],
        "b": "Professional students and teachers of the law of Moses, who copied it, interpreted it and ruled on how to keep it. Most were Pharisees. "
             "'Lawyer' in the Gospels means the same kind of man, not a courtroom advocate."},
    "chief_priests": {"n": "Chief priests", "forms": ["chief priests", "chief priest", "high priests", "ruling priests"],
        "b": "The high priest and the leading men of the few families who held that office, who controlled the temple and its treasury. "
             "Mostly Sadducees, they led the move to have Jesus killed."},
    "high_priest": {"n": "High priest", "forms": ["high priest", "high priest’s", "high priest's"],
        "b": "Israel's chief priest, who alone entered the Most Holy Place once a year on the Day of Atonement. In Jesus' day Rome appointed and removed him; "
             "Hebrews presents Jesus as the great high priest who offered himself once for all."},
    "sanhedrin": {"nt": True, "n": "The council (Sanhedrin)", "forms": ["Sanhedrin", "council", "Council"],
        "b": "The ruling council of 71 in Jerusalem, chaired by the high priest and made up of chief priests, elders and scribes. Under Rome it judged Jewish law "
             "but could not carry out executions, which is why Jesus was taken to Pilate."},
    "herodians": {"nt": True, "n": "Herodians", "case": True, "forms": ["Herodians"],
        "b": "Supporters of the Herod family's rule under Rome. Normally rivals of the Pharisees, they joined them to trap Jesus over paying taxes to Caesar."},
    "zealots": {"nt": True, "n": "Zealots", "case": False, "forms": ["Zealot", "Zelotes"],
        "b": "Jews zealous for God's law, some of whom wanted to drive out Rome by force; the movement led to the war that destroyed Jerusalem in AD 70. "
             "One of the Twelve was 'Simon the Zealot.'"},
    "samaritans": {"nt": True, "n": "Samaritans", "case": True, "forms": ["Samaritans", "Samaritan", "Samaritan’s"],
        "b": "The people of Samaria between Judea and Galilee, descended from Israelites who mixed with peoples Assyria settled there. They worshiped on Mount Gerizim with only the books of Moses. "
             "Jews and Samaritans despised each other, which is the sting of the Good Samaritan and the woman at the well."},
    "tax_collectors": {"nt": True, "n": "Tax collectors", "forms": ["tax collectors", "tax collector", "tax-collectors", "tax-collector", "publicans", "publican"],
        "b": "Jews who bought the right to collect tolls and customs for Rome or Herod and kept whatever they could charge above it. "
             "Seen as traitors and cheats, they were lumped with 'sinners.' Jesus ate with them and called Matthew and Zacchaeus."},
    "centurion": {"nt": True, "n": "Centurion", "forms": ["centurion", "centurions", "centurion’s", "centurion's"],
        "b": "A Roman army officer commanding about 80-100 men, the backbone of the legions. Several in the New Testament stand out for faith: the one whose servant Jesus healed, "
             "the one at the cross, and Cornelius."},
    "tribune": {"nt": True, "n": "Tribune (commander)", "forms": ["tribune", "tribunes", "chief captain", "commanding officer", "commander of the regiment", "commander of the cohort"],
        "b": "A Roman officer over a cohort of up to 1,000 men. The tribune in Jerusalem's Antonia fortress rescued Paul from the temple mob."},
    "proconsul": {"nt": True, "n": "Proconsul", "forms": ["proconsul", "proconsuls", "deputy", "deputies"],
        "b": "The governor of a Roman province run by the Senate, such as Cyprus, Achaia and Asia. Sergius Paulus and Gallio were proconsuls."},
    "governor": {"nt": True, "n": "Governor", "forms": ["governor", "governors", "governor’s", "governor's"],
        "b": "A Roman appointed by the emperor to rule a province like Judea: Pilate, Felix and Festus. He kept order, collected taxes, and alone could order an execution."},
    "caesar": {"nt": True, "n": "Caesar", "case": True, "forms": ["Caesar", "Caesar’s", "Caesar's"],
        "b": "Julius Caesar's family name, which became the title of the Roman emperors: Augustus at Jesus' birth, Tiberius during his ministry, Nero when Paul appealed to Caesar. "
             "Every Roman citizen had the right of appeal to him."},
    "levites": {"n": "Levites", "case": True, "forms": ["Levites", "Levite"],
        "b": "Members of the tribe of Levi who served at the temple as assistants to the priests, guards and musicians. Barnabas was a Levite; in the parable a Levite passed by on the other side."},
    "priests": {"n": "Priests", "forms": ["priests", "priest"],
        "b": "Descendants of Aaron who served at the altar in rotating divisions, about a week twice a year, like Zechariah. They offered sacrifices and declared lepers clean, "
             "which is why Jesus sent healed lepers to show themselves to the priest."},
    "rabbi": {"nt": True, "n": "Rabbi", "forms": ["Rabbi", "Rabboni", "rabbi"],
        "b": "'My great one,' a title of respect for a teacher of the law. Disciples used it of Jesus; Mary Magdalene called the risen Jesus 'Rabboni,' my teacher."},
    "gentiles": {"nt": True, "n": "Gentiles", "case": True, "forms": ["Gentiles", "Gentile", "Greeks"],
        "b": "All the nations other than Israel; in the New Testament 'Greeks' often means the same. Their inclusion in God's people without becoming Jews was the great question of Acts and Paul's letters."},
    "hellenists": {"nt": True, "n": "Hellenists", "case": True, "forms": ["Hellenists", "Hellenistic Jews", "Grecians", "Grecian Jews", "Greek-speaking Jews"],
        "b": "Greek-speaking Jews, many born abroad, as distinct from Aramaic-speaking Jews of Judea. Their widows' complaint led to choosing the Seven in Acts 6."},
    "god_fearers": {"nt": True, "n": "God-fearers", "forms": ["God-fearing", "devout Greeks", "who fear God", "fears God", "worshiper of God", "worshipper of God", "worshiped God"],
        "b": "Gentiles who worshiped Israel's God and attended the synagogue without being circumcised. Cornelius and Lydia were among them, and they were often the first to believe Paul's message."},
    "proselytes": {"nt": True, "n": "Proselytes", "forms": ["proselytes", "proselyte", "converts to Judaism", "convert to Judaism"],
        "b": "Gentiles who fully converted to Judaism, by circumcision, baptism and sacrifice. Proselytes were in the Pentecost crowd, and Nicolas of the Seven was one."},
    "magi": {"nt": True, "n": "Magi (wise men)", "forms": ["wise men", "Magi", "magi"],
        "b": "Scholars from the east, likely Persia or Babylon, who studied the stars. They followed a star to worship the newborn king of the Jews, "
             "while Jerusalem's own leaders did not go. Matthew does not say there were three."},
    "stoics": {"nt": True, "n": "Stoics and Epicureans", "case": True, "forms": ["Stoic", "Stoics", "Epicurean", "Epicureans"],
        "b": "The two leading philosophies Paul met in Athens. Stoics sought calm acceptance of a divine reason running through all things; Epicureans sought a quiet life free of pain and fear of the gods."},
    "nicolaitans": {"nt": True, "n": "Nicolaitans", "case": True, "forms": ["Nicolaitans", "Nicolaitanes"],
        "b": "A group in Ephesus and Pergamum whose works Jesus says he hates (Revelation 2). They seem to have taught that believers could join in idol feasts and immorality."},
    "apostles": {"nt": True, "n": "Apostles", "forms": ["apostles", "apostle"],
        "b": "'Ones sent out.' Jesus chose twelve to be with him and be sent to preach, and they became the witnesses of his resurrection. Paul was added as apostle to the Gentiles."},
    "elders_church": {"nt": True, "n": "Elders and overseers", "forms": ["overseers", "overseer", "bishops", "bishop"],
        "b": "Leaders of the local church, also called elders, who taught and shepherded it. Paul lists their qualifications in 1 Timothy 3 and Titus 1."},
    "deacons": {"nt": True, "n": "Deacons", "forms": ["deacons", "deacon"],
        "b": "'Servants,' church members appointed to practical service, a pattern seen in the Seven of Acts 6. Paul gives their qualifications in 1 Timothy 3."},
    "nazarite": {"n": "Nazirite vow", "forms": ["Nazirite", "shaved his head", "cut his hair", "under a vow", "taken a vow", "had a vow"],
        "b": "A vow of special devotion to God for a set time (Numbers 6): no wine, no haircut, no contact with the dead, ended with an offering and shaving the head. "
             "Paul took such a vow in Corinth and paid for four men's offerings in Jerusalem."},
}

MEASURES = {
    "denarius": {"nt": True, "n": "Denarius", "forms": ["denarius", "denarii", "denarii’", "penny", "pence", "pennyworth", "days’ wages", "days' wages", "day’s wages", "day's wages", "a day’s wage", "a day's wage", "silver coin"],
        "b": "A Roman silver coin with the emperor's image, the usual pay for a day's labor, as in the parable of the vineyard workers. Jesus held one up and said, 'Render to Caesar...'",
        "x": "About a day's wage for a laborer. KJV calls it a 'penny.'"},
    "talent": {"n": "Talent", "forms": ["talent", "talents"],
        "b": "Not a coin but a weight of silver or gold, about 75 pounds. In the parable of the unforgiving servant, ten thousand talents was a deliberately impossible debt.",
        "x": "About 6,000 denarii, roughly 20 years' wages."},
    "mina": {"nt": True, "n": "Mina", "forms": ["mina", "minas", "minae"],
        "b": "A weight of silver worth 100 denarii, the sum each servant receives in Jesus' parable in Luke 19.", "x": "About 100 days' wages; KJV says 'pound.'"},
    "lepton": {"nt": True, "n": "Small copper coins (lepta)", "forms": ["small copper coins", "two small copper coins", "copper coins", "mites", "mite", "lepta", "very small copper coins"],
        "b": "The smallest Jewish coin. The widow put two into the temple treasury, all she had to live on, and Jesus said she gave more than all the rich.",
        "x": "Two lepta made a quadrans, 1/64 of a day's wage."},
    "quadrans": {"nt": True, "n": "Quadrans (penny)", "forms": ["quadrans", "farthing", "farthings", "last penny"],
        "b": "The smallest Roman coin, a quarter of an as. Jesus warns of paying the debt down to the last one, and the widow's two lepta together made one.", "x": "1/64 of a denarius."},
    "assarion": {"nt": True, "n": "As (assarion)", "forms": ["assarion coin", "assarion", "assaria coins", "assaria"],
        "b": "A small Roman bronze coin, the as, the base unit the other Roman coins were counted in. Two sparrows sold for one, five for two, yet not one is forgotten by God.",
        "x": "1/16 of a denarius, about half an hour's wage. Worth four quadrans."},
    "shekel": {"n": "Shekel", "forms": ["shekel", "shekels", "stater", "piece of money", "four-drachma coin", "two-drachma tax", "two-drachma", "drachma", "drachmas", "tribute money"],
        "b": "The standard weight of silver, about 0.4 oz (11 g), used to price everything from land to slaves before coins existed. By Jesus' day it was also a coin; the yearly temple tax was half a shekel (the 'two-drachma tax'), and Peter found a shekel in a fish's mouth to pay it for himself and Jesus.",
        "x": "A shekel (stater) was about four days' wages."},
    "thirty_silver": {"n": "Thirty pieces of silver", "forms": ["thirty pieces of silver", "thirty silver coins", "pieces of silver"],
        "b": "Judas' price for betraying Jesus, the price the law set for a gored slave (Exodus 21:32). Zechariah had used the same sum for the wage paid to God's rejected shepherd.",
        "x": "Probably 30 shekels, about four months' wages."},
    "cubit": {"n": "Cubit", "forms": ["cubit", "cubits"],
        "b": "The length from elbow to fingertip, the standard unit for building. 'Which of you can add a single cubit to his span of life?'", "x": "About 18 inches (45 cm)."},
    "stadia": {"nt": True, "n": "Stadia (furlongs)", "forms": ["stadia", "stadion", "furlongs", "furlong"],
        "b": "A Greek measure of distance, the length of a race track. Bethany was 15 stadia from Jerusalem; the New Jerusalem measures 12,000.", "x": "About 600 feet; 8 make a Roman mile."},
    "sabbath_journey": {"nt": True, "n": "A Sabbath day's journey", "forms": ["Sabbath day’s journey", "Sabbath day's journey", "sabbath day’s journey", "sabbath day's journey", "Sabbath day’s walk", "Sabbath day's walk"],
        "b": "The farthest the rabbis allowed a person to walk on the Sabbath, from the distance between the ark and the camp. The Mount of Olives was this far from Jerusalem.",
        "x": "About 2,000 cubits, roughly two-thirds of a mile."},
    "fathom": {"n": "Fathom", "forms": ["fathoms", "fathom"],
        "b": "A sailor's depth measure, the span of outstretched arms, used as Paul's ship sounded its way toward Malta.", "x": "About 6 feet."},
    "measure_grain": {"n": "Measure (of flour or grain)", "forms": ["measures of flour", "measures of meal", "measures of wheat", "measures of barley", "measure of wheat", "measure of barley", "quart of wheat", "quarts of barley"],
        "b": "Dry measures for flour and grain. Three measures of flour in the parable of the leaven would make bread for about a hundred people; in Revelation a day's wage buys a single quart of wheat, famine prices."},
    "hours": {"nt": True, "n": "Telling the time", "forms": ["third hour", "sixth hour", "ninth hour", "eleventh hour", "seventh hour", "tenth hour", "fourth watch", "third watch", "second watch", "about noon", "about three in the afternoon", "about nine in the morning"],
        "b": "Jews and Romans counted the day's twelve hours from sunrise, about 6 a.m. So the third hour is about 9 a.m., the sixth noon, the ninth 3 p.m. The night was divided into four watches; the fourth ran from about 3 to 6 a.m."},
    "synagogue": {"nt": True, "n": "Synagogue", "forms": ["synagogue", "synagogues", "synagogue’s", "synagogue's"],
        "b": "The local Jewish meeting house for Scripture reading, prayer and teaching on the Sabbath, run by elders and a 'ruler.' Jesus taught in them, and Paul always began in the synagogue in a new city."},
    "betrothal": {"n": "Betrothal", "forms": ["betrothed", "pledged to be married", "espoused", "pledged in marriage", "promised in marriage"],
        "b": "A binding engagement, made by contract and lasting about a year before the wedding, that could only be ended by divorce. That is why Joseph, betrothed to Mary, planned to divorce her quietly."},
    "phylacteries": {"n": "Phylacteries and tassels", "forms": ["phylacteries", "tassels", "fringes", "fringe", "borders of their garments", "edge of his garment", "fringe of his garment", "hem of his garment", "border of his garment"],
        "b": "Small leather boxes holding Scripture verses, bound on the forehead and arm at prayer, and blue-corded tassels on a cloak's corners (Numbers 15), both reminders of God's commands. "
             "Jesus criticized making them large for show; the sick woman touched the tassel of his cloak."},
    "leprosy": {"n": "Leprosy", "forms": ["leprosy", "leper", "lepers", "leprous"],
        "b": "Biblical 'leprosy' covered a range of skin diseases that made a person ritually unclean (Leviticus 13-14). They lived outside towns and called 'Unclean!' Jesus touched them, and sent them to the priest to be declared clean."},
    "corban": {"n": "Corban", "forms": ["Corban", "corban", "a gift to God", "devoted to God", "given to God"],
        "b": "Hebrew for an offering dedicated to God. Some used the vow to declare their money 'Corban' so it could not go to support their parents; Jesus said this voided God's command."},
    "anointing": {"n": "Anointing with oil", "forms": ["anointed", "anoint", "anointing"],
        "b": "Pouring oil on a person: to honor a guest, to treat the sick, to prepare a body for burial, or to set apart a king or priest. 'Messiah' and 'Christ' both mean 'Anointed One.'"},
    "crucifixion": {"nt": True, "n": "Crucifixion", "forms": ["crucify", "crucified", "crucifixion", "cross"],
        "b": "Rome's most shameful execution, reserved for slaves and rebels: nailed or tied to a cross, often after flogging, the victim died slowly of exhaustion and suffocation. "
             "The law said anyone hanged on a tree was cursed, which Paul says Christ became for us (Galatians 3:13)."},
    "scourging": {"nt": True, "n": "Flogging (scourging)", "forms": ["scourged", "scourge", "flogged", "flog", "scourging", "flogging", "whipped", "lashes", "forty lashes less one"],
        "b": "Roman flogging used a whip of leather thongs weighted with bone or metal, and often came before crucifixion. Jewish synagogue punishment was 39 lashes; Paul received it five times."},
    "sackcloth": {"n": "Sackcloth and ashes", "forms": ["sackcloth", "sackcloth and ashes"],
        "b": "Rough goat-hair cloth worn with ashes on the head as a sign of mourning or repentance. Jesus said Tyre and Sidon would have repented in sackcloth and ashes."},
    "millstone": {"n": "Millstone", "forms": ["millstone", "great millstone", "mill"],
        "b": "A heavy round stone for grinding grain; a donkey turned the large ones. Jesus said it would be better to drown with one around your neck than cause a little one to stumble."},
    "wineskins": {"n": "Wineskins", "forms": ["wineskins", "wineskin", "old wineskins", "new wineskins", "fresh wineskins"],
        "b": "Whole goat skins sewn up to hold wine. New wine still fermenting would burst an old, stiff skin, so 'new wine into fresh wineskins.'"},
    "yoke": {"n": "Yoke", "forms": ["yoke", "yoked"],
        "b": "A wooden beam joining two animals to pull a plow, and a picture of obedience to a master or to a teacher's way of keeping the law. 'My yoke is easy, and my burden is light.'"},
    "threshing": {"n": "Threshing and winnowing", "forms": ["winnowing fork", "threshing floor", "threshing-floor", "fan is in his hand", "threshing", "chaff"],
        "b": "After harvest, grain was beaten loose on a hard floor, then tossed into the wind with a fork so the chaff blew away. John the Baptist pictured the Messiah's judgment this way."},
    "tithe": {"n": "Tithe", "forms": ["tithe", "tithes", "tithing", "give a tenth", "gave a tenth", "a tenth of all"],
        "b": "Giving a tenth of crops and income to God for the Levites, the poor and the temple. Pharisees tithed even garden herbs; Jesus said they neglected justice, mercy and faithfulness."},
    "circumcision": {"n": "Circumcision", "forms": ["circumcision", "circumcised", "circumcise", "uncircumcised", "uncircumcision"],
        "b": "The sign of God's covenant with Abraham, done on Jewish boys at eight days old. Whether Gentile believers had to be circumcised was the great argument of Acts 15 and Galatians."},
    "praetorium": {"nt": True, "n": "Praetorium", "forms": ["Praetorium", "praetorium", "governor’s headquarters", "governor's headquarters", "palace guard", "imperial guard", "Praetorian Guard", "common hall", "judgment hall"],
        "b": "The Roman governor's headquarters; in Jerusalem, where Pilate judged Jesus. In Philippians it means the emperor's elite guard in Rome, who all learned why Paul was in chains."},
    "manger": {"nt": True, "n": "Manger and inn", "forms": ["manger", "swaddling cloths", "swaddling clothes", "no place for them in the inn", "no room for them in the inn", "no room in the inn"],
        "b": "A manger is a feeding trough for animals. 'Inn' probably means the guest room of a family house; animals were often kept in the lower level or a cave, so Jesus was laid where the animals ate."},
    "washing": {"nt": True, "n": "Ritual washing", "forms": ["wash their hands", "unwashed hands", "washing of hands", "washings", "ceremonial washing", "purification"],
        "b": "Pharisees washed hands, cups and pots before eating to stay ritually clean, by the tradition of the elders. Jesus said defilement comes from the heart, not unwashed hands."},
    "mustard_seed": {"nt": True, "n": "Mustard seed", "forms": ["mustard seed", "grain of mustard seed", "mustard"],
        "b": "Proverbially the smallest seed a Galilean farmer sowed, growing into a shrub over six feet tall. Jesus used it for the kingdom's small start and for small faith."},
}

FEASTS = {
    "passover": {"n": "Passover", "forms": ["Passover", "passover", "Passover lamb"],
        "b": "The spring feast remembering the night God's judgment passed over Israel's houses marked with a lamb's blood, and freed them from Egypt. "
             "Jesus was crucified at Passover; Paul says 'Christ, our Passover lamb, has been sacrificed.'"},
    "unleavened": {"n": "Feast of Unleavened Bread", "forms": ["Feast of Unleavened Bread", "Unleavened Bread", "unleavened bread", "feast of unleavened bread", "Days of Unleavened Bread"],
        "b": "The seven days right after Passover, when no yeast was eaten, remembering Israel leaving Egypt in haste. Paul uses yeast for sin and calls believers to be a new, unleavened batch."},
    "pentecost": {"n": "Pentecost (Feast of Weeks)", "forms": ["Pentecost", "day of Pentecost"],
        "b": "The harvest festival fifty days after Passover ('Pentecost' means fiftieth), when the firstfruits of the wheat were offered. On this day the Spirit was poured out and about 3,000 believed."},
    "tabernacles": {"n": "Feast of Booths (Tabernacles)", "forms": ["Feast of Booths", "Feast of Tabernacles", "feast of tabernacles", "Tabernacles", "Booths", "Festival of Shelters"],
        "b": "The autumn harvest feast when Israel lived in shelters for a week, remembering the wilderness. Water was poured at the altar and great lamps lit the temple, the setting for Jesus' 'rivers of living water' and 'I am the light of the world' (John 7-8)."},
    "dedication": {"nt": True, "n": "Feast of Dedication (Hanukkah)", "forms": ["Feast of Dedication", "feast of the dedication", "Festival of Dedication"],
        "b": "The winter feast remembering the temple's rededication in 164 BC after the Maccabees drove out the Syrian king who had defiled it. Jesus walked in Solomon's Portico at this feast (John 10)."},
    "atonement": {"n": "Day of Atonement", "case": True, "forms": ["the Fast", "Day of Atonement", "day of atonement"],
        "b": "Israel's most solemn day in the autumn, a day of fasting when the high priest entered the Most Holy Place with blood for the people's sins. Hebrews 9 shows Christ entering heaven itself. "
             "In Acts 27:9 'the Fast' dates the voyage to late September or October, when sailing turned dangerous."},
    "sabbath": {"n": "Sabbath", "forms": ["Sabbath", "sabbath", "Sabbaths", "sabbath day", "Sabbath day"],
        "b": "The seventh day, from Friday sunset to Saturday sunset, set apart for rest and worship, remembering creation and the exodus. "
             "Much of the conflict with the Pharisees was over healing on the Sabbath; Jesus said he is Lord of it."},
    "preparation": {"nt": True, "n": "Day of Preparation", "forms": ["day of Preparation", "Day of Preparation", "day of preparation", "Preparation Day", "the Preparation", "preparation day"],
        "b": "Friday, the day to get ready for the Sabbath, when no work could be done. Jesus died on the day of Preparation, so his body had to be buried before sunset."},
    "firstfruits": {"n": "Firstfruits", "forms": ["firstfruits", "first fruits", "firstfruit", "first-fruits"],
        "b": "The first and best of the harvest, offered to God as a pledge that the whole harvest belonged to him. Paul calls the risen Christ the firstfruits of those who have died."},
    "feast_general": {"nt": True, "n": "The feast", "forms": ["the Feast", "a feast of the Jews", "feast of the Jews"],
        "b": "Three times a year every Jewish man was to appear before the Lord: Passover, Pentecost and Booths. Jerusalem swelled with pilgrims, and John's Gospel is built around Jesus' visits at these feasts."},
}


# Verses where a common coin word ("penny", "farthing") means a different coin than it
# usually does, keyed by page and verse. These win over the chapter-wide match.
VERSE_TERMS = {
    "matthew10": {29: [("m", "assarion", ["assarion coin", "penny", "farthing"])]},
    "luke12": {6: [("m", "assarion", ["assaria coins", "pennies", "farthings", "pence"])],
               59: [("m", "lepton", ["very last penny", "very last mite", "very last cent"])]},
    "mark12": {42: [("m", "quadrans", ["quadrans coin", "farthing", "penny"])]},
}


def all_terms():
    for kind, table in (("g", GROUPS), ("m", MEASURES), ("f", FEASTS)):
        for tid, t in table.items():
            yield kind, tid, t


def entry(kind, tid, t):
    return {"n": t["n"], "b": t["b"], "x": t.get("x", "")}
