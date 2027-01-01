"""Hand-picked Stories & Topics for site search (search.html).

Most people look for a passage by what it is called, not where it is: "the
prodigal son", "David and Goliath", "the armor of God". A word search cannot find
those, because the Bible never uses the name ("prodigal" is not in the text), so
this table maps each common name to its passage(s).

One entry per line:

    Kind | Name | other names, comma separated | references, ; separated | study page (optional)

References use full book names ("1 Samuel 17", "Luke 15:11-32", "Genesis 6:9-9:17").
The first reference is where a tap goes; the rest are shown as parallels.
build_search.py checks every reference resolves to a real chapter page and verse,
and every study link to a real page and section id, and fails if one does not.

To add an entry, add a line and run:  python3 build_search.py
"""

TOPICS = r"""
Parable | The Sower | parable of the soils, four soils, seed on rocky ground | Matthew 13:1-23; Mark 4:1-20; Luke 8:4-15 | parables-of-jesus.html#sower
Parable | The Wheat and the Weeds | wheat and tares, tares | Matthew 13:24-30; Matthew 13:36-43 | kingdom-of-god.html#parables-of-the-kingdom
Parable | The Mustard Seed | faith like a mustard seed | Matthew 13:31-32; Mark 4:30-32; Luke 13:18-19 | parables-of-jesus.html#mustard-seed
Parable | The Leaven | yeast in the dough | Matthew 13:33; Luke 13:20-21 | kingdom-of-god.html#parables-of-the-kingdom
Parable | The Hidden Treasure | treasure in a field | Matthew 13:44 | parables-of-jesus.html#pearl
Parable | The Pearl of Great Price | pearl of great value, merchant and the pearl | Matthew 13:45-46 | parables-of-jesus.html#pearl
Parable | The Net | dragnet, fishing net | Matthew 13:47-50 | kingdom-of-god.html#parables-of-the-kingdom
Parable | The Lost Sheep | ninety-nine sheep, 99 sheep | Luke 15:3-7; Matthew 18:12-14 | parables-of-jesus.html#lost-sheep
Parable | The Lost Coin | woman and the lost coin | Luke 15:8-10 | parables-of-jesus.html#lost-coin
Parable | The Prodigal Son | lost son, two sons, forgiving father, the father who ran | Luke 15:11-32 | parables-of-jesus.html#prodigal-son
Parable | The Good Samaritan | who is my neighbor, love your neighbor | Luke 10:25-37 | parables-of-jesus.html#good-samaritan
Parable | The Talents | bags of gold, faithful servants | Matthew 25:14-30 | parables-of-jesus.html#talents
Parable | The Ten Minas | minas, pounds | Luke 19:11-27 | parables-of-jesus.html#talents
Parable | The Ten Virgins | wise and foolish virgins, ten bridesmaids, lamps and oil | Matthew 25:1-13 | parables-of-jesus.html#ten-virgins
Parable | The Wedding Banquet | wedding feast, great banquet, great supper, many are called few are chosen | Matthew 22:1-14; Luke 14:15-24 | parables-of-jesus.html#wedding-banquet
Parable | The Rich Fool | bigger barns | Luke 12:13-21 | parables-of-jesus.html#rich-fool
Parable | The Pharisee and the Tax Collector | publican, God be merciful to me a sinner | Luke 18:9-14 | parables-of-jesus.html#pharisee-tax-collector
Parable | The Unforgiving Servant | unmerciful servant, seventy times seven, how often should I forgive | Matthew 18:21-35 | parables-of-jesus.html#unforgiving-servant
Parable | The Workers in the Vineyard | laborers in the vineyard, the last will be first | Matthew 20:1-16 | kingdom-of-god.html#parables-of-the-kingdom
Parable | The Two Sons | two sons in the vineyard | Matthew 21:28-32 | holy-week.html#teaching-in-the-temple
Parable | The Wicked Tenants | wicked vinedressers, tenants in the vineyard | Matthew 21:33-46; Mark 12:1-12; Luke 20:9-19 | holy-week.html#teaching-in-the-temple
Parable | The Persistent Widow | unjust judge, pray and not lose heart | Luke 18:1-8 | parables-of-jesus.html#persistent-widow
Parable | The Friend at Midnight | persistent friend, bread at midnight | Luke 11:5-8 | parables-of-jesus.html#friend-at-midnight
Parable | The Rich Man and Lazarus | Lazarus and the rich man, Abraham's bosom | Luke 16:19-31 | heaven-and-the-last-things.html#death-and-the-intermediate-state
Parable | The Shrewd Manager | unjust steward, dishonest manager | Luke 16:1-13 | parables-of-jesus.html#shrewd-manager
Parable | The Barren Fig Tree | fig tree with no fruit | Luke 13:6-9 | parables-of-jesus.html#barren-fig-tree
Parable | The Growing Seed | seed growing secretly | Mark 4:26-29 | parables-of-jesus.html#growing-seed
Parable | The Two Debtors | moneylender and two debtors | Luke 7:41-43 | parables-of-jesus.html#two-debtors
Parable | The Wise and Foolish Builders | house on the rock, house on the sand | Matthew 7:24-27; Luke 6:46-49 | sermon-on-the-mount.html#two-ways
Parable | New Wine in Old Wineskins | old wineskins, patch on an old garment | Matthew 9:16-17; Mark 2:21-22; Luke 5:36-39 | parables-of-jesus.html#new-wine
Parable | The Lamp under a Basket | lamp on a stand, let your light shine | Mark 4:21-25; Matthew 5:14-16 | parables-of-jesus.html#lamp-under-basket
Parable | The Sheep and the Goats | final judgment, the least of these | Matthew 25:31-46 | heaven-and-the-last-things.html#judgment
Parable | The Faithful and Wise Servant | faithful servant, wicked servant | Matthew 24:45-51; Luke 12:42-48 | parables-of-jesus.html#faithful-servant
Parable | The Watchful Servants | be ready, thief in the night | Luke 12:35-40 | parables-of-jesus.html#ten-virgins
Parable | Counting the Cost | tower builder, king going to war | Luke 14:25-33 | parables-of-jesus.html#counting-the-cost
Parable | The Places at the Table | lowest seat, humble yourself at the feast | Luke 14:7-14 | parables-of-jesus.html#places-at-the-table
Parable | The Unworthy Servants | we are unworthy servants | Luke 17:7-10 | parables-of-jesus.html#unworthy-servants

Miracle | Water into Wine | wedding at Cana, first miracle | John 2:1-11 | miracles-of-jesus.html#water-to-wine
Miracle | Healing the Official's Son | nobleman's son | John 4:46-54 | miracles-of-jesus.html#officials-son
Miracle | The Great Catch of Fish | miraculous catch, nets breaking, fishers of men | Luke 5:1-11; John 21:1-14 | miracles-of-jesus.html#great-catch
Miracle | Healing Peter's Mother-in-Law | Peter's mother in law, fever | Mark 1:29-31; Matthew 8:14-15; Luke 4:38-39 | miracles-of-jesus.html#peters-mother-in-law
Miracle | Healing the Leper | leper cleansed, if you are willing | Mark 1:40-45; Matthew 8:1-4; Luke 5:12-16 | miracles-of-jesus.html#healing-leper
Miracle | Healing the Paralytic | paralyzed man through the roof, four friends | Mark 2:1-12; Luke 5:17-26; Matthew 9:1-8 | miracles-of-jesus.html#healing-paralytic
Miracle | The Centurion's Servant | centurion's faith, just say the word | Matthew 8:5-13; Luke 7:1-10 | miracles-of-jesus.html#centurions-servant
Miracle | Raising the Widow's Son at Nain | widow of Nain | Luke 7:11-17 | miracles-of-jesus.html#widow-of-nain
Miracle | Calming the Storm | Jesus stills the storm, peace be still | Mark 4:35-41; Matthew 8:23-27; Luke 8:22-25 | miracles-of-jesus.html#calming-storm
Miracle | Casting Out Legion | Gerasene demoniac, Gadarene, demons into pigs, swine | Mark 5:1-20; Luke 8:26-39; Matthew 8:28-34 | miracles-of-jesus.html#casting-out-legion
Miracle | Raising Jairus' Daughter | Jairus, little girl get up, talitha cumi | Mark 5:21-43; Luke 8:40-56 | miracles-of-jesus.html#jairus-daughter
Miracle | The Woman with the Issue of Blood | woman who touched his garment, hem of his robe, bleeding woman | Mark 5:25-34; Luke 8:43-48; Matthew 9:20-22 | miracles-of-jesus.html#woman-bleeding
Miracle | Healing the Man with a Withered Hand | withered hand, healing on the Sabbath | Mark 3:1-6; Matthew 12:9-14; Luke 6:6-11 | miracles-of-jesus.html#withered-hand
Miracle | Feeding the 5,000 | five loaves and two fish, feeding the five thousand, loaves and fishes | John 6:1-14; Matthew 14:13-21; Mark 6:30-44; Luke 9:10-17 | miracles-of-jesus.html#feeding-5000
Miracle | Walking on Water | Jesus walks on the sea, Peter walks on water | Matthew 14:22-33; Mark 6:45-52; John 6:16-21 | miracles-of-jesus.html#walking-on-water
Miracle | The Syrophoenician Woman's Daughter | Canaanite woman, crumbs from the table | Mark 7:24-30; Matthew 15:21-28 | miracles-of-jesus.html#syrophoenician-daughter
Miracle | Healing the Deaf Man | ephphatha, be opened | Mark 7:31-37 | miracles-of-jesus.html#deaf-man
Miracle | Feeding the 4,000 | seven loaves, feeding the four thousand | Mark 8:1-10; Matthew 15:32-39 | miracles-of-jesus.html#feeding-4000
Miracle | Healing the Blind Man at Bethsaida | men like trees walking | Mark 8:22-26 | miracles-of-jesus.html#blind-man-bethsaida
Miracle | Healing the Boy with a Demon | I believe help my unbelief | Mark 9:14-29; Matthew 17:14-21; Luke 9:37-43 | doubt-and-unbelief.html
Miracle | The Coin in the Fish's Mouth | temple tax | Matthew 17:24-27 | miracles-of-jesus.html#coin-in-fish
Miracle | Healing the Man Born Blind | I was blind but now I see, mud on his eyes, pool of Siloam | John 9:1-41 | miracles-of-jesus.html#healing-blind
Miracle | Healing at the Pool of Bethesda | take up your mat and walk, 38 years | John 5:1-15 | miracles-of-jesus.html#pool-of-bethesda
Miracle | Healing the Ten Lepers | one came back to give thanks | Luke 17:11-19 | gratitude-and-joy.html
Miracle | Healing the Crippled Woman | bent over woman, eighteen years | Luke 13:10-17 | miracles-of-jesus.html#crippled-woman
Miracle | Blind Bartimaeus | son of David have mercy on me | Mark 10:46-52; Luke 18:35-43; Matthew 20:29-34 | miracles-of-jesus.html#bartimaeus
Miracle | Raising Lazarus | Lazarus come out, Jesus wept, I am the resurrection | John 11:1-44 | miracles-of-jesus.html#raising-lazarus
Miracle | Cursing the Fig Tree | withered fig tree | Mark 11:12-14; Mark 11:20-25; Matthew 21:18-22 | holy-week.html#cleansing-the-temple
Miracle | Healing Malchus' Ear | servant's ear cut off | Luke 22:49-51; John 18:10-11 | miracles-of-jesus.html#malchus-ear

Story | Creation | in the beginning, six days, God created | Genesis 1:1-2:3 | creation-and-the-fall.html#the-six-days
Story | Adam and Eve | Garden of Eden, creation of woman, first man | Genesis 2:4-25 | creation-and-the-fall.html#eden-and-work
Story | The Fall | forbidden fruit, the serpent, original sin, tree of knowledge | Genesis 3:1-24 | covenants.html#adamic-covenant
Story | Cain and Abel | first murder, am I my brother's keeper | Genesis 4:1-16 | creation-and-the-fall.html#cain-to-babel
Story | Noah's Ark | the flood, Noah, the ark, rainbow | Genesis 6:9-9:17 | covenants.html#noahic-covenant
Story | The Tower of Babel | confusion of languages | Genesis 11:1-9 | creation-and-the-fall.html#cain-to-babel
Story | The Call of Abram | Abraham leaves Ur, I will make you a great nation | Genesis 12:1-9 | covenants.html#abrahamic-covenant
Story | God's Covenant with Abraham | stars in the sky, counted as righteousness | Genesis 15:1-21 | covenants.html#abrahamic-covenant
Story | Hagar and Ishmael | the God who sees me, El Roi | Genesis 16:1-16; Genesis 21:8-21 | names-of-god.html#el-roi
Story | Sodom and Gomorrah | Lot's wife, pillar of salt, Abraham pleads for Sodom | Genesis 18:16-19:29 | the-patriarchs.html#abraham-and-lot
Story | The Binding of Isaac | Abraham sacrifices Isaac, Mount Moriah, God will provide a lamb | Genesis 22:1-19 | types-of-christ.html#isaac
Story | Isaac and Rebekah | a wife for Isaac, Abraham's servant at the well | Genesis 24:1-67 | the-patriarchs.html#isaac-and-rebekah
Story | Esau Sells His Birthright | bowl of stew, Jacob and Esau | Genesis 25:19-34 | the-patriarchs.html#birthright
Story | Jacob Steals the Blessing | Jacob deceives Isaac | Genesis 27:1-45 | the-patriarchs.html#stolen-blessing
Story | Jacob's Ladder | stairway to heaven, Bethel dream | Genesis 28:10-22 | the-patriarchs.html#jacobs-ladder
Story | Jacob Marries Leah and Rachel | Laban, seven years for Rachel | Genesis 29:1-30 | the-patriarchs.html#leah-and-rachel
Story | Jacob Wrestles with God | Jacob becomes Israel, Peniel | Genesis 32:22-32 | the-patriarchs.html#jacob-wrestles
Story | Joseph's Coat and His Brothers | coat of many colors, Joseph sold into slavery, Joseph's dreams | Genesis 37:1-36 | men-of-the-bible.html#joseph
Story | Joseph and Potiphar's Wife | Joseph in prison | Genesis 39:1-23 | men-of-the-bible.html#joseph
Story | Joseph Interprets Pharaoh's Dreams | seven years of famine, fat and thin cows | Genesis 41:1-57 | men-of-the-bible.html#joseph
Story | Joseph Reveals Himself to His Brothers | you meant it for evil God meant it for good | Genesis 45:1-15; Genesis 50:15-21 | types-of-christ.html#joseph
Story | Baby Moses in the Basket | Moses in the reeds, Pharaoh's daughter | Exodus 2:1-10 | men-of-the-bible.html#moses
Story | The Burning Bush | I AM WHO I AM, Moses called, holy ground | Exodus 3:1-4:17 | names-of-god.html
Story | The Ten Plagues | let my people go, plagues of Egypt, frogs, locusts | Exodus 7:14-11:10 | exodus-and-wilderness.html#ten-plagues
Story | The Passover | blood on the doorposts, angel of death, Passover lamb | Exodus 12:1-32 | types-of-christ.html#passover-lamb
Story | Crossing the Red Sea | parting of the Red Sea, Moses parts the sea | Exodus 14:1-31 | exodus-and-wilderness.html#red-sea
Story | Manna and Quail | bread from heaven | Exodus 16:1-36 | types-of-christ.html#manna
Story | Water from the Rock | Moses strikes the rock, Massah and Meribah | Exodus 17:1-7; Numbers 20:1-13 | types-of-christ.html#rock-at-horeb
Story | The Ten Commandments Given | Mount Sinai, tablets of stone, the law given | Exodus 20:1-17; Deuteronomy 5:6-21 | ten-commandments.html
Story | The Golden Calf | Aaron's calf, idol at Sinai, broken tablets | Exodus 32:1-35 | exodus-and-wilderness.html#golden-calf
Story | The Tabernacle | ark of the covenant, holy of holies, tent of meeting | Exodus 25:1-40; Exodus 40:1-38 | types-of-christ.html#tabernacle
Story | The Day of Atonement | scapegoat, Yom Kippur | Leviticus 16:1-34 | types-of-christ.html#scapegoat
Story | The Priestly Blessing | the Lord bless you and keep you | Numbers 6:22-27 | tabernacle-and-temple.html#the-priesthood
Story | The Twelve Spies | Joshua and Caleb, giants in the land, forty years in the wilderness | Numbers 13:1-14:45 | exodus-and-wilderness.html#spies-and-unbelief
Story | The Bronze Serpent | snake on a pole, fiery serpents | Numbers 21:4-9 | types-of-christ.html#bronze-serpent
Story | Balaam's Donkey | talking donkey | Numbers 22:21-35 | exodus-and-wilderness.html#balaam
Story | The Shema | hear O Israel, love the Lord your God with all your heart | Deuteronomy 6:4-9 | exodus-and-wilderness.html#edge-of-the-land
Story | Rahab and the Spies | scarlet cord | Joshua 2:1-24 | women-of-the-bible.html#rahab
Story | Crossing the Jordan | memorial stones, twelve stones | Joshua 3:1-4:24 | joshua-and-the-promised-land.html#crossing-the-jordan
Story | The Walls of Jericho | Joshua fought the battle of Jericho, walls fall down | Joshua 6:1-27 | men-of-the-bible.html#joshua
Story | The Sun Stands Still | Joshua's long day | Joshua 10:1-15 | men-of-the-bible.html#joshua
Story | Choose This Day Whom You Will Serve | as for me and my house | Joshua 24:14-15 | men-of-the-bible.html#joshua
Story | Deborah and Barak | Jael and Sisera, tent peg | Judges 4:1-5:31 | judges-of-israel.html#deborah
Story | Gideon's Fleece | Gideon, wet fleece | Judges 6:1-40 | judges-of-israel.html#gideon
Story | Gideon's 300 | trumpets and jars, lapping water | Judges 7:1-25 | judges-of-israel.html#gideon
Story | Samson and Delilah | Samson's hair, Samson's strength | Judges 16:1-31 | judges-of-israel.html#samson
Story | Ruth and Naomi | where you go I will go, your people will be my people | Ruth 1:1-22 | women-of-the-bible.html#ruth
Story | Ruth and Boaz | kinsman redeemer, gleaning in the fields | Ruth 2:1-4:22 | women-of-the-bible.html#ruth
Story | Hannah's Prayer for a Son | birth of Samuel | 1 Samuel 1:1-2:11 | prayers-in-the-bible.html#hannah
Story | God Calls Samuel | speak Lord for your servant is listening | 1 Samuel 3:1-21 | samuel-saul-and-david.html#god-calls-samuel
Story | Israel Asks for a King | give us a king | 1 Samuel 8:1-22 | kings-of-israel.html#saul
Story | Samuel Anoints David | man looks on the outward appearance, the Lord looks on the heart | 1 Samuel 16:1-13 | men-of-the-bible.html#david
Story | David and Goliath | giant, sling and stone, Philistine | 1 Samuel 17:1-58 | men-of-the-bible.html#david
Story | David and Jonathan | covenant friendship | 1 Samuel 18:1-4; 1 Samuel 20:1-42 | friendship-and-community.html
Story | David Spares Saul | cave at En Gedi, the Lord's anointed | 1 Samuel 24:1-22; 1 Samuel 26:1-25 | samuel-saul-and-david.html#david-spares-saul
Story | Saul and the Medium of Endor | witch of Endor | 1 Samuel 28:3-25 | samuel-saul-and-david.html#medium-of-endor
Story | David Dances before the Ark | ark brought to Jerusalem, Uzzah | 2 Samuel 6:1-23 | worship.html#tabernacle-and-temple
Story | God's Covenant with David | Davidic covenant, your throne established forever | 2 Samuel 7:1-29 | covenants.html#davidic-covenant
Story | David and Mephibosheth | kindness to Jonathan's son, the king's table | 2 Samuel 9:1-13 | samuel-saul-and-david.html#mephibosheth
Story | David and Bathsheba | Uriah the Hittite, David's sin | 2 Samuel 11:1-27 | kings-of-israel.html#david
Story | Nathan Confronts David | you are the man, the poor man's lamb | 2 Samuel 12:1-25 | prayers-in-the-bible.html#david-repentance
Story | David's Prayer of Repentance | create in me a clean heart, Psalm 51 | Psalms 51:1-19 | prayers-in-the-bible.html#david-repentance
Story | Absalom's Rebellion | O Absalom my son | 2 Samuel 15:1-18:33 | kings-of-israel.html#david
Story | Solomon Asks for Wisdom | wisdom of Solomon | 1 Kings 3:1-15 | prayers-in-the-bible.html#solomon-wisdom
Story | Solomon and the Two Mothers | cut the baby in half, Solomon's judgment | 1 Kings 3:16-28 | kings-of-israel.html#solomon
Story | Solomon Dedicates the Temple | building the temple, Solomon's prayer | 1 Kings 8:1-66; 2 Chronicles 7:1-22 | tabernacle-and-temple.html#solomons-temple
Story | The Queen of Sheba | | 1 Kings 10:1-13 | kings-of-israel.html#solomon
Story | The Kingdom Divides | Rehoboam and Jeroboam, ten tribes | 1 Kings 12:1-33 | kings-of-israel.html#rehoboam
Story | Elijah Fed by Ravens | brook Cherith | 1 Kings 17:1-7 | men-of-the-bible.html#elijah
Story | Elijah and the Widow of Zarephath | flour and oil that did not run out | 1 Kings 17:8-24 | the-prophets.html#elijah
Story | Elijah on Mount Carmel | prophets of Baal, fire from heaven | 1 Kings 18:16-46 | men-of-the-bible.html#elijah
Story | The Still Small Voice | Elijah at Horeb, gentle whisper, Elijah under the broom tree | 1 Kings 19:1-18 | the-prophets.html#elijah
Story | Naboth's Vineyard | Ahab and Jezebel | 1 Kings 21:1-29 | kings-of-israel.html#ahab
Story | Elijah Taken Up in a Whirlwind | chariot of fire, Elisha's double portion | 2 Kings 2:1-14 | the-prophets.html#elijah
Story | Elisha and the Widow's Oil | jars of oil | 2 Kings 4:1-7 | the-prophets.html#elisha
Story | Elisha and the Shunammite's Son | Shunammite woman | 2 Kings 4:8-37 | the-prophets.html#elisha
Story | Naaman Healed of Leprosy | wash in the Jordan seven times | 2 Kings 5:1-27 | the-prophets.html#elisha
Story | The Floating Axe Head | | 2 Kings 6:1-7 | the-prophets.html#elisha
Story | Horses and Chariots of Fire | open his eyes, those with us are more | 2 Kings 6:8-23 | the-prophets.html#elisha
Story | Hezekiah and Sennacherib | Assyrian army, angel of the Lord struck the camp | 2 Kings 18:13-19:37; Isaiah 36:1-37:38 | kings-of-israel.html#hezekiah
Story | Hezekiah's Illness | fifteen years added, shadow on the sundial | 2 Kings 20:1-11; Isaiah 38:1-22 | sickness-and-healing.html
Story | Josiah Finds the Book of the Law | Josiah's reforms | 2 Kings 22:1-23:30 | kings-of-israel.html#josiah
Story | The Fall of Jerusalem | exile to Babylon, Nebuchadnezzar destroys the temple | 2 Kings 25:1-30 | the-prophets.html#jeremiah
Story | The Prayer of Jabez | enlarge my territory | 1 Chronicles 4:9-10 | prayers-in-the-bible.html#jabez
Story | If My People Who Are Called by My Name | humble themselves and pray | 2 Chronicles 7:14 | prayers-in-the-bible.html#daniel
Story | Rebuilding the Temple | return from exile, Zerubbabel | Ezra 3:1-13 | tabernacle-and-temple.html#second-temple
Story | Nehemiah Rebuilds the Wall | walls of Jerusalem | Nehemiah 2:1-6:16 | return-from-exile.html#nehemiah-rebuilds-the-wall
Story | Ezra Reads the Law | the joy of the Lord is your strength | Nehemiah 8:1-18 | gratitude-and-joy.html
Story | For Such a Time as This | Esther and Mordecai | Esther 4:1-17 | women-of-the-bible.html#esther
Story | Esther Goes before the King | if I perish I perish | Esther 5:1-14 | women-of-the-bible.html#esther
Story | Haman's Downfall | Haman hanged on his own gallows | Esther 7:1-10 | feasts-of-israel.html#purim
Story | Purim | | Esther 9:1-32 | feasts-of-israel.html#purim
Teaching | The Feasts of Israel | appointed feasts, Jewish festivals, holy days, Leviticus 23 | Leviticus 23:1-44 | feasts-of-israel.html#overview
Story | The Feast of Booths | Feast of Tabernacles, Sukkot, living water | Leviticus 23:33-43; John 7:37-39 | feasts-of-israel.html#booths
Story | The Feast of Dedication | Hanukkah, Festival of Lights | John 10:22-39 | feasts-of-israel.html#hanukkah
Story | Job's Suffering | Satan tests Job, the Lord gave and the Lord has taken away | Job 1:1-2:13 | suffering.html
Story | God Answers Job from the Whirlwind | where were you when I laid the foundations | Job 38:1-42:17 | the-wisdom-books.html#god-answers-job
Story | Isaiah's Call | here am I send me, holy holy holy, coal on his lips | Isaiah 6:1-13 | the-prophets.html#isaiah
Story | Jeremiah's Call | before I formed you in the womb | Jeremiah 1:1-19 | the-prophets.html#jeremiah
Story | The Potter and the Clay | potter's house | Jeremiah 18:1-12 | the-prophets.html#jeremiah
Story | The Valley of Dry Bones | dry bones live | Ezekiel 37:1-14 | the-prophets.html#ezekiel
Story | Daniel Refuses the King's Food | vegetables and water, Daniel's diet | Daniel 1:1-21 | men-of-the-bible.html#daniel
Story | Nebuchadnezzar's Dream of the Statue | statue of gold silver bronze iron and clay | Daniel 2:1-49 | the-prophets.html#daniel
Story | The Fiery Furnace | Shadrach Meshach and Abednego, fourth man in the fire | Daniel 3:1-30 | courage.html
Story | Nebuchadnezzar's Madness | king eats grass like an ox | Daniel 4:1-37 | the-prophets.html#daniel
Story | The Handwriting on the Wall | Belshazzar's feast, mene mene tekel | Daniel 5:1-31 | the-prophets.html#daniel
Story | Daniel in the Lions' Den | lions den | Daniel 6:1-28 | men-of-the-bible.html#daniel
Story | Daniel's Seventy Weeks | seventy sevens | Daniel 9:20-27 | prayers-in-the-bible.html#daniel
Story | Hosea and Gomer | unfaithful wife, Hosea buys back his wife | Hosea 1:1-3:5 | the-prophets.html#hosea
Story | Jonah and the Big Fish | Jonah and the whale, Jonah runs from God | Jonah 1:1-2:10 | types-of-christ.html#jonah
Story | Jonah and Nineveh | Jonah's anger, the vine | Jonah 3:1-4:11 | the-prophets.html#jonah

Story | The Genealogy of Jesus | family tree of Jesus | Matthew 1:1-17; Luke 3:23-38 | life-of-jesus.html#genealogies
Story | The Annunciation | angel Gabriel visits Mary, let it be to me | Luke 1:26-38 | advent-and-the-incarnation.html#annunciation
Story | Mary Visits Elizabeth | the Magnificat, my soul magnifies the Lord | Luke 1:39-56 | women-of-the-bible.html#mary-mother
Story | The Birth of John the Baptist | Zechariah struck mute, Benedictus | Luke 1:5-25; Luke 1:57-80 | advent-and-the-incarnation.html#zechariah-and-elizabeth
Story | The Birth of Jesus | Christmas, nativity, no room at the inn, manger, Bethlehem | Luke 2:1-20; Matthew 1:18-25 | prophecy-and-fulfillment.html#bethlehem
Story | The Shepherds and the Angels | glory to God in the highest, good news of great joy | Luke 2:8-20 | advent-and-the-incarnation.html#shepherds-and-angels
Story | The Wise Men | Magi, star of Bethlehem, gold frankincense and myrrh | Matthew 2:1-12 | advent-and-the-incarnation.html#magi-and-herod
Story | The Flight to Egypt | Herod kills the babies, escape to Egypt | Matthew 2:13-23 | life-of-jesus.html#birth-of-jesus
Story | Jesus Presented at the Temple | Simeon and Anna, Nunc Dimittis | Luke 2:22-40 | advent-and-the-incarnation.html#simeon-and-anna
Story | The Boy Jesus in the Temple | my Father's house, Jesus at twelve | Luke 2:41-52 | life-of-jesus.html#childhood
Story | John the Baptist Prepares the Way | voice crying in the wilderness, brood of vipers, repent | Matthew 3:1-12; Luke 3:1-20 | life-of-jesus.html#john-the-baptist
Story | The Baptism of Jesus | this is my beloved Son, dove, Jesus baptized | Matthew 3:13-17; Mark 1:9-11; Luke 3:21-22 | the-trinity.html
Story | The Temptation of Jesus | Jesus tempted in the wilderness, forty days, man shall not live by bread alone | Matthew 4:1-11; Luke 4:1-13 | temptation.html
Story | Jesus Calls the First Disciples | fishers of men, follow me | Matthew 4:18-22; Mark 1:16-20 | the-12-apostles.html
Story | Jesus Rejected at Nazareth | the Spirit of the Lord is upon me, a prophet without honor | Luke 4:16-30 | life-of-jesus.html#rejected-at-nazareth
Story | Jesus Clears the Temple | money changers, den of thieves, cleansing the temple | John 2:13-22; Matthew 21:12-17 | tabernacle-and-temple.html#christ-the-true-temple
Story | Jesus and Nicodemus | born again, born of water and the Spirit | John 3:1-21 | encounters-with-jesus.html#nicodemus
Story | For God So Loved the World | John 3:16 | John 3:16-17 | the-gospel.html
Story | The Woman at the Well | Samaritan woman, living water | John 4:1-42 | encounters-with-jesus.html#woman-at-the-well
Story | The Sermon on the Mount | | Matthew 5:1-7:29 | sermon-on-the-mount.html#overview
Story | The Beatitudes | blessed are the poor in spirit | Matthew 5:3-12; Luke 6:20-23 | beatitudes.html
Story | Salt and Light | you are the salt of the earth, light of the world, city on a hill | Matthew 5:13-16 | sermon-on-the-mount.html#salt-and-light
Story | Love Your Enemies | turn the other cheek, go the extra mile | Matthew 5:38-48; Luke 6:27-36 | sermon-on-the-mount.html#retaliation-and-enemies
Story | The Lord's Prayer | Our Father, how to pray | Matthew 6:9-13; Luke 11:1-4 | prayers-in-the-bible.html#lords-prayer
Story | Treasures in Heaven | where your treasure is, you cannot serve God and money | Matthew 6:19-24 | greed-and-materialism.html
Story | Do Not Worry | consider the lilies, birds of the air, seek first the kingdom | Matthew 6:25-34; Luke 12:22-34 | anxiety-and-fear.html
Story | Judge Not | speck and the log, plank in your eye | Matthew 7:1-5; Luke 6:37-42 | sermon-on-the-mount.html#judging-others
Story | Ask, Seek, Knock | ask and it will be given | Matthew 7:7-11 | sermon-on-the-mount.html#ask-seek-knock
Story | The Golden Rule | do unto others | Matthew 7:12; Luke 6:31 | sermon-on-the-mount.html#ask-seek-knock
Story | The Narrow Gate | narrow road, wide gate | Matthew 7:13-14 | sermon-on-the-mount.html#two-ways
Story | The Calling of Matthew | Levi the tax collector, I came to call sinners | Matthew 9:9-13; Mark 2:13-17; Luke 5:27-32 | the-12-apostles.html#matthew
Story | Jesus Sends Out the Twelve | the harvest is plentiful, sheep among wolves | Matthew 10:1-42; Matthew 9:35-38 | life-of-jesus.html#the-twelve
Story | Come to Me, All Who Are Weary | my yoke is easy, rest for your souls | Matthew 11:28-30 | work-rest-and-burnout.html
Story | The Sinful Woman Anoints Jesus | woman with the alabaster jar at Simon's house | Luke 7:36-50 | life-of-jesus.html#sinful-woman
Story | Mary and Martha | Martha distracted, the one thing needed | Luke 10:38-42 | work-rest-and-burnout.html
Teaching | Sabbath Rest | rest from work, the Sabbath was made for man, burnout, weary | Exodus 20:8-11; Mark 2:27; Hebrews 4:9-10 | work-rest-and-burnout.html
Teaching | The Fear of Man Lays a Snare | people-pleasing, approval of man, whoever trusts in the LORD is safe | Proverbs 29:25; Galatians 1:10 | fear-of-man.html
Teaching | Envy and the Prosperity of the Wicked | envy, jealousy, comparison, my feet almost slipped | Psalm 73:1-28 | envy-and-comparison.html
Story | Peter's Confession | you are the Christ, upon this rock, keys of the kingdom | Matthew 16:13-20; Mark 8:27-30 | the-12-apostles.html#simon-peter
Story | Take Up Your Cross | deny yourself, lose your life to find it | Matthew 16:24-26; Luke 9:23-25; Mark 8:34-38 | life-of-jesus.html#peters-confession
Story | The Transfiguration | Moses and Elijah on the mountain, Jesus' face shone | Matthew 17:1-13; Mark 9:2-13; Luke 9:28-36 | life-of-jesus.html#transfiguration
Story | The Woman Caught in Adultery | let him who is without sin cast the first stone, go and sin no more | John 8:1-11 | life-of-jesus.html#woman-caught-in-adultery
Story | The Good Shepherd | I am the good shepherd, lays down his life for the sheep | John 10:1-18 | i-am-statements.html#good-shepherd
Story | Let the Little Children Come | Jesus blesses the children | Mark 10:13-16; Matthew 19:13-15 | kingdom-of-god.html#entering-the-kingdom
Story | The Rich Young Ruler | camel through the eye of a needle | Mark 10:17-31; Matthew 19:16-30; Luke 18:18-30 | greed-and-materialism.html
Story | Zacchaeus | wee little man, sycamore tree, tax collector | Luke 19:1-10 | life-of-jesus.html#zacchaeus
Story | The Greatest Commandment | love the Lord your God, love your neighbor as yourself | Matthew 22:34-40; Mark 12:28-34 | life-of-jesus.html#greatest-commandment
Story | Render to Caesar | taxes to Caesar | Matthew 22:15-22; Mark 12:13-17 | holy-week.html#teaching-in-the-temple
Story | The Widow's Offering | widow's mite, two small coins | Mark 12:41-44; Luke 21:1-4 | money-and-generosity.html
Story | Mary Anoints Jesus at Bethany | perfume, nard | John 12:1-8; Mark 14:3-9 | holy-week.html#anointing-at-bethany
Story | The Triumphal Entry | Palm Sunday, hosanna, Jesus rides a donkey | Matthew 21:1-11; Mark 11:1-11; Luke 19:28-44; John 12:12-19 | prophecy-and-fulfillment.html#triumphal-entry
Story | The Olivet Discourse | signs of the end times, wars and rumors of wars, second coming | Matthew 24:1-51; Mark 13:1-37; Luke 21:5-36 | holy-week.html#teaching-in-the-temple
Story | Jesus Washes the Disciples' Feet | foot washing, servant leadership | John 13:1-17 | holy-week.html#last-supper
Story | The Last Supper | Lord's Supper, communion, this is my body, do this in remembrance | Matthew 26:17-30; Luke 22:7-23; Mark 14:12-26; 1 Corinthians 11:23-26 | baptism-and-the-lords-supper.html#from-passover-to-supper
Story | The Upper Room Discourse | let not your hearts be troubled, I am the way the truth and the life, the Helper | John 14:1-31 | i-am-statements.html#way-truth-life
Story | The Vine and the Branches | I am the true vine, abide in me | John 15:1-17 | i-am-statements.html#true-vine
Story | Jesus' High Priestly Prayer | that they may be one | John 17:1-26 | life-of-jesus.html#high-priestly-prayer
Story | Jesus Prays in Gethsemane | not my will but yours, Garden of Gethsemane | Matthew 26:36-46; Luke 22:39-46; Mark 14:32-42 | prayers-in-the-bible.html#gethsemane
Story | Judas Betrays Jesus | kiss of Judas, thirty pieces of silver, arrest of Jesus | Matthew 26:14-16; Matthew 26:47-56; John 18:1-11 | the-12-apostles.html#judas-iscariot
Story | Peter Denies Jesus | rooster crows, three denials | Matthew 26:69-75; Luke 22:54-62; John 18:15-27 | holy-week.html#arrest-and-trials
Story | Jesus before Pilate | what is truth, Barabbas, crucify him | John 18:28-19:16; Matthew 27:11-26; Luke 23:1-25 | holy-week.html#arrest-and-trials
Story | The Crucifixion | Good Friday, Jesus dies on the cross, Golgotha, Calvary | Matthew 27:32-56; Mark 15:21-41; Luke 23:26-49; John 19:16-37 | prophecy-and-fulfillment.html#crucifixion
Story | It Is Finished | last words of Jesus, my God why have you forsaken me | John 19:28-30; Matthew 27:45-50 | seven-sayings-from-the-cross.html#it-is-finished
Story | The Thief on the Cross | today you will be with me in paradise | Luke 23:39-43 | seven-sayings-from-the-cross.html#today-in-paradise
Story | The Burial of Jesus | Joseph of Arimathea, guards at the tomb | Matthew 27:57-66; John 19:38-42 | holy-week.html#burial
Story | The Resurrection | Easter, empty tomb, he is risen | Matthew 28:1-10; Mark 16:1-8; Luke 24:1-12; John 20:1-18 | prophecy-and-fulfillment.html#resurrection
Story | Mary Magdalene at the Tomb | Jesus appears to Mary | John 20:11-18 | women-of-the-bible.html#mary-magdalene
Story | The Road to Emmaus | did not our hearts burn | Luke 24:13-35 | encounters-with-jesus.html#road-to-emmaus
Story | Doubting Thomas | my Lord and my God, put your finger here | John 20:24-29 | the-12-apostles.html#thomas
Story | Jesus Restores Peter | do you love me, feed my sheep, breakfast on the beach | John 21:15-19 | encounters-with-jesus.html#peter-restored
Story | The Great Commission | go and make disciples of all nations | Matthew 28:16-20; Mark 16:15 | the-church.html#great-commission
Story | The Ascension | Jesus taken up into heaven | Acts 1:6-11; Luke 24:50-53 | life-of-jesus.html#ascension
Story | Pentecost | Holy Spirit comes, tongues of fire, Peter's sermon, 3,000 saved | Acts 2:1-47 | gifts-of-the-holy-spirit.html
Story | Peter and John Heal the Lame Man | silver and gold have I none, Beautiful Gate | Acts 3:1-26 | the-book-of-acts.html#lame-man-healed
Story | Ananias and Sapphira | lying to the Holy Spirit | Acts 5:1-11 | the-book-of-acts.html#ananias-and-sapphira
Story | The Stoning of Stephen | first martyr | Acts 6:8-7:60 | prayers-in-the-bible.html#stephen
Story | Philip and the Ethiopian | Ethiopian eunuch | Acts 8:26-40 | leaders-of-the-early-church.html#philip-the-evangelist
Story | Lydia's Conversion | Lydia, seller of purple, first convert in Europe, the Macedonian call | Acts 16:11-15 | leaders-of-the-early-church.html#lydia
Story | Priscilla and Aquila Teach Apollos | tentmakers, Apollos, the way of God more accurately | Acts 18:24-28 | leaders-of-the-early-church.html#apollos
Story | Paul and Barnabas Part Ways | John Mark, sharp disagreement, Barnabas and Mark | Acts 15:36-41 | leaders-of-the-early-church.html#john-mark
Story | The Conversion of Saul | road to Damascus, Paul's conversion, scales fell from his eyes | Acts 9:1-19 | men-of-the-bible.html#paul
Story | Peter's Vision and Cornelius | sheet from heaven, unclean animals, gospel to the Gentiles | Acts 10:1-48 | the-book-of-acts.html#peter-and-cornelius
Story | Peter Freed from Prison | angel frees Peter, Rhoda | Acts 12:1-19 | angels-and-demons.html#guardian-angels
Story | Paul's First Missionary Journey | Paul and Barnabas | Acts 13:1-14:28 | leaders-of-the-early-church.html#barnabas
Story | The Jerusalem Council | circumcision debate | Acts 15:1-35 | leaders-of-the-early-church.html#james-brother-of-jesus
Story | Paul and Silas in Prison | Philippian jailer, singing in prison, earthquake, what must I do to be saved | Acts 16:16-40 | leaders-of-the-early-church.html#silas
Story | Paul at Athens | Mars Hill, to an unknown god, Areopagus | Acts 17:16-34 | sharing-your-faith.html
Story | Paul's Shipwreck | storm at sea, Malta, snake bite | Acts 27:1-28:10 | the-book-of-acts.html#pauls-shipwreck

Teaching | The Romans Road | all have sinned, the wages of sin is death, how to be saved | Romans 3:23; Romans 6:23; Romans 5:8; Romans 10:9-10 | the-gospel.html
Teaching | Justified by Faith | no one is righteous, righteousness of God through faith | Romans 3:21-26; Romans 5:1-11 | the-gospel.html
Teaching | No Condemnation in Christ | there is therefore now no condemnation, shame and guilt | Romans 8:1-4 | shame-and-guilt.html
Teaching | Nothing Can Separate Us from God's Love | more than conquerors, if God is for us | Romans 8:31-39 | promises-of-god.html#victory
Teaching | All Things Work Together for Good | Romans 8:28 | Romans 8:28-30 | promises-of-god.html
Teaching | A Living Sacrifice | renew your mind, be transformed, do not be conformed | Romans 12:1-2 | worship.html#overview
Teaching | The Love Chapter | love is patient love is kind, faith hope and love | 1 Corinthians 13:1-13 | fruits-of-the-spirit.html#love
Teaching | The Body of Christ | many members one body, spiritual gifts | 1 Corinthians 12:1-31 | gifts-of-the-holy-spirit.html
Teaching | The Resurrection Chapter | O death where is your sting | 1 Corinthians 15:1-58 | heaven-and-the-last-things.html#resurrection-of-the-body
Teaching | A New Creation | the old has gone the new has come | 2 Corinthians 5:17-21 | identity-and-self-worth.html
Teaching | Paul's Thorn in the Flesh | my grace is sufficient, power made perfect in weakness | 2 Corinthians 12:7-10 | suffering.html
Teaching | The Fruit of the Spirit | love joy peace patience | Galatians 5:16-26 | fruits-of-the-spirit.html
Teaching | Saved by Grace through Faith | not by works | Ephesians 2:1-10 | the-gospel.html
Teaching | Husbands and Wives | wives submit, husbands love your wives as Christ loved the church | Ephesians 5:21-33 | marriage-and-family.html
Teaching | The Armor of God | belt of truth, breastplate of righteousness, shield of faith, sword of the Spirit | Ephesians 6:10-20 | armor-of-god.html
Teaching | The Humility of Christ | Christ emptied himself, every knee will bow | Philippians 2:1-11 | pride.html
Teaching | Do Not Be Anxious about Anything | peace that passes understanding | Philippians 4:4-9 | anxiety-and-fear.html
Teaching | I Can Do All Things through Christ | contentment, secret of being content | Philippians 4:10-13 | envy-and-comparison.html
Teaching | The Coming of the Lord | rapture, caught up in the clouds, dead in Christ will rise | 1 Thessalonians 4:13-18 | heaven-and-the-last-things.html#christs-return
Teaching | All Scripture Is God-Breathed | inspiration of Scripture | 2 Timothy 3:14-17 | spiritual-disciplines.html
Teaching | The Hall of Faith | faith chapter, faith is the assurance of things hoped for | Hebrews 11:1-40 | heroes-of-faith.html#overview
Teaching | Run the Race | cloud of witnesses, looking to Jesus | Hebrews 12:1-3 | aging-and-finishing-well.html#finishing-the-race
Teaching | Count It All Joy | trials, testing of your faith | James 1:2-18 | suffering.html
Teaching | Faith without Works Is Dead | faith and works | James 2:14-26 | words-of-salvation.html#faith
Teaching | Taming the Tongue | the tongue is a fire | James 3:1-12 | anger.html
Teaching | Always Be Ready to Give an Answer | reason for the hope, sharing your faith, evangelism, witnessing | 1 Peter 3:15 | sharing-your-faith.html
Teaching | If We Confess Our Sins | he is faithful and just to forgive | 1 John 1:5-10 | unforgiveness-and-bitterness.html
Teaching | God Is Love | perfect love casts out fear | 1 John 4:7-21 | attributes-of-god.html
Teaching | The Lord Is My Shepherd | Psalm 23, valley of the shadow of death | Psalms 23:1-6 | i-am-statements.html#good-shepherd
Teaching | Psalm 91 | shelter of the Most High, under his wings | Psalms 91:1-16 | promises-of-god.html
Teaching | Psalm 139 | fearfully and wonderfully made, you knit me together | Psalms 139:1-24 | identity-and-self-worth.html
Teaching | Trust in the Lord with All Your Heart | lean not on your own understanding | Proverbs 3:5-6 | knowing-gods-will.html
Teaching | The Wife of Noble Character | Proverbs 31 woman, virtuous woman | Proverbs 31:10-31 | marriage-and-family.html
Teaching | A Time for Everything | a time to be born and a time to die | Ecclesiastes 3:1-8 | the-wisdom-books.html#a-time-for-everything
Teaching | Unto Us a Child Is Born | Wonderful Counselor, Prince of Peace | Isaiah 9:6-7 | prophecy-and-fulfillment.html
Teaching | Immanuel | virgin shall conceive | Isaiah 7:14 | prophecy-and-fulfillment.html#virgin-birth
Teaching | They Shall Mount Up with Wings like Eagles | those who wait on the Lord | Isaiah 40:28-31 | waiting-and-uncertainty.html
Teaching | Fear Not, for I Am with You | I will strengthen you, my righteous right hand | Isaiah 41:10 | anxiety-and-fear.html
Teaching | The Suffering Servant | by his wounds we are healed, he was pierced for our transgressions | Isaiah 52:13-53:12 | prophecy-and-fulfillment.html#suffering-servant
Teaching | Plans to Prosper You | I know the plans I have for you | Jeremiah 29:11-14 | promises-of-god.html
Teaching | The New Covenant | I will write my law on their hearts | Jeremiah 31:31-34 | covenants.html#new-covenant
Teaching | His Mercies Are New Every Morning | great is your faithfulness | Lamentations 3:22-24 | grief-and-loss.html
Teaching | Do Justice, Love Mercy, Walk Humbly | what does the Lord require | Micah 6:8 | the-prophets.html#micah
Teaching | Born in Bethlehem | ruler from Bethlehem | Micah 5:2 | prophecy-and-fulfillment.html#bethlehem
Teaching | Bring the Whole Tithe | storehouse, test me in this | Malachi 3:8-12 | greed-and-materialism.html
Teaching | The Letters to the Seven Churches | Ephesus, Laodicea, lukewarm, first love | Revelation 2:1-3:22 | the-book-of-revelation.html#seven-churches
Teaching | The Throne Room of Heaven | holy holy holy, the Lamb who was slain, worthy is the Lamb | Revelation 4:1-5:14 | worship.html#heavens-worship
Teaching | The Four Horsemen | seven seals | Revelation 6:1-17 | the-book-of-revelation.html#four-horsemen
Teaching | The Mark of the Beast | 666, the beast from the sea | Revelation 13:1-18 | the-book-of-revelation.html#mark-of-the-beast
Teaching | The Millennium | thousand years, Satan bound | Revelation 20:1-10 | heaven-and-the-last-things.html#the-millennium
Teaching | The Great White Throne | final judgment, book of life | Revelation 20:11-15 | heaven-and-the-last-things.html#judgment
Teaching | The New Heaven and New Earth | no more tears, new Jerusalem, streets of gold | Revelation 21:1-22:5 | heaven-and-the-last-things.html#new-heavens-and-new-earth
Teaching | Holy Week | Passion Week, Holy Week timeline, last week of Jesus, Good Friday, Easter week | Luke 18:31-33; Mark 11:1-11 | holy-week.html#overview
Teaching | The Seven Sayings from the Cross | seven last words, Father forgive them, it is finished, into your hands I commit my spirit | Luke 23:34; Luke 23:43; John 19:26-27; Matthew 27:46; John 19:28; John 19:30; Luke 23:46 | seven-sayings-from-the-cross.html#overview
Teaching | Evidence for the Resurrection | is the resurrection true, empty tomb evidence, five hundred witnesses | 1 Corinthians 15:3-8 | holy-week.html#evidence-for-the-resurrection
Teaching | The Promise of the Helper | Comforter, Advocate, Paraclete, Spirit of truth, it is to your advantage that I go away | John 14:15-31; John 16:5-15 | the-holy-spirit.html#the-promise
Teaching | Be Filled with the Spirit | Spirit-filled, walk by the Spirit, keep in step with the Spirit | Ephesians 5:18-21; Galatians 5:16-25 | the-holy-spirit.html#filling-and-walking
Teaching | Sealed with the Holy Spirit | seal, guarantee, down payment of our inheritance | Ephesians 1:13-14; Ephesians 4:30 | the-holy-spirit.html#indwelling-and-sealing
Teaching | Blasphemy Against the Holy Spirit | unpardonable sin, unforgivable sin, Beelzebul | Matthew 12:22-32; Mark 3:22-30 | the-holy-spirit.html#blasphemy
Teaching | Angels | ministering spirits, archangel, guardian angels, cherubim, seraphim | Hebrews 1:14; Psalm 91:11 | angels-and-demons.html#what-angels-are
Teaching | Spiritual Warfare | resist the devil, demons, the enemy, Satan, unseen battle | Ephesians 6:10-18; James 4:7 | angels-and-demons.html#spiritual-warfare
Teaching | The Tabernacle and Temple | tent of meeting, holy of holies, mercy seat, ark of the covenant, priesthood | Exodus 25:8-9; Hebrews 9:1-12 | tabernacle-and-temple.html#overview
Story | The Veil Torn in Two | temple curtain torn, from top to bottom | Matthew 27:51; Hebrews 10:19-22 | tabernacle-and-temple.html#the-veil
Teaching | The Five Offerings | burnt offering, grain offering, peace offering, sin offering, guilt offering | Leviticus 1:1-7:38 | tabernacle-and-temple.html#the-sacrifices
Teaching | Adopted as Children of God | Abba Father, spirit of adoption, heirs of God | Galatians 4:4-7; Romans 8:15-17 | words-of-salvation.html#adoption
Teaching | Christ Our Propitiation | mercy seat, atoning sacrifice, wrath turned away | Romans 3:21-26; 1 John 2:2; 1 John 4:10 | words-of-salvation.html#propitiation
Teaching | Ambassadors of Reconciliation | be reconciled to God, ministry of reconciliation | 2 Corinthians 5:18-21 | words-of-salvation.html#reconciliation
Teaching | Work Out Your Salvation | fear and trembling, God who works in you, sanctification | Philippians 2:12-13 | holiness-and-sanctification.html#gods-work-and-ours
Teaching | Church Discipline | if your brother sins against you, tell it to the church, restore him gently, conflict | Matthew 18:15-20; Galatians 6:1 | the-church.html#church-discipline
Teaching | Qualifications for Elders and Deacons | overseer, bishop, pastor, above reproach, husband of one wife | 1 Timothy 3:1-13; Titus 1:5-9 | the-church.html#elders-and-pastors
Story | Seven Chosen to Serve | first deacons, widows overlooked, wait on tables, Stephen chosen | Acts 6:1-7 | the-church.html#deacons
Teaching | A Royal Priesthood | living stones, spiritual house, chosen race, holy nation | 1 Peter 2:4-10 | the-church.html#temple-and-priesthood
Teaching | How We Got the Bible | canon of Scripture, inspiration, inerrancy, Bible manuscripts, Dead Sea Scrolls, Apocrypha, Bible translations | 2 Timothy 3:16-17; 2 Peter 1:20-21 | how-we-got-the-bible.html#overview
Teaching | The Law, the Prophets and the Psalms | Old Testament canon, Tanakh, Hebrew Bible | Luke 24:44 | how-we-got-the-bible.html#old-testament-canon
Teaching | Paul's Letters as Scripture | New Testament canon, the other Scriptures | 2 Peter 3:15-16 | how-we-got-the-bible.html#new-testament-canon
Teaching | Waiting on the Lord | waiting, uncertainty, God's timing, wait for the LORD | Psalm 27:13-14; Psalm 40:1-3; Lamentations 3:25-26 | waiting-and-uncertainty.html
Teaching | Words That Give Grace | gossip, speech, death and life are in the power of the tongue, corrupting talk | Ephesians 4:29; Proverbs 18:21; Colossians 4:6 | the-tongue.html
Teaching | Iron Sharpens Iron | friendship, friends, accountability, faithful are the wounds of a friend | Proverbs 27:17; Proverbs 27:6; Proverbs 17:17 | friendship-and-community.html
Story | Jacob and Esau Reconcile | Esau ran to meet him, brothers embrace, reconciliation | Genesis 33:1-11 | conflict-and-reconciliation.html
Story | The Macedonian Call | come over to Macedonia and help us, forbidden by the Spirit, guidance | Acts 16:6-10 | knowing-gods-will.html
Teaching | God Loves a Cheerful Giver | giving, generosity, tithe, sow bountifully | 2 Corinthians 9:6-8 | money-and-generosity.html
Teaching | Praying for the Sick | anointing with oil, call for the elders, the prayer of faith, healing | James 5:13-16 | sickness-and-healing.html
Teaching | Made in the Image of God | imago Dei, let us make man, male and female he created them | Genesis 1:26-28 | creation-and-the-fall.html#image-of-god
Teaching | The First Gospel | protoevangelium, he shall bruise your head, seed of the woman | Genesis 3:15 | creation-and-the-fall.html#the-first-gospel
Teaching | Adam and Christ | original sin, in Adam all die, the last Adam | Romans 5:12-21; 1 Corinthians 15:21-22 | creation-and-the-fall.html#adam-and-christ
Teaching | The Exodus | out of Egypt, let my people go, wilderness wanderings, forty years | Exodus 12:31-42; 1 Corinthians 10:1-11 | exodus-and-wilderness.html#overview
Story | The Death of Moses | Mount Nebo, Moses sees the Promised Land | Deuteronomy 34:1-12 | exodus-and-wilderness.html#edge-of-the-land
Teaching | Names and Titles of Jesus | Son of God, Son of Man, Messiah, Lamb of God, King of kings, Alpha and Omega | Philippians 2:9-11; Matthew 16:13-16 | names-of-jesus.html#overview
Teaching | The Word Became Flesh | Logos, in the beginning was the Word, incarnation | John 1:1-14 | names-of-jesus.html#the-word
Teaching | Behold the Lamb of God | takes away the sin of the world | John 1:29-36 | names-of-jesus.html#lamb-of-god
Teaching | You Have Heard That It Was Said | anger is murder, lust is adultery, divorce, oaths, eye for an eye | Matthew 5:21-48 | sermon-on-the-mount.html#anger
Teaching | Giving, Prayer and Fasting in Secret | practice your righteousness, hypocrites, your Father who sees in secret | Matthew 6:1-18 | sermon-on-the-mount.html#giving
Teaching | The Kingdom of God | kingdom of heaven, the kingdom is at hand, already and not yet, thy kingdom come | Mark 1:14-15; Matthew 6:10 | kingdom-of-god.html#overview
Teaching | Seek First the Kingdom | seek first his righteousness, priorities, all these things will be added | Matthew 6:33 | kingdom-of-god.html#seeking-first-the-kingdom
Teaching | Worship in Spirit and Truth | true worshipers, God is spirit | John 4:19-26 | worship.html#spirit-and-truth
Teaching | Psalms, Hymns and Spiritual Songs | singing in church, worship music, sing to the Lord | Colossians 3:16; Ephesians 5:18-20 | worship.html#singing
Teaching | To Obey Is Better Than Sacrifice | obedience, empty worship, let justice roll down | 1 Samuel 15:22-23; Amos 5:21-24 | worship.html#worship-and-obedience
Teaching | Teach Them to Your Children | parenting, raising children, train up a child, family devotions | Deuteronomy 6:4-9; Ephesians 6:4; Proverbs 22:6 | parenting.html
Teaching | The Gift of Singleness | single, unmarried, dating, undivided devotion, unequally yoked | 1 Corinthians 7:7; 1 Corinthians 7:32-35; 2 Corinthians 6:14 | singleness-and-dating.html
Teaching | Hope as an Anchor for the Soul | sure and steadfast anchor, living hope | Hebrews 6:17-20; 1 Peter 1:3-5 | hope.html
Teaching | Give Thanks in All Circumstances | thankfulness, gratitude, rejoice always, joy | 1 Thessalonians 5:16-18; Philippians 4:4-7 | gratitude-and-joy.html
Teaching | Be Strong and Courageous | courage, do not be afraid, the LORD your God is with you | Joshua 1:6-9; Deuteronomy 31:6 | courage.html
Teaching | Teach Us to Number Our Days | aging, old age, gray hair, finishing well, legacy | Psalm 90:12; Psalm 71:17-18; Psalm 92:12-15 | aging-and-finishing-well.html
Teaching | The Letters of Paul | epistles, Pauline letters, prison letters, pastoral letters | Romans 1:1-7 | the-letters-of-paul.html#overview
Story | Paul and Onesimus | runaway slave, charge that to my account, Philemon | Philemon 1:8-21 | the-letters-of-paul.html#philemon
Teaching | What Is Faith? | assurance of things hoped for, without faith it is impossible to please God | Hebrews 11:1; Hebrews 11:6 | heroes-of-faith.html#what-faith-is
Story | Enoch Walked with God | taken up, did not see death | Genesis 5:21-24; Hebrews 11:5 | heroes-of-faith.html#enoch
Teaching | Advent | waiting for Christ, first and second coming, Christmas season | Isaiah 9:6-7; Galatians 4:4-5; Titus 2:13 | advent-and-the-incarnation.html#overview
Story | Joseph's Dream | angel appears to Joseph, Joseph son of David, he will save his people from their sins | Matthew 1:18-25 | advent-and-the-incarnation.html#joseph
Teaching | Why God Became Man | incarnation, emptied himself, kenosis, made like his brothers | Hebrews 2:14-18; Philippians 2:5-11 | advent-and-the-incarnation.html#why-god-became-man
Teaching | Law and Grace | not under law but under grace, shall we sin that grace may abound | Romans 6:1-23; Galatians 3:10-24 | law-and-grace.html#overview
Teaching | Legalism | yoke of slavery, do not handle do not taste, works righteousness | Galatians 5:1-12; Colossians 2:16-23 | law-and-grace.html#legalism
Teaching | Christ Fulfilled the Law | not to abolish but to fulfill, not an iota not a dot | Matthew 5:17-20 | law-and-grace.html#christ-fulfilled-the-law
Teaching | Grace Teaches Us | training us to renounce ungodliness, zealous for good works | Titus 2:11-14 | law-and-grace.html#grace-teaches-us
Teaching | Be Holy, for I Am Holy | holiness, sanctification, called to be holy | 1 Peter 1:15-16; Hebrews 12:14 | holiness-and-sanctification.html#overview
Teaching | Put Off the Old Self, Put On the New | old man new man, new self | Ephesians 4:22-24; Colossians 3:1-17 | holiness-and-sanctification.html#putting-off-and-putting-on
Teaching | Dead to Sin, Alive to God | union with Christ, shall we continue in sin | Romans 6:1-14 | holiness-and-sanctification.html#union-with-christ
Teaching | That You May Know You Have Eternal Life | assurance of salvation, how do I know I'm saved | 1 John 5:11-13 | assurance-of-salvation.html#overview
Teaching | No One Will Snatch Them Out of My Hand | eternal security, once saved always saved, can I lose my salvation | John 10:27-29; Romans 8:38-39 | assurance-of-salvation.html#the-promises
Teaching | Lord, Lord, I Never Knew You | false assurance, false converts | Matthew 7:21-23 | assurance-of-salvation.html#false-assurance
Teaching | Technology and Social Media | screen time, smartphones, phone addiction, internet, video games, social media | Ephesians 5:15-16; 1 Corinthians 6:12; Psalm 101:3 | technology-and-social-media.html
Teaching | Losing a Job | job loss, laid off, fired, unemployment, looking for work, career change | Matthew 6:25-34; Philippians 4:19; Proverbs 16:9 | job-loss-and-career-change.html
Teaching | Whatever You Do, Work Heartily | work as for the Lord, calling, vocation | Colossians 3:23-24 | job-loss-and-career-change.html
Teaching | Honor Your Father and Mother in Old Age | caring for aging parents, elderly parents, caregiving, dementia, nursing home | Exodus 20:12; 1 Timothy 5:4-8; John 19:26-27 | caring-for-aging-parents.html
Teaching | Infertility and Pregnancy Loss | barren, miscarriage, stillbirth, childless, trying to conceive, empty arms | 1 Samuel 1:10-11; Psalm 139:13-16; 2 Samuel 12:23 | infertility-and-pregnancy-loss.html
Teaching | The God Who Sees | El Roi, you are a God of seeing, Hagar in the wilderness | Genesis 16:13 | infertility-and-pregnancy-loss.html
Teaching | The Crusades | crusaders, holy war, Urban II, Saladin, Richard the Lionheart, Templars, Deus vult | Matthew 26:52; John 18:36 | the-crusades.html#overview
Story | The First Crusade | Clermont, Peter the Hermit, siege of Antioch, fall of Jerusalem 1099 | Matthew 26:52 | the-crusades.html#first-crusade
Story | The Sack of Constantinople | Fourth Crusade, 1204, Venice, Eastern Orthodox | Romans 12:17-21 | the-crusades.html#later-crusades
Teaching | Were the Crusades Christian? | what about the Crusades, Christendom, just war, indulgences | Matthew 7:21-23; 2 Corinthians 10:3-5 | the-crusades.html#answering-the-objection
Teaching | Church History | history of the church, early church, church fathers, timeline of Christianity | Matthew 16:18; Hebrews 12:1 | church-history.html#overview
Teaching | The Council of Nicaea | Nicene Creed, Arius, Athanasius, Constantine, deity of Christ | John 1:1-14 | church-history.html#constantine-and-the-councils
Teaching | The Early Church Martyrs | persecution, Polycarp, Perpetua, blood of the martyrs | Revelation 2:10; Matthew 5:11-12 | church-history.html#persecution-and-the-martyrs
Teaching | The Protestant Reformation | Martin Luther, 95 theses, five solas, Calvin, Tyndale, justification by faith | Romans 1:17; Ephesians 2:8-9 | church-history.html#the-reformation
Teaching | The Great Awakening | revival, Whitefield, Wesley, Jonathan Edwards, Methodists | Habakkuk 2:14 | church-history.html#the-great-awakenings
Teaching | Christian Denominations | denominations, Protestant Catholic Orthodox differences, which church is right | John 17:20-23; Ephesians 4:3-6 | denominations.html#overview
Teaching | The Apostles' Creed and the Nicene Creed | creeds, what all Christians believe | 1 Corinthians 15:3-4; Jude 1:3 | denominations.html#what-christians-share
Teaching | Infant Baptism or Believer's Baptism | paedobaptism, credobaptism, baby baptism | Acts 2:38-41; Romans 6:3-4 | denominations.html#main-differences
Teaching | Calvinism and Arminianism | predestination, free will, election, TULIP | Ephesians 1:4-5; Romans 8:29-30 | denominations.html#main-differences
Teaching | How to Choose a Church | finding a church, church shopping, healthy church | Hebrews 10:24-25; Acts 2:42 | denominations.html#choosing-a-church
Teaching | Heroes of Church History | church history biographies, Christian heroes, famous Christians, missionaries, reformers, martyrs | Hebrews 13:7; Hebrews 12:1 | heroes-of-church-history.html#overview
Teaching | Remember Your Leaders | imitate their faith, Christian biography, those who spoke the word of God | Hebrews 13:7 | heroes-of-church-history.html#overview
Story | Martin Luther and the Reformation | 95 Theses, Here I stand, Diet of Worms, justification by faith | Romans 1:16-17 | heroes-of-church-history.html#martin-luther
Story | William Tyndale and the English Bible | first English New Testament, ploughboy, Bible translation martyr | Psalm 119:105 | heroes-of-church-history.html#william-tyndale
Story | Missionary Heroes | William Carey, Hudson Taylor, Adoniram Judson, Amy Carmichael, Jim Elliot, Great Commission | Matthew 28:19-20 | heroes-of-church-history.html#william-carey
Story | Corrie ten Boom and Forgiveness | The Hiding Place, Ravensbrück, forgiving enemies | Matthew 5:44 | heroes-of-church-history.html#corrie-ten-boom
Teaching | 2027 Study Path | Bible in a year, reading plan, study plan, what to study this year, chronological Bible | Psalm 119:105; Luke 24:27 | study-path-2027.html#overview
Teaching | Reading the Bible in a Year | daily Bible reading, through the Bible, Bible reading plan | Psalm 1:2-3; 2 Timothy 3:16-17 | study-path-2027.html#overview
Teaching | Should I Be Baptized? | getting baptized, what prevents me from being baptized, rebaptism, baptized as a baby | Acts 8:36-38; Acts 16:30-33 | baptism-and-the-lords-supper.html#should-i-be-baptized
Teaching | Does Baptism Save You? | is baptism necessary for salvation, baptismal regeneration | Ephesians 2:8-9; Acts 2:38; 1 Peter 3:21 | baptism-and-the-lords-supper.html#does-baptism-save
Teaching | The Meaning of Baptism | buried with him by baptism, immersion | Romans 6:3-5; Colossians 2:12 | baptism-and-the-lords-supper.html#what-baptism-means
Teaching | How to Take Communion | taking the Lord's Supper unworthily, let a person examine himself, unworthy manner, discerning the body | 1 Corinthians 11:17-34 | baptism-and-the-lords-supper.html#examine-yourself
Teaching | Reasons to Believe | apologetics, defending the faith, is Christianity true, evidence for Christianity | 1 Peter 3:15-16; Luke 1:1-4 | reasons-to-believe.html#overview
Teaching | Does God Exist? | evidence for God, creation points to God, atheism, agnostic | Romans 1:19-20; Psalm 19:1-4 | reasons-to-believe.html#the-world-around-us
Teaching | Can We Trust the Gospels? | contradictions in the Bible, are the Gospels reliable, eyewitnesses | Luke 1:1-4; 2 Peter 1:16 | reasons-to-believe.html#can-we-trust-the-gospels
Teaching | Is Jesus the Only Way? | other religions, exclusivity of Christ, those who never heard | John 14:6; Acts 4:12 | reasons-to-believe.html#hard-questions
Teaching | Divorce and Remarriage | grounds for divorce, exception clause, unbelieving spouse leaves, separation, certificate of divorce | Matthew 19:3-9; 1 Corinthians 7:10-16 | divorce-and-separation.html
Teaching | When Home Is Not Safe | domestic abuse, domestic violence, abusive husband, abusive wife | Psalm 11:5; Proverbs 27:12 | divorce-and-separation.html#safety
Teaching | Father, Forgive Them | first saying from the cross, Jesus prays for his enemies, they know not what they do | Luke 23:34; Acts 7:60 | seven-sayings-from-the-cross.html#father-forgive-them
Story | Woman, Behold Your Son | behold your mother, Jesus entrusts Mary to John, beloved disciple at the cross | John 19:25-27 | seven-sayings-from-the-cross.html#behold-your-son
Teaching | My God, My God, Why Have You Forsaken Me | cry of dereliction, Eli Eli lema sabachthani, Eloi Eloi, fourth saying from the cross | Matthew 27:46; Mark 15:34; Psalms 22:1 | seven-sayings-from-the-cross.html#my-god-my-god
Teaching | I Thirst | fifth saying from the cross, sour wine, hyssop branch | John 19:28-29; Psalms 69:21 | seven-sayings-from-the-cross.html#i-thirst
Teaching | Into Your Hands I Commit My Spirit | last words of Jesus, Father into your hands, seventh saying from the cross | Luke 23:46; Psalms 31:5 | seven-sayings-from-the-cross.html#into-your-hands
Teaching | Encounters with Jesus | people who met Jesus, one-on-one conversations with Jesus, personal evangelism | Luke 19:10; John 3:1-21; John 4:1-42 | encounters-with-jesus.html#overview
Story | Nicodemus Defends Jesus | does our law judge a man, Nicodemus before the council | John 7:50-52 | encounters-with-jesus.html#nicodemus
Story | Martha's Confession | do you believe this, you are the Christ the Son of God, Martha at Lazarus' tomb | John 11:20-27 | encounters-with-jesus.html#mary-and-martha
Teaching | Hate Your Father and Mother | hate father and mother, hating your family, loves father or mother more than me | Luke 14:26-27; Matthew 10:37-38 | hard-sayings-of-jesus.html#hate-father-and-mother
Teaching | Let the Dead Bury Their Own Dead | let the dead bury the dead, hand to the plow, no looking back, let me first bury my father | Luke 9:57-62; Matthew 8:18-22 | hard-sayings-of-jesus.html#let-the-dead-bury
Teaching | Not Peace but a Sword | I came not to bring peace, division in families, a man's enemies in his own household | Matthew 10:34-39; Luke 12:49-53 | hard-sayings-of-jesus.html#not-peace-but-a-sword
Teaching | If Your Hand Causes You to Sin | cut off your hand, tear out your eye, pluck out your eye, gouge out your eye | Matthew 5:29-30; Matthew 18:8-9; Mark 9:43-48 | hard-sayings-of-jesus.html#cut-off-your-hand
Teaching | Eat My Flesh and Drink My Blood | eat the flesh of the Son of Man, this is a hard saying, to whom shall we go, many disciples turned back | John 6:53-69; John 6:47-51 | hard-sayings-of-jesus.html#eat-my-flesh
Teaching | This Generation Will Not Pass Away | this generation, lesson of the fig tree, no one knows the day or hour | Mark 13:28-32; Matthew 24:32-36; Luke 21:29-33 | hard-sayings-of-jesus.html#this-generation
Teaching | He Descended into Hell | descent into hell, descended to the dead, harrowing of hell, spirits in prison, where was Jesus on Holy Saturday | 1 Peter 3:18-20; Acts 2:27-31; Ephesians 4:8-10 | the-apostles-creed.html#descended
Teaching | The Virgin Birth | conceived by the Holy Spirit, born of the virgin Mary, virginal conception | Matthew 1:18-25; Luke 1:26-38 | the-apostles-creed.html#born-of-the-virgin
Teaching | Seated at the Right Hand of God | right hand of the Father, session of Christ, Christ intercedes for us | Hebrews 1:3; Romans 8:34; Acts 7:55-56 | the-apostles-creed.html#ascended
Teaching | The Communion of Saints | holy catholic church, universal church, fellowship of believers | Hebrews 12:22-24; 1 John 1:3; Acts 2:42 | the-apostles-creed.html#the-church
Teaching | The Resurrection of the Body | life everlasting, glorified body, resurrection body | 1 Corinthians 15:42-44; Philippians 3:20-21 | the-apostles-creed.html#resurrection-and-life
Teaching | As the Deer Pants for Water | as a deer pants for flowing streams, my soul thirsts for God, why are you cast down O my soul, spiritual dryness | Psalm 42:1-11; Psalm 43:1-5 | spiritual-dryness.html
Teaching | How Long, O LORD? | will you forget me forever, hide your face from me, when God feels distant | Psalm 13:1-6 | spiritual-dryness.html
Teaching | My Soul Thirsts for You | dry and weary land where there is no water, earnestly I seek you | Psalm 63:1-8 | spiritual-dryness.html
Teaching | The Dark Night of the Soul | God feels silent, walks in darkness and has no light, John of the Cross | Isaiah 50:10 | spiritual-dryness.html
Teaching | Perfectionism | never good enough, fear of failure, performance, earning God's approval, drivenness, perfectionist | Philippians 3:12-14; Galatians 3:1-3; 2 Corinthians 12:9-10 | perfectionism.html
Teaching | Be Perfect as Your Father Is Perfect | teleios, complete, mature, Matthew 5:48 meaning | Matthew 5:43-48; Luke 6:36 | perfectionism.html
Teaching | Counting Everything as Loss | Paul's resume, rubbish, surpassing worth of knowing Christ, confidence in the flesh | Philippians 3:4-11 | perfectionism.html
Teaching | Pressing On Toward the Goal | not that I have already obtained, forgetting what lies behind, upward call | Philippians 3:12-14 | perfectionism.html
Teaching | He Remembers That We Are Dust | as a father shows compassion, he knows our frame | Psalms 103:13-14 | perfectionism.html
Teaching | Church Hurt | hurt by the church, wounded by Christians, spiritual abuse, disillusioned with church, betrayed by a pastor, church trauma | Psalm 55:12-14; 3 John 1:9-10; 2 Timothy 4:16-17; Ezekiel 34:1-16 | church-hurt.html#understanding
Story | Diotrephes | who likes to put himself first, put out of the church | 3 John 1:9-10 | church-hurt.html#understanding
Teaching | False Shepherds | bad shepherds, shepherds who feed themselves, abusive leaders | Ezekiel 34:1-16; 1 Peter 5:2-4 | church-hurt.html#what-scripture-teaches
Story | Paul Deserted at His First Defense | all deserted me, the Lord stood by me | 2 Timothy 4:16-17 | church-hurt.html#what-scripture-teaches
Teaching | Who May Dwell on God's Holy Hill | who shall sojourn in your tent, walks blamelessly, speaks truth in his heart, integrity | Psalm 15:1-5 | honesty-and-integrity.html
Teaching | Walking in Integrity | honesty, false balance, just weight, faithful in a very little, the same in private and public | Proverbs 10:9; Proverbs 11:1; Proverbs 11:3; Luke 16:10 | honesty-and-integrity.html
Teaching | Put Away Falsehood | do not lie to one another, put off the old self, speak the truth with your neighbor | Ephesians 4:25; Colossians 3:9-10 | honesty-and-integrity.html
Teaching | The Apostles' Creed | I believe in God the Father almighty, Old Roman Symbol, baptismal creed, creed line by line | 1 Corinthians 15:3-4; Romans 10:9 | the-apostles-creed.html#overview
"""
