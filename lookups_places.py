"""Place entries for the pop-ups (build_lookups.py).

Most notes come from mapgeo_places.py, the gazetteer behind the Map & Geography
tab, so a place reads the same in both. Places the gazetteer does not have get a
note here, keyed by Theographic slug. Written with AI help, geography first, in
the gazetteer's style.
"""

# Theographic slug -> gazetteer key, where matching by name would pick the wrong place.
GAZ_KEY = {
    "antioch_69": "pisidian_antioch", "antioch_68": "antioch", "philadelphia_941": "philadelphia_asia",
    "golgotha_487": "calvary", "sea_of_tiberias_1034": "sea_of_galilee", "jordan_653": "jordan_river",
    "mount_sinai_855": "sinai", "salamis_1016": "salamis_cyprus", "caesarea_266": "caesarea",
}
# Same name as a gazetteer place, but a different place.
NOT_GAZ = {"bethany_187", "ephraim_401"}

# Spellings to match beyond the dataset's own names, by Theographic slug.
EXTRA_FORMS = {
    "coos_308": ["Cos", "Coos", "Kos"], "phenice_945": ["Phoenix", "Phenice"], "clauda_280": ["Cauda", "Clauda"],
    "adria_30": ["Adriatic", "Adria"], "appii_forum_427": ["Forum of Appius", "Appii forum", "Appius"],
    "mitylene_808": ["Mitylene", "Mytilene"], "magadan_753": ["Magadan", "Magdala"],
    "skull_1154": ["Place of a Skull", "Place of the Skull", "The Skull", "Skull"],
    "place_1153": ["Place of a Skull", "Place of the Skull"],
    "pavement_1155": ["The Stone Pavement", "Stone Pavement", "Pavement"],
    "straight_1112": ["Straight"], "beautiful_gate_163": ["Beautiful Gate", "Beautiful"],
    "solomons_portico_1109": ["Solomon’s Portico", "Solomon's Portico", "Solomon’s Colonnade", "Solomon's Colonnade", "Solomon’s porch", "Solomon's porch"],
    "akeldama_43": ["Akeldama", "Aceldama", "Hakeldama"], "bethesda_205": ["Bethesda", "Bethzatha", "Bethsaida"],
    "areopagus_87": ["Areopagus", "Mars Hill", "Mars’ hill", "Mars' hill"],
    "lasea_717": ["Lasea", "Lasaea"], "ituraea_604": ["Ituraea", "Iturea"],
}
SKIP = {"south_1110", "gog_484", "magog_754", "holy_place_575"}

# Theographic slug -> (name, note, modern)
NOTES = {
    "sodom_1107": ("Sodom", "A city near the south end of the Dead Sea, destroyed with Gomorrah for its wickedness in Abraham's day. Jesus and the apostles use it as the byword for judgment, and say some will fare worse than Sodom. Its exact site is debated.", "south end of the Dead Sea (disputed)"),
    "gomorrah_489": ("Gomorrah", "Sodom's sister city by the Dead Sea, destroyed with it by fire from heaven. The two names together stand for complete judgment.", "south end of the Dead Sea (disputed)"),
    "cyrene_317": ("Cyrene", "A Greek city on the North African coast with a large Jewish community. Simon who carried Jesus' cross came from here, and men of Cyrene first preached to Gentiles in Antioch.", "Shahhat, Libya"),
    "pamphylia_918": ("Pamphylia", "A coastal plain on the south coast of Asia Minor between the Taurus Mountains and the sea. Perga was its city; John Mark left Paul here on the first journey.", "Antalya region, Turkey"),
    "italy_601": ("Italy", "The Roman heartland. Cornelius served in the 'Italian Cohort,' Aquila and Priscilla came from Italy, and Paul sailed for Italy as a prisoner.", "Italy"),
    "gennesaret_458": ("Gennesaret", "A small, fertile plain on the northwest shore of the Sea of Galilee, between Capernaum and Magdala. Crowds brought their sick to Jesus here. Luke calls the lake itself 'the lake of Gennesaret.'", "Ginosar plain, Israel"),
    "arimathea_90": ("Arimathea", "Home town of Joseph, who buried Jesus in his own tomb. Usually placed in the hills about 20 miles northwest of Jerusalem.", "probably Rentis, West Bank"),
    "siloam_1096": ("Siloam", "A pool at the southern tip of old Jerusalem, fed by Hezekiah's tunnel. Jesus sent the man born blind to wash here; the stepped pool has been excavated.", "Silwan, Jerusalem"),
    "pontus_956": ("Pontus", "A Roman province along the south shore of the Black Sea. Jews from Pontus heard Peter at Pentecost, Aquila was born there, and 1 Peter is addressed to believers there.", "northern Turkey"),
    "phrygia_946": ("Phrygia", "An inland region of western Asia Minor, crossed by Paul on his second and third journeys. Colossae, Laodicea and Hierapolis lay in it.", "west-central Turkey"),
    "lydda_741": ("Lydda", "A town on the coastal plain about 11 miles southeast of Joppa, where Peter healed Aeneas.", "Lod, Israel"),
    "areopagus_87": ("Areopagus (Mars Hill)", "A rocky hill below the Acropolis in Athens, and the name of the council that met there. Paul spoke to it about 'the unknown god.'", "Athens, Greece"),
    "alexandria_46": ("Alexandria", "Egypt's great port on the Nile Delta, founded by Alexander, with the largest Jewish community outside Judea. Apollos came from here, and grain ships from Alexandria carried Paul toward Rome.", "Alexandria, Egypt"),
    "naphtali_1284": ("Naphtali", "Tribal land west of the Sea of Galilee. Isaiah said this region in darkness would see a great light, fulfilled when Jesus made Capernaum his base.", "Upper Galilee, Israel"),
    "zebulun_1289": ("Zebulun", "Tribal land in lower Galilee, including Nazareth's hills. Matthew quotes Isaiah's promise of light to 'the land of Zebulun.'", "Lower Galilee, Israel"),
    "akeldama_43": ("Akeldama", "'Field of Blood,' a plot south of Jerusalem bought with Judas' betrayal money to bury foreigners. Traditionally placed in the Hinnom Valley.", "Hinnom Valley, Jerusalem"),
    "cappadocia_276": ("Cappadocia", "A high inland plateau in central Asia Minor. Jews from here heard Peter at Pentecost, and 1 Peter is addressed to believers here.", "central Turkey"),
    "beautiful_gate_163": ("Beautiful Gate", "A temple gate, probably the ornate bronze Nicanor Gate on the east side of the courts, where Peter and John healed a man lame from birth (Acts 3).", "Temple Mount, Jerusalem"),
    "solomons_portico_1109": ("Solomon's Portico", "A long covered colonnade along the east side of the temple courts. Jesus walked here at the Feast of Dedication, and the first believers met here.", "Temple Mount, Jerusalem"),
    "pisidia_952": ("Pisidia", "A mountainous region of southern Asia Minor north of Pamphylia. Paul crossed it to reach Antioch on the first journey.", "Isparta region, Turkey"),
    "mysia_865": ("Mysia", "A region in the northwest corner of Asia Minor. Paul passed through it to Troas after the Spirit stopped him going into Bithynia.", "northwest Turkey"),
    "bithynia_250": ("Bithynia", "A province on the south shore of the Black Sea and Sea of Marmara. The Spirit kept Paul from going there; later 1 Peter was sent to believers there.", "northwest Turkey"),
    "assos_110": ("Assos", "A port on the coast south of Troas. Paul walked there overland while his companions sailed, and joined the ship there.", "Behramkale, Turkey"),
    "spain_1111": ("Spain", "The western end of the known world. Paul hoped to visit Rome on his way to preach in Spain (Romans 15).", "Spain"),
    "arabia_80": ("Arabia", "In Galatians, the Nabatean kingdom east and south of Judea, where Paul went after his conversion. Paul also places Mount Sinai 'in Arabia.'", "Jordan / NW Saudi Arabia"),
    "magadan_753": ("Magadan", "The place on the Sea of Galilee where Jesus landed after feeding the four thousand, probably the same as Magdala on the west shore.", "near Migdal, Israel"),
    "dalmanutha_320": ("Dalmanutha", "Mark's name for the place Matthew calls Magadan, on the west shore of the Sea of Galilee. Its exact site is unknown.", "west shore of the Sea of Galilee"),
    "trachonitis_1181": ("Trachonitis", "A rugged lava-field region south of Damascus, part of Philip the tetrarch's territory (Luke 3:1).", "southern Syria"),
    "abilene_12": ("Abilene", "A small district in the Anti-Lebanon mountains northwest of Damascus, ruled by Lysanias (Luke 3:1).", "near Suk Wadi Barada, Syria"),
    "ituraea_604": ("Ituraea", "A region north of Galilee around Mount Hermon, part of Philip the tetrarch's territory (Luke 3:1).", "southern Lebanon / Golan"),
    "skull_1154": ("Golgotha, the Place of a Skull", "The place outside Jerusalem's wall where Jesus was crucified, near a road and a garden tomb. 'Golgotha' is Aramaic for skull; 'Calvary' comes from the Latin.", "Jerusalem (Church of the Holy Sepulchre, by tradition)"),
    "place_1153": ("Golgotha, the Place of a Skull", "The place outside Jerusalem's wall where Jesus was crucified, near a road and a garden tomb. 'Golgotha' is Aramaic for skull; 'Calvary' comes from the Latin.", "Jerusalem (Church of the Holy Sepulchre, by tradition)"),
    "emmaus_382": ("Emmaus", "A village about seven miles (60 stadia) from Jerusalem where the risen Jesus was recognized in the breaking of bread. Several sites claim it; none is certain.", "uncertain, west of Jerusalem"),
    "aenon_33": ("Aenon near Salim", "A place with 'plenty of water' where John baptized after Jesus' ministry began. Its name means springs; probably in the Jordan Valley south of Beth-shan.", "Jordan Valley (uncertain)"),
    "salim_1019": ("Salim", "A town near Aenon where John baptized (John 3:23). Its location is uncertain.", "Jordan Valley (uncertain)"),
    "sychar_1119": ("Sychar", "A Samaritan town beside Jacob's well at the foot of Mount Gerizim, where Jesus met the woman at the well.", "near Nablus, West Bank"),
    "sheep_gate_1070": ("Sheep Gate", "A gate in Jerusalem's north wall near the temple, through which sheep for sacrifice were brought. The pool of Bethesda was beside it.", "Jerusalem, near St. Stephen's Gate"),
    "bethesda_205": ("Pool of Bethesda", "A pool with five colonnades by the Sheep Gate in Jerusalem, where the sick waited for the water to stir. Jesus healed a man who had been ill 38 years. Its twin pools have been excavated.", "near St. Anne's Church, Jerusalem"),
    "pavement_1155": ("The Stone Pavement (Gabbatha)", "The paved court where Pilate sat on the judgment seat and handed Jesus over, probably at Herod's palace in the upper city.", "Jerusalem"),
    "gabbatha_430": ("Gabbatha", "The Aramaic name of the Stone Pavement where Pilate passed sentence on Jesus (John 19:13).", "Jerusalem"),
    "libya_730": ("Libya", "The North African coast west of Egypt around Cyrene. Jews from here were at Pentecost (Acts 2:10).", "eastern Libya"),
    "straight_1112": ("Straight Street", "The main east-west street of Damascus, where the blinded Saul waited at Judas' house. A street on the same line still runs through the old city.", "Straight Street, Damascus"),
    "seleucia_1045": ("Seleucia", "The seaport of Syrian Antioch, 16 miles away at the mouth of the Orontes. Paul and Barnabas set sail from here on the first journey.", "near Samandağ, Turkey"),
    "lycaonia_739": ("Lycaonia", "A high, dry inland region of Asia Minor with its own language. Lystra and Derbe were its towns, where crowds shouted in Lycaonian that the gods had come down.", "Konya region, Turkey"),
    "samothrace_1025": ("Samothrace", "A mountainous island in the northern Aegean where Paul's ship stopped overnight on the way to Europe.", "Samothraki, Greece"),
    "neapolis_880": ("Neapolis", "The port of Philippi, where Paul first set foot in Europe.", "Kavala, Greece"),
    "amphipolis_59": ("Amphipolis", "A city on the Via Egnatia that Paul passed through between Philippi and Thessalonica.", "Amfipoli, Greece"),
    "apollonia_76": ("Apollonia", "A town on the Via Egnatia between Amphipolis and Thessalonica, on Paul's route.", "near Apollonia, Greece"),
    "mitylene_808": ("Mitylene", "The main city of the island of Lesbos, where Paul's ship anchored on his last trip to Jerusalem.", "Mytilene, Lesbos, Greece"),
    "samos_1024": ("Samos", "An island just off the coast of Asia Minor, passed on Paul's voyage to Miletus.", "Samos, Greece"),
    "chios_296": ("Chios", "An Aegean island off the coast of Asia Minor, passed on Paul's voyage to Jerusalem.", "Chios, Greece"),
    "trogyllium_1278": ("Trogyllium", "A promontory opposite Samos where some manuscripts say Paul's ship stopped (Acts 20:15).", "Dilek Peninsula, Turkey"),
    "coos_308": ("Cos", "An island off the southwest coast of Asia Minor, a stop on Paul's voyage to Jerusalem.", "Kos, Greece"),
    "patara_924": ("Patara", "A port on the south coast of Lycia where Paul changed to a ship bound for Phoenicia.", "near Gelemiş, Turkey"),
    "ptolemais_959": ("Ptolemais", "A port on the coast north of Mount Carmel, where Paul stayed a day with believers.", "Acre (Akko), Israel"),
    "antipatris_70": ("Antipatris", "A town built by Herod on the road from Jerusalem to Caesarea. The soldiers taking Paul to Felix stopped here overnight.", "Tel Afek, Israel"),
    "adramyttium_29": ("Adramyttium", "A port in Mysia; Paul began his voyage to Rome on a ship from here.", "Edremit, Turkey"),
    "myra_864": ("Myra", "A port in Lycia where the centurion moved Paul onto an Alexandrian grain ship bound for Italy.", "Demre, Turkey"),
    "lycia_740": ("Lycia", "A mountainous coastal region of southwest Asia Minor, with the ports of Patara and Myra.", "southwest Turkey"),
    "salmone_1020": ("Salmone", "The cape at the eastern tip of Crete, rounded by Paul's ship against the wind.", "Cape Sideros, Crete"),
    "fair_havens_424": ("Fair Havens", "A small bay on Crete's south coast. Paul advised wintering there; the captain sailed on and was caught by the storm.", "Kaloi Limenes, Crete"),
    "lasea_717": ("Lasea", "A town near Fair Havens on Crete's south coast (Acts 27:8).", "south coast of Crete"),
    "phenice_945": ("Phoenix", "A harbor on Crete's south coast where the sailors hoped to winter before the storm drove them off.", "near Loutro, Crete"),
    "clauda_280": ("Cauda", "A small island south of Crete; in its shelter the crew secured the ship's boat and braced the hull.", "Gavdos, Greece"),
    "syrtis_1123": ("Syrtis", "Dangerous sandbanks off the coast of Libya that the sailors feared the storm would drive them onto.", "Gulf of Sidra, Libya"),
    "adria_30": ("Adriatic Sea", "In Paul's day the name covered the open sea between Greece, Italy and Africa, where the ship drifted fourteen nights before Malta.", "central Mediterranean"),
    "rhegium_999": ("Rhegium", "A port at the toe of Italy on the Strait of Messina, a stop on Paul's voyage to Rome.", "Reggio Calabria, Italy"),
    "appii_forum_427": ("Forum of Appius", "A market town on the Appian Way 43 miles from Rome, where believers came out to meet Paul.", "near Borgo Faiti, Italy"),
    "three_taverns_1159": ("Three Taverns", "A stop on the Appian Way about 33 miles from Rome, where more believers met Paul and he took courage.", "near Cisterna, Italy"),
    "illyricum_595": ("Illyricum", "A Roman province on the east coast of the Adriatic. Paul says he preached the gospel from Jerusalem as far as Illyricum.", "Croatia / Albania"),
    "dalmatia_321": ("Dalmatia", "The southern part of Illyricum on the Adriatic coast, where Titus had gone (2 Timothy 4:10).", "Croatian coast"),
    "nicopolis_894": ("Nicopolis", "Probably the city on Greece's west coast where Paul planned to spend a winter and asked Titus to meet him.", "near Preveza, Greece"),

    # ---------------- Genesis to Deuteronomy, Job ----------------
    "eden_354": ("Eden", "The garden God planted 'in the east' for the first man and woman, watered by a river that split into four, including the Tigris and Euphrates. After the fall, cherubim guarded the way back to the tree of life.", "unknown; Genesis points toward Mesopotamia"),
    "babel_150": ("Babel", "The city in the plain of Shinar where people built a tower to make a name for themselves, and God confused their language and scattered them. It is the same name as Babylon.", "near Hillah, Iraq"),
    "gerar_459": ("Gerar", "A Philistine town in the western Negev where Abraham, and later Isaac, passed off his wife as his sister before King Abimelech, and where Isaac's servants dug wells.", "Tel Haror, Israel (probably)"),
    "zoar_1271": ("Zoar", "A small town near Sodom that Lot begged to flee to; it was spared for his sake. Its name means 'little.'", "south end of the Dead Sea"),
    "vale_of_siddim_1218": ("Valley of Siddim", "The valley full of tar pits where the kings of Sodom and Gomorrah fought four eastern kings and lost, and Lot was carried off (Genesis 14).", "Dead Sea basin"),
    "machpelah_748": ("Cave of Machpelah", "The cave at Hebron Abraham bought from Ephron the Hittite to bury Sarah. Abraham, Isaac, Rebekah, Jacob and Leah were buried there too; Jacob made Joseph swear to carry his body home to it.", "Cave of the Patriarchs, Hebron"),
    "beer-lahai-roi_167": ("Beer-lahai-roi", "'The well of the Living One who sees me,' where the angel found the runaway Hagar and she named God 'the God who sees.' Isaac later lived nearby.", "in the Negev, location unknown"),
    "luz_737": ("Luz (Bethel)", "The old name of Bethel, where Jacob dreamed of the stairway to heaven and named the place 'house of God.'", "Beitin, West Bank"),
    "galeed_432": ("Galeed (Mizpah)", "The heap of stones Jacob and Laban set up as a witness to their covenant: 'The Lord watch between you and me.'", "in Gilead, location unknown"),
    "on_908": ("On (Heliopolis)", "The great Egyptian center of sun worship. Joseph married Asenath, daughter of its priest.", "Cairo suburbs, Egypt"),
    "pi-hahiroth_948": ("Pi-hahiroth", "Where Israel camped by the sea, hemmed in by the wilderness, when Pharaoh's army caught up with them, just before the sea was parted.", "near the Gulf of Suez (debated)"),
    "marah_765": ("Marah", "The first stop after the Red Sea, where the water was bitter until Moses threw a log into it and it became sweet. Its name means 'bitter.'", "Sinai Peninsula (uncertain)"),
    "elim_369": ("Elim", "An oasis with twelve springs and seventy palm trees where Israel camped after Marah.", "Sinai Peninsula (uncertain)"),
    "sin_1097": ("Wilderness of Sin", "The desert between Elim and Sinai where the people grumbled for food and God sent quail and the first manna (Exodus 16). Not the English word 'sin.'", "Sinai Peninsula"),
    "rephidim_996": ("Rephidim", "Where Israel quarreled for water and Moses struck the rock, and where Amalek attacked and Israel won while Moses' hands were held up.", "Sinai Peninsula (uncertain)"),
    "massah_771": ("Massah and Meribah", "'Testing' and 'quarreling': the name Moses gave Rephidim, where Israel tested the Lord, asking, 'Is the Lord among us or not?' Psalm 95 and Hebrews 3 recall it as a warning.", "Sinai Peninsula (uncertain)"),
    "meribah_782": ("Meribah", "'Quarreling.' At Meribah near Kadesh Moses struck the rock in anger instead of speaking to it, and for that he was not allowed to enter the land (Numbers 20).", "Kadesh, northern Sinai"),
    "meribah_783": ("Meribah", "'Quarreling.' At Meribah near Kadesh Moses struck the rock in anger instead of speaking to it, and for that he was not allowed to enter the land (Numbers 20).", "Kadesh, northern Sinai"),
    "taberah_1127": ("Taberah", "'Burning,' where fire from the Lord broke out on the edge of the camp when the people complained (Numbers 11).", "Sinai Peninsula (uncertain)"),
    "kibroth-hattaavah_685": ("Kibroth-hattaavah", "'Graves of craving,' where the people who craved meat were buried after God sent quail and a plague (Numbers 11).", "Sinai Peninsula (uncertain)"),
    "hazeroth_544": ("Hazeroth", "A wilderness camp where Miriam and Aaron spoke against Moses and Miriam was struck with leprosy (Numbers 12).", "Sinai Peninsula (uncertain)"),
    "paran_921": ("Wilderness of Paran", "The desert of the northern Sinai where Hagar's son Ishmael grew up and from which Moses sent the twelve spies into Canaan. Israel spent much of its forty years in and around it.", "northeastern Sinai"),
    "zin_1261": ("Wilderness of Zin", "The desert on Canaan's southern border around Kadesh, where Miriam died and the people quarreled for water at Meribah.", "northern Negev / Sinai"),
    "brook_eshcol_1202": ("Valley of Eshcol", "'Cluster,' near Hebron, where the spies cut a cluster of grapes so big two men carried it on a pole.", "near Hebron"),
    "hormah_580": ("Hormah", "'Destruction,' where Israel was routed when they tried to enter Canaan against God's word, and later won a victory over the Canaanites.", "northern Negev"),
    "mount_hor_842": ("Mount Hor", "A mountain on the border of Edom where Aaron died. Moses stripped Aaron's priestly garments and put them on his son Eleazar there.", "near Petra, Jordan (traditional)"),
    "river_of_arnon_1225": ("Arnon River", "A deep canyon running into the Dead Sea from the east, the border between Moab and the Amorites, and later Israel's southern boundary east of the Jordan.", "Wadi Mujib, Jordan"),
    "edrei_358": ("Edrei", "A city of Bashan where Israel defeated King Og.", "Daraa, Syria"),
    "pethor_939": ("Pethor", "Balaam's home town near the Euphrates, about 400 miles from Moab, which shows how far Balak went to hire a famous seer.", "near the Euphrates, Syria"),
    "peor_933": ("Peor and Beth-peor", "A mountain and town in Moab where Balaam looked over Israel's camp, and where Israel joined in the worship of Baal of Peor and a plague broke out. Moses was buried in the valley opposite Beth-peor.", "plains of Moab, Jordan"),
    "beth-peor_228": ("Beth-peor", "A town in Moab opposite which Israel camped and Moses was buried, 'but no one knows the place of his burial to this day.'", "plains of Moab, Jordan"),
    "abarim_2": ("Abarim mountains", "The range east of the Dead Sea, including Mount Nebo, from which Moses viewed the promised land before he died.", "western Jordan"),
    "nebo_883": ("Mount Nebo", "The peak in Moab from which God showed Moses the whole promised land before he died there. On a clear day the view reaches Jericho and Jerusalem.", "Mount Nebo, Jordan"),
    "arabah_79": ("Arabah", "The great rift valley running from the Sea of Galilee through the Jordan Valley and Dead Sea down to the Gulf of Aqaba.", "Jordan Rift Valley"),
    "shur_1090": ("Wilderness of Shur", "The desert east of Egypt's border on the road to Canaan, where Hagar fled and Israel first went after crossing the sea.", "northwestern Sinai"),

    # ---------------- Joshua to 2 Samuel ----------------
    "kiriath-jearim_701": ("Kiriath-jearim", "A hill town about nine miles west of Jerusalem, one of the Gibeonite cities. The ark rested in Abinadab's house here for twenty years until David brought it up to Jerusalem.", "Abu Ghosh, near Jerusalem"),
    "mahanaim_756": ("Mahanaim", "A town in Gilead east of the Jordan, named by Jacob for the 'two camps' of angels he saw. Ish-bosheth reigned from here, and David took refuge here from Absalom.", "Gilead, Jordan (site debated)"),
    "ziklag_1259": ("Ziklag", "A town in the Negev that Achish of Gath gave David while he hid from Saul. Amalekites burned it and took the families captive; David 'strengthened himself in the Lord' and recovered everything.", "southern Israel (site debated)"),
    "zorah_1275": ("Zorah", "Samson's home town in the Shephelah, the low hills between Judah and the Philistine plain, where the angel appeared to his parents.", "Tel Tzora, Israel"),
    "eshtaol_411": ("Eshtaol", "A town near Zorah; 'between Zorah and Eshtaol' the Spirit first stirred Samson, and he was buried there.", "near Eshtaol, Israel"),
    "makkedah_760": ("Makkedah", "The cave where the five Amorite kings hid after the battle at Gibeon; Joshua had them brought out and executed (Joshua 10).", "Shephelah, Israel (uncertain)"),
    "debir_325": ("Debir (Kiriath-sepher)", "A town in the hills southwest of Hebron, taken by Othniel to win Achsah as his wife.", "southwest of Hebron"),
    "geshur_461": ("Geshur", "A small Aramean kingdom east of the Sea of Galilee. Absalom's mother was a Geshurite princess, and he fled there for three years after killing Amnon.", "Golan Heights"),
    "zobah_1272": ("Zobah", "An Aramean kingdom north of Damascus whose king Hadadezer David defeated.", "Bekaa Valley, Lebanon"),
    "beth-horon_214": ("Beth-horon", "Twin towns on the main pass climbing from the coastal plain to the hills north of Jerusalem. Joshua chased the Amorites down it the day the sun stood still.", "Beit Ur, West Bank"),
    "aijalon_40": ("Valley of Aijalon", "A broad valley west of Jerusalem where Joshua prayed, 'Moon, stand still over the Valley of Aijalon.'", "Ayalon Valley, Israel"),
    "valley_of_rephaim_1214": ("Valley of Rephaim", "A valley southwest of Jerusalem where the Philistines twice camped and David defeated them, once waiting for 'the sound of marching in the tops of the balsam trees.'", "southwest Jerusalem"),
    "ophrah_914": ("Ophrah", "Gideon's home town, where the angel of the Lord met him threshing wheat in a winepress and where he later set up the gold ephod.", "Jezreel Valley (uncertain)"),
    "naioth_873": ("Naioth in Ramah", "Where Samuel led a company of prophets. Saul's messengers, then Saul himself, came to seize David there and were overcome by the Spirit and prophesied.", "Ramah, north of Jerusalem"),
    "bahurim_154": ("Bahurim", "A village just east of Jerusalem where Shimei cursed and stoned David as he fled from Absalom.", "near Ras et-Tmim, east Jerusalem"),
    "nob_900": ("Nob", "The 'city of priests' near Jerusalem where Ahimelech gave David the holy bread and Goliath's sword. Saul had its priests massacred.", "near Mount Scopus, Jerusalem"),
    "ziph_1266": ("Ziph", "A wilderness town south of Hebron. Its people twice betrayed David's hiding places to Saul (1 Samuel 23, 26; Psalm 54).", "Tel Zif, south of Hebron"),
    "maon_764": ("Maon", "A town in the Judean hills south of Hebron. Nabal's home; Saul nearly trapped David in its wilderness.", "Tel Maon, south of Hebron"),
    "azekah_128": ("Azekah", "A fortified hill town above the Valley of Elah; the Philistines camped between Socoh and Azekah when Goliath challenged Israel.", "Tel Azekah, Israel"),
    "valley_of_achor_1196": ("Valley of Achor", "'Valley of trouble,' where Achan was stoned. Hosea promised God would make it 'a door of hope.'", "near Jericho"),
    "ebenezer_350": ("Ebenezer", "'Stone of help.' Where Israel lost the ark to the Philistines; years later Samuel set up a stone by that name after a victory: 'Till now the Lord has helped us.'", "near Aphek, Israel"),
    "lehi_726": ("Lehi", "'Jawbone,' where Samson killed a thousand Philistines with a donkey's jawbone, and God opened a spring for him.", "Judah (uncertain)"),
    "penuel_931": ("Penuel", "'Face of God,' where Jacob wrestled with God by the Jabbok. Gideon later tore down its tower for refusing his men bread.", "Jabbok River, Jordan"),
    "harosheth-hagoyim_530": ("Harosheth-hagoyim", "Sisera's base, from which his chariots rode out to the Kishon.", "Jezreel Valley (uncertain)"),
    "lo-debar_732": ("Lo-debar", "A town in Gilead, 'no pasture,' where the lame Mephibosheth lived until David sent for him.", "Gilead, Jordan"),
    "jebus_629": ("Jebus", "Jerusalem's name while the Jebusites held it, until David captured it and made it the City of David.", "Jerusalem"),
    "en-rogel_395": ("En-rogel", "A spring just south of Jerusalem where David's messengers waited during Absalom's revolt, and where Adonijah later held his feast to claim the throne.", "Kidron Valley, Jerusalem"),
    "rock_1011": ("Rock of Escape", "A ridge in the wilderness of Maon where Saul was closing in on David when news of a Philistine raid called him away (1 Samuel 23).", "wilderness of Maon"),
    "hachilah_500": ("Hill of Hachilah", "A hill in the Ziph wilderness where David crept into Saul's camp at night and took his spear and water jug instead of his life.", "wilderness of Ziph"),
    "besor_181": ("Brook Besor", "A wadi where 200 of David's men were too exhausted to go on. David ruled that those who stayed with the baggage share the spoil equally.", "western Negev"),
    "shittim_1086": ("Shittim", "Israel's last camp east of the Jordan, opposite Jericho, from which Joshua sent the spies to Rahab.", "plains of Moab, Jordan"),
    "abel_4": ("Abel Beth-maacah", "A town in the far north where a wise woman saved the city by having Sheba's head thrown to Joab.", "Tel Abel Beth Maacah, Israel"),

    # ---------------- 1-2 Kings, 1-2 Chronicles ----------------
    "most_holy_place_827": ("The Most Holy Place", "The inner room of the tabernacle and temple, a perfect cube, where the ark of the covenant stood behind a curtain. Only the high priest entered, once a year on the Day of Atonement. At Jesus' death the curtain was torn from top to bottom.", "Temple Mount, Jerusalem"),
    "holy_place_575": ("The Holy Place", "The outer room of the tabernacle and temple, where priests served daily at the lampstand, the table of the bread of the Presence and the altar of incense.", "Temple Mount, Jerusalem"),
    "hamath_516": ("Hamath", "A city-state on the Orontes River in Syria; 'Lebo-hamath,' the entrance of Hamath, marked Israel's ideal northern border.", "Hama, Syria"),
    "ophir_911": ("Ophir", "A distant land famous for fine gold, reached by Solomon's fleet from Ezion-geber on a three-year voyage. Its location is unknown.", "Arabia, Africa or India (unknown)"),
    "shephelah_1074": ("The Shephelah", "The low foothills between Judah's hill country and the Philistine coast, a buffer zone of valleys where many battles were fought, David and Goliath's among them.", "central Israel"),
    "gihon_473": ("Gihon Spring", "Jerusalem's main spring in the Kidron Valley, where Solomon was anointed king. Hezekiah cut a tunnel to bring its water inside the walls before the Assyrian siege.", "City of David, Jerusalem"),
    "millo_802": ("The Millo", "A terraced fill or fortification in the City of David that David and Solomon built up.", "City of David, Jerusalem"),
    "gozan_492": ("Gozan", "A region on the Habor River in Mesopotamia where Assyria resettled exiles from Israel.", "northeast Syria"),
    "halah_508": ("Halah", "A place in Assyria where exiles from Israel were resettled.", "northern Iraq"),
    "habor_499": ("Habor River", "A tributary of the Euphrates where Assyria settled exiles from Israel.", "Khabur River, Syria"),
    "sepharvaim_1050": ("Sepharvaim", "A city whose people Assyria resettled in Samaria, bringing gods that demanded child sacrifice; the Rabshakeh asked where its gods had been.", "Syria or Babylonia (uncertain)"),
    "riblah_1001": ("Riblah", "Nebuchadnezzar's headquarters in Syria, where Zedekiah's sons were killed before his eyes and he was blinded.", "Ribla, Syria"),
    "valley_of_salt_1215": ("Valley of Salt", "Where David and later Amaziah defeated Edom, probably near the south end of the Dead Sea.", "south of the Dead Sea"),
    "valley_of_the_son_of_hinnom_1226": ("Valley of Hinnom", "The valley south of Jerusalem where kings like Ahaz and Manasseh burned their children to Molech, at a place called Topheth. Its Greek name, Gehenna, became Jesus' word for hell.", "Hinnom Valley, Jerusalem"),
    "abel-meholah_8": ("Abel-meholah", "Elisha's home town in the Jordan Valley, where Elijah found him plowing.", "Jordan Valley (uncertain)"),
    "cherith_286": ("Brook Cherith", "A ravine east of the Jordan where Elijah hid during the drought and ravens brought him bread and meat morning and evening.", "east of the Jordan (uncertain)"),
    "ophel_910": ("Ophel", "The fortified hill between the City of David and the Temple Mount.", "Jerusalem"),
    "gebal_449": ("Gebal (Byblos)", "An ancient Phoenician port whose skilled stonecutters helped prepare stone for Solomon's temple. 'Bible' comes from its Greek name.", "Byblos, Lebanon"),

    # ---------------- Ezra to Song of Solomon ----------------
    "river_244": ("Beyond the River", "The Persian province west of the Euphrates, covering Syria, Phoenicia and Judah; its governors appear throughout Ezra and Nehemiah.", "Syria, Lebanon, Israel"),
    "ono_909": ("Plain of Ono", "A valley near Lod where Sanballat invited Nehemiah to meet, planning to harm him. Nehemiah replied, 'I am doing a great work and I cannot come down.'", "near Kiryat Ono, Israel"),
    "dung_gate_346": ("Dung Gate", "A gate at the south end of Jerusalem leading to the Hinnom Valley, where refuse was taken out. Nehemiah inspected it by night.", "Jerusalem"),
    "water_gate_1230": ("Water Gate", "A gate on the east side of Jerusalem near the Gihon Spring. The square before it is where Ezra read the law from morning to midday while the people wept.", "Jerusalem"),
    "ahava_34": ("Ahava", "A canal in Babylonia where Ezra gathered the returning exiles and proclaimed a fast, too ashamed to ask the king for soldiers after saying God would protect them.", "Babylonia (unknown)"),
    "gate_of_the_fountain_428": ("Fountain Gate", "A gate near the Pool of Siloam at the south end of Jerusalem, rebuilt in Nehemiah's day.", "Jerusalem"),
    "gate_of_the_valley_1195": ("Valley Gate", "The gate on Jerusalem's west side from which Nehemiah set out at night to inspect the ruined walls.", "Jerusalem"),
    "fish_gate_426": ("Fish Gate", "A gate in Jerusalem's north wall where Tyrian merchants sold fish, rebuilt in Nehemiah's day.", "Jerusalem"),
    "tower_1177": ("Tower of Hananel", "A tower on Jerusalem's north wall near the Sheep Gate; Jeremiah and Zechariah use it to mark the bounds of the rebuilt city.", "Jerusalem"),
    "broad_wall_258": ("The Broad Wall", "A thick section of Jerusalem's wall; a 23-foot-wide stretch from Hezekiah's day has been excavated in the Jewish Quarter.", "Jewish Quarter, Jerusalem"),
    "india_597": ("India", "The eastern edge of Ahasuerus' empire, which ran 'from India to Cush,' 127 provinces.", "Indus Valley, Pakistan"),
    "kedar_674": ("Kedar", "An Arabian desert tribe descended from Ishmael, known for black goat-hair tents: 'I am very dark, but lovely, like the tents of Kedar.'", "northern Arabia"),
    "rahab_969": ("Rahab (the monster)", "A poetic name for the sea monster of chaos, used for Egypt; God 'crushed Rahab like a carcass' (Psalm 89). Not Rahab of Jericho.", ""),

    # ---------------- Isaiah to Daniel ----------------
    "chebar_283": ("Kebar Canal", "A canal near Nippur in Babylonia where the exiles lived and Ezekiel saw the heavens opened and the glory of God on a throne above wheels within wheels.", "near Nippur, Iraq"),
    "topheth_1176": ("Topheth", "The place in the Valley of Hinnom where children were burned as offerings. Jeremiah said it would be renamed the Valley of Slaughter, so full of the dead there would be no room to bury.", "Hinnom Valley, Jerusalem"),
    "tahpanhes_1133": ("Tahpanhes", "A fortress town in Egypt's eastern Delta where the remnant took Jeremiah after Gedaliah's murder; there he buried stones at Pharaoh's palace as a sign Nebuchadnezzar would come.", "Tell Defenneh, Egypt"),
    "pathros_925": ("Pathros", "Upper (southern) Egypt, where Jewish refugees settled after Jerusalem fell and went on burning incense to the queen of heaven.", "southern Egypt"),
    "thebes_1156": ("Thebes", "The great capital of Upper Egypt (No-Amon), whose fall to Assyria in 663 BC Nahum held up as a warning to Nineveh.", "Luxor, Egypt"),
    "carchemish_277": ("Carchemish", "A city on the Euphrates where Nebuchadnezzar crushed Pharaoh Neco's army in 605 BC, making Babylon master of the region.", "Jarablus, Syria / Turkey border"),
    "bozrah_256": ("Bozrah", "The chief city of Edom. Isaiah pictures the Lord coming from Bozrah in garments stained crimson from treading the winepress of judgment.", "Buseirah, Jordan"),
    "teman_1150": ("Teman", "A region or town in Edom famous for its wise men; Job's friend Eliphaz was a Temanite.", "southern Jordan"),
    "dedan_329": ("Dedan", "An Arabian trading people and oasis, named in the prophets' oracles against the nations.", "Al-Ula, Saudi Arabia"),
    "tema_1149": ("Tema", "An oasis in northern Arabia on the caravan route; the last Babylonian king, Nabonidus, lived there for ten years while Belshazzar ruled Babylon.", "Tayma, Saudi Arabia"),
    "ariel_89": ("Ariel", "Isaiah's name for Jerusalem ('altar hearth' or 'lion of God'), the city of David that God would besiege and then rescue (Isaiah 29).", "Jerusalem"),
    "gate_of_benjamin_175": ("Benjamin Gate", "A gate in Jerusalem's north wall, where Jeremiah was arrested as a deserter and where King Zedekiah sat when Ebed-melech came to plead for him.", "Jerusalem"),
    "uz_1190": ("Uz", "Job's homeland, probably in Edom or northern Arabia, east of Israel.", "Edom or northern Arabia"),
    "syene_1120": ("Syene", "Egypt's southern frontier town at the first cataract of the Nile; 'from Migdol to Syene' meant all of Egypt.", "Aswan, Egypt"),
    "migdol_799": ("Migdol", "A fortress on Egypt's northeastern frontier; Israel camped near one at the exodus, and Jewish refugees later settled there.", "northern Sinai"),

    # ---------------- Hosea to Malachi ----------------
    "mount_of_esau_835": ("Mount Esau", "Obadiah's name for Edom's mountain stronghold, proud in its rocky heights, set against Mount Zion.", "southern Jordan"),
    "beth-aven_191": ("Beth-aven", "'House of wickedness,' Hosea's mocking name for Bethel ('house of God') after Jeroboam set up a golden calf there.", "near Bethel, West Bank"),
    "valley_of_jehoshaphat_1209": ("Valley of Jehoshaphat", "'The Lord judges.' Joel's name for the valley where God will gather the nations for judgment; tradition places it in the Kidron Valley.", "Kidron Valley, Jerusalem (traditional)"),
    "bethlehem_ephrathah_220": ("Bethlehem Ephrathah", "Micah's name for Bethlehem, 'too little to be among the clans of Judah,' from which a ruler would come whose origin is from of old. Matthew quotes it at Jesus' birth.", "Bethlehem, West Bank"),
    "moresheth_819": ("Moresheth-gath", "The prophet Micah's home village in Judah's foothills near Gath.", "Tell el-Judeideh, Israel"),
    "elkosh_371": ("Elkosh", "Home of the prophet Nahum; its location is unknown.", "unknown"),
    "caphtor_275": ("Caphtor", "Probably Crete, where the Philistines came from; Amos says God brought them up from Caphtor as he brought Israel up from Egypt.", "Crete (probably)"),
    "hadad-rimmon_501": ("Hadad-rimmon", "A place in the Megiddo plain where Judah mourned the death of Josiah; Zechariah compares it to the mourning for 'him whom they have pierced.'", "Jezreel Valley"),
    "bethany_187": ("Bethany beyond the Jordan", "The place across the Jordan where John was baptizing when he pointed out Jesus, a different Bethany from Lazarus' village. Its site is uncertain; one tradition puts it opposite Jericho.", "east bank of the Jordan (uncertain)"),
    "ephraim_401": ("Ephraim (town)", "A town near the wilderness where Jesus withdrew with his disciples after raising Lazarus, probably about 12 miles north of Jerusalem.", "probably Taybeh, West Bank"),
}


def entry(key, p, g):
    if key in SKIP:
        return None
    lat, lon = p.get("lat"), p.get("lon")
    if key in NOTES:
        name, note, modern = NOTES[key]
        kind = (p.get("kind") or "").lower()
    elif g:
        name, note, modern = g["name"], g["note"], g.get("modern", "")
        lat, lon, kind = g["lat"], g["lon"], g.get("kind", "")
    else:
        return None
    try:
        ll = [round(float(lat), 4), round(float(lon), 4)]
    except (TypeError, ValueError):
        ll = None
    return {"n": name, "b": note, "m": modern, "ll": ll, "k": kind}
