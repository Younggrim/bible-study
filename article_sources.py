#!/usr/bin/env python3
"""
The allowed article sources, and the per-page picks that fill the Articles tab.

This is the single source of truth for the Articles feature, imported by
add_articles.py (which writes the HTML) and check_new_articles.py (which polls
the sources weekly). Keeping the allow list and the picks in one module means
the writer and the poller can never disagree about what is permitted.

Nothing is copied from any of these sites. Every entry is a link plus a
description written here, exactly as the Commentary tab has always worked.
See add_commentaries.py for the same rule stated there.

Why these four:

  GotQuestions.org   The only source with a stable, derivable per-book URL, so
                     every one of the 1189 chapter pages gets at least one real
                     link without anyone curating it. Also carries two large
                     curated series, Bible-<topic> and Bible-verses-about-<topic>,
                     which land almost exactly on the topical and life pages.
  BibleProject       76 articles, unusually often anchored to a specific chapter
                     or passage rather than a theme. The narrowest but most
                     precise source, and already an allowed video channel here.
  Crossway           Publishes the ESV this site already uses. 93 topic feeds at
                     /articles/tag/<slug>/rss/, each carrying the latest 15, so
                     it is the freshest source week to week.
  GotQuestions Blog  S. Michael Houdmann's personal blog, a first-person
                     pastoral voice rather than reference material. Deliberately
                     used only on life pages, and only for the small subset of
                     posts that are pastoral rather than cultural commentary.
                     The site is also largely dormant, so it contributes little.

Three things this module deliberately does NOT do:

  It does not derive picks by matching book names in article titles. That was
  tried and it is unusable: "John Piper on Gambling", "Podcast: Answering Tough
  Questions About the Holy Spirit (Joel Beeke)", "11 Passages to Read When You
  Lose Your Job", "David Hume" and "Saul of Tarsus" all match a book name while
  having nothing to do with that book. Author names collide with two thirds of
  the New Testament. Anything not derivable from the book table is curated here
  by hand, or it waits in a weekly issue for a person to rule on it.

  It does not carry a per-deployment allow list the way video_sources.py does.
  All four sources are acceptable on both bible-study and New River, so there is
  nothing for the sync to filter and no second list to drift. If that ever stops
  being true, split it the way video_sources.py is split, not by editing the
  mirrored HTML.

  It does not store article text, dates, or authors. Those change upstream and
  would rot. Only the URL, the source, and a description of why a reader might
  want it.
"""
import re

# ---------------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------------

# label -> (link text shown to the reader, home page, why it is allowed)
SOURCES = {
    "GotQuestions.org": (
        "gotquestions.org",
        "https://www.gotquestions.org/",
        "Question-and-answer Bible reference, already an allowed video source here",
    ),
    "BibleProject": (
        "bibleproject.com",
        "https://bibleproject.com/articles/",
        "Literary and thematic articles, already an allowed video source here",
    ),
    "Crossway": (
        "crossway.org",
        "https://www.crossway.org/articles/",
        "Publisher of the ESV, which this site already carries",
    ),
    "GotQuestions Blog": (
        "gotquestions.blog",
        "https://www.gotquestions.blog/",
        "First-person pastoral reflection; life pages only",
    ),
    # Added Dec 2026 at Jeremy's request, on both sites.
    "CCEF": (
        "ccef.org",
        "https://www.ccef.org/",
        "Biblical counseling on anxiety, shame, anger, grief and the like; life pages first",
    ),
    "Ligonier": (
        "ligonier.org",
        "https://learn.ligonier.org/articles",
        "R.C. Sproul's teaching ministry; clear short articles on doctrine and passages",
    ),
    "Desiring God": (
        "desiringgod.org",
        "https://www.desiringgod.org/articles",
        "John Piper's ministry; pastoral articles (articles only, not podcast transcripts)",
    ),
    "The Gospel Coalition": (
        "thegospelcoalition.org",
        "https://www.thegospelcoalition.org/",
        "Broad evangelical article archive; articles only, skip reviews and op-eds",
    ),
    "9Marks": (
        "9marks.org",
        "https://www.9marks.org/",
        "Church life, leadership and membership; for the church page",
    ),
}

# Individual articles kept off the site even though their source is allowed.
# Removing a link from the HTML is not enough on its own: the source stays in the
# allow list, so the next weekly poll would suggest it again. Keyed by URL, with
# the reason, because "why was this left out" is the question anyone will have
# later. Same pattern as DROP_VIDEO_IDS in video_sources.py.
DROP_ARTICLE_URLS = {
    "https://www.gotquestions.org/Acts-29-Network.html":
        "matches the Acts 29 pattern but is about the Acts 29 church-planting "
        "network, not the book of Acts, which has 28 chapters",
    "https://www.gotquestions.org/Psalm-151.html":
        "Psalm 151 is outside the Protestant canon, so there is no psalms151 "
        "page for it to sit on",
    "https://www.gotquestions.org/American-Revolution-Romans-13.html":
        "reads Romans 13 through one nation's political history rather than "
        "explaining the chapter",
    "https://www.crossway.org/articles/crossway-special-40-off-all-books-by-john-piper/":
        "promotional, not teaching -- the article feeds carry sale and giveaway "
        "posts alongside real articles",
    "https://www.crossway.org/articles/introducing-the-sing-hymnal-lyrics-liturgies-and-personal-editions/":
        "product announcement for a hymnal, not teaching",
    "https://www.crossway.org/articles/new-updates-to-singhymnalcom/":
        "a website changelog, not an article",
    "https://www.crossway.org/articles/our-motive-for-obeying-god-shouldnt-be-gratitude/":
        "a real teaching piece on the motive for obedience, but there is no "
        "existing topical page on obedience for it to sit on -- revisit if "
        "one is added",
    "https://www.crossway.org/articles/podcast-how-to-find-joy-even-if-happiness-doesnt-come-naturally-andrew-wilson/":
        "a podcast episode page, not a written article -- same pattern as the "
        "podcast titles article_sources.py's own docstring already warns "
        "about; no existing topical page on joy or happiness for it to sit on "
        "even if it were one",
    "https://bibleproject.com/articles/why-did-jesus-rise-on-the-third-day/":
        "a real teaching piece, but it argues the timing across several "
        "resurrection accounts and Old Testament pattern rather than "
        "expounding one chapter, and there is no existing resurrection "
        "topical page for it to sit on -- revisit if one is added",
    "https://www.crossway.org/articles/7-tips-to-help-you-preach-persuasively/":
        "advice for preachers, not a teaching piece for a reader of the site, "
        "and there is no page on preaching for it to sit on",
    "https://www.crossway.org/articles/crossway-special-all-esv-study-bibles-50-off/":
        "promotional, a sale on ESV Study Bibles",
    "https://www.crossway.org/articles/four-simple-beautiful-words-you-are-with-me/":
        "which passage this anchors to (Psalm 23:4 vs. a broader "
        "God-with-us theme) could not be confirmed -- crossway.org could not "
        "be reached to check, so this waits rather than guessing a chapter",
    "https://www.crossway.org/articles/how-can-i-be-freed-from-the-fear-of-death/":
        "ambiguous fit between the anxiety-and-fear page and the-gospel page, "
        "and crossway.org could not be reached to check which the article "
        "actually centers on -- revisit rather than guessing",
    "https://www.crossway.org/articles/podcast-complex-questions-about-when-and-how-to-forgive-chris-brauns/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/the-delightful-reality-of-gods-happiness/":
        "a real teaching piece on God's own happiness, but there is no "
        "existing topical page for it to sit on -- revisit if one is added",
    "https://www.crossway.org/articles/why-the-christian-view-of-aging-is-countercultural/":
        "a real teaching piece on aging, but there is no existing topical "
        "page for it to sit on -- revisit if one is added",
    "https://www.crossway.org/articles/crossway-special-up-to-50-off-sing-hymnals-including-new-editions/":
        "promotional, a sale on the Sing! Hymnal",
    "https://www.crossway.org/articles/how-critical-theory-has-affected-modern-education/":
        "cultural commentary on education policy, not a teaching piece "
        "anchored to Scripture",
    "https://www.crossway.org/articles/how-do-i-fight-against-my-own-hearts-resistance-to-being-hospitable-to-my-neighbors/":
        "a real teaching piece on hospitality, but there is no existing "
        "topical page for it to sit on -- revisit if one is added",
    "https://www.crossway.org/articles/how-to-use-the-biggest-story-online-curriculum/":
        "instructions for a curriculum product, not teaching",
    "https://www.crossway.org/articles/introducing-the-biggest-story-scripture-journals-for-kids/":
        "product announcement for a journal, not teaching",
    "https://www.crossway.org/articles/is-predestination-fair/":
        "a real teaching piece on predestination, but there is no existing "
        "topical page on election or predestination for it to sit on -- "
        "revisit if one is added",
    "https://www.crossway.org/articles/podcast-how-do-i-get-the-most-from-my-pastors-sermons-gunner-gundersen/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/the-sing-hymnal-31-day-reading-plan/":
        "a reading plan tied to a specific hymnal product, not teaching",
    "https://www.gotquestions.org/Bible-sin.html":
        "sin as a topic is broader than any single existing life page (pride, "
        "lust, greed, anger, addiction, etc. each have their own), so there "
        "is no single page for a general treatment to sit on",
    "https://www.crossway.org/articles/crossway-special-50-off-spiral-bound-journaling-bibles-5-volume-set/":
        "promotional, a sale on ESV journaling Bibles",
    "https://www.crossway.org/articles/introducing-the-william-tyndale-new-testament-500-year-anniversary-edition/":
        "product announcement for a new edition, not teaching",
    "https://www.gotquestions.blog/there-is-no-baby.html":
        "a critique of the modern prophetic movement; prophecy-and-fulfillment "
        "covers fulfilled biblical prophecy, not modern prophets, so there is "
        "no page for it -- revisit if a spiritual-gifts page is added",
    "https://www.crossway.org/articles/the-call-to-good-stewardship-extends-to-your-body/":
        "a real teaching piece on the body and aging, but there is no existing "
        "topical page for it to sit on -- revisit if one is added",
    "https://www.crossway.org/articles/classical-theology-v-modern-evangelical-experientialism/":
        "a book excerpt of cultural and theological commentary, not tied to "
        "a passage or an existing topical page",
    "https://www.crossway.org/articles/3-ways-pastors-can-develop-genuineness-and-integrity/":
        "advice for pastors, and there is no page on ministry for it to sit on",
    "https://www.crossway.org/articles/christians-going-to-college-have-to-be-intellectually-prepared/":
        "a real piece, but there is no existing page on education or "
        "apologetics for it to sit on -- revisit if one is added",
    "https://www.crossway.org/articles/introducing-new-morning-mercies-for-kids/":
        "product announcement for a children's devotional, not teaching",
    "https://www.crossway.org/articles/podcast-what-the-modern-church-can-relearn-from-classical-theology-carl-trueman/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/september-2026-new-releases/":
        "promotional, a monthly list of new books",
    "https://www.crossway.org/articles/the-enduring-word-from-william-tyndale-to-the-english-standard-version/":
        "Bible-translation history, and there is no page on translation for "
        "it to sit on",
    "https://www.crossway.org/articles/this-day-in-history-the-death-of-william-tyndale/":
        "church history, and there is no page for it to sit on",
    "https://www.crossway.org/articles/coming-soon-the-enduring-word-documentary/":
        "promotional, an announcement for a documentary",
    "https://www.crossway.org/articles/crossway-special-50-off-large-print-compact-bibles/":
        "promotional, a sale on large print Bibles",
    "https://www.crossway.org/articles/how-to-arrange-your-sermon-in-the-most-persuasive-way-possible/":
        "advice for preachers, and there is no page on preaching",
    "https://www.crossway.org/articles/note-to-parents-new-morning-mercies-for-kids/":
        "a companion piece for a children's devotional product, not teaching",
    "https://www.crossway.org/articles/podcast-how-and-how-not-to-think-about-heaven-dane-ortlund/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/reveling-in-the-joy-that-awaits-you/":
        "a book excerpt on heaven with no single passage at its center; "
        "Revelation 21 already carries a heaven article",
    "https://www.crossway.org/articles/if-everything-in-life-keeps-getting-better-why-are-happiness-levels-plummeting/":
        "promotes a booklet, and there is no page on happiness for it to sit on",
    "https://www.crossway.org/articles/reflections-on-the-esv-after-25-years/":
        "Bible-translation history, and there is no page on translation",
    "https://www.crossway.org/articles/introducing-beholding-christ-and-the-esv-beholding-christ-bible/":
        "product announcement for a book and Bible, not teaching",
    "https://www.crossway.org/articles/introducing-the-biggest-story-curriculum-christmas-lessons/":
        "product announcement for a curriculum, not teaching",
    "https://www.crossway.org/articles/crossway-special-celebrating-25-years-of-the-esv-with-55-off-preaching-bibles/":
        "promotional, a sale on preaching Bibles",
    "https://www.crossway.org/articles/podcast-how-to-see-jesus-in-all-of-scripture-nancy-guthrie/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/the-incredible-story-of-two-women-martyred-in-the-amphitheater/":
        "church history, and there is no page for it to sit on",
    "https://www.crossway.org/articles/2026-christmas-gift-guide/":
        "promotional, a holiday gift guide",
    "https://www.crossway.org/articles/celebrating-25-years-of-the-english-standard-version/":
        "translation history and promotional",
    "https://www.crossway.org/articles/october-2026-new-releases/":
        "promotional, a monthly list of new books",
    "https://www.crossway.org/articles/podcast-church-history-is-for-everyone-kevin-deyoung/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/tyndale-500-year-anniversary-doc/":
        "promotional, a documentary announcement",
    "https://www.crossway.org/articles/for-you-this-life-is-either-the-best-it-will-ever-get-or-the-worst-it-will-ever-get/":
        "a heaven excerpt with no single passage at its center; Revelation 21 "
        "already carries a heaven article from the same book",
    "https://www.crossway.org/articles/how-nancy-guthrie-began-to-see-jesus-in-more-than-just-prophecies/":
        "an author interview promoting a book, not a teaching article",
    "https://www.crossway.org/articles/a-devotional-for-tired-ministers/":
        "written for pastors, and there is no page on ministry",
    "https://www.crossway.org/articles/church-history-for-everyone-from-the-early-church-to-the-middle-ages/":
        "church history, and there is no page for it to sit on",
    "https://www.crossway.org/articles/podcast-the-secret-to-happiness-and-why-we-keep-missing-it-jen-oshman/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/sneak-peek-the-esv-symphony-of-scripture/":
        "product announcement, not teaching",
    "https://www.crossway.org/articles/the-life-work-and-legacy-of-william-tyndale/":
        "church history, and there is no page for it to sit on",
    "https://www.crossway.org/articles/what-can-we-do-to-care-for-and-honor-the-elderly-in-our-churches/":
        "a real piece on caring for the elderly, but there is no page on aging "
        "for it to sit on -- revisit if one is added",
    "https://www.crossway.org/articles/10-things-you-should-know-about-the-westminster-confession-of-faith/":
        "church history, and there is no page for it to sit on",
    "https://www.crossway.org/articles/how-christians-can-overcome-polarization-and-engage-in-culture-with-civility/":
        "cultural commentary, and there is no page for it to sit on",
    "https://www.crossway.org/articles/honoring-god-and-his-word-on-the-occasion-of-the-25th-anniversary-of-the-esv/":
        "promotional, the ESV anniversary",
    "https://www.crossway.org/articles/introducing-a-coffee-table-book-that-should-be-in-every-christian-home/":
        "product announcement, not teaching",
    "https://www.crossway.org/articles/introducing-pilgrims-progress-the-graphic-novel/":
        "product announcement, not teaching",
    "https://www.crossway.org/articles/podcast-can-our-prodigal-culture-find-its-way-back-home-andrew-walker/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/two-misconceptions-that-lead-some-to-reject-the-idea-of-hell/":
        "a real teaching piece, but there is no page on hell or judgment for it "
        "to sit on -- revisit if one is added",
    "https://www.crossway.org/articles/how-should-christians-think-about-ai/":
        "cultural commentary, and there is no page for it to sit on",
    "https://www.crossway.org/articles/the-westminster-confessions-shortest-chapter-reveals-the-warmth-of-its-theology/":
        "confession and church history, and there is no page for it",
    "https://www.crossway.org/articles/the-story-of-one-of-historys-most-important-theologians/":
        "church history, and there is no page for it to sit on",
    "https://www.crossway.org/articles/an-inside-look-at-pilgrims-progress-the-graphic-novel/":
        "promotional, a product feature",
    "https://www.crossway.org/articles/the-challenges-and-benefits-of-adapting-the-pilgrims-progress-into-a-graphic-novel/":
        "promotional, a product feature",
    "https://www.crossway.org/articles/introducing-the-biggest-story-bible-storybook-spanish-edition/":
        "product announcement, not teaching",
    "https://www.crossway.org/articles/podcast-how-to-help-your-teens-scroll-less-and-live-more-samuel-james/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/how-is-believing-in-miracles-different-than-believing-in-a-flat-earth/":
        "an apologetics interview with no passage; miracles-of-jesus covers his "
        "specific miracles, not this question",
    "https://www.crossway.org/articles/biblical-truth-about-heaven-is-so-much-better-than-our-idle-speculation/":
        "a heaven excerpt with no single passage at its center; the same book "
        "already has two articles on the site",
    "https://www.crossway.org/articles/4-strategies-to-help-your-teens-scroll-less-and-live-more/":
        "no page for it to sit on",
    "https://www.crossway.org/articles/were-facing-a-crisis-of-meaning/":
        "cultural commentary, and there is no page for it to sit on",
    "https://www.crossway.org/articles/podcast-the-story-behind-adapting-pilgrims-progress-into-a-graphic-novel-jeremy-patenaude-and-erik-peterson/":
        "a podcast episode page about a product",
    "https://www.crossway.org/articles/5-days-of-thankfulness-in-the-psalms/":
        "a liturgy excerpt promoting a book rather than a teaching article",
    "https://www.crossway.org/articles/a-devotional-for-talking-with-your-kids-about-what-it-means-to-grow-in-christ/":
        "a companion piece for a product, not teaching",
    "https://www.crossway.org/articles/how-the-right-stories-point-our-kids-to-the-true-story/":
        "no page for it to sit on",
    "https://www.crossway.org/articles/gods-eternal-decree-divine-sovereignty-and-human-responsibility/":
        "a real teaching piece, but there is no page on election or "
        "predestination for it to sit on -- revisit if one is added",
    "https://www.crossway.org/articles/missionary-do-you-take-your-sin-as-seriously-as-your-calling/":
        "written for missionaries, and there is no page for it",
    "https://www.crossway.org/articles/our-faith-as-christians-cannot-be-separated-from-history/":
        "no page for it to sit on",
    "https://www.crossway.org/articles/allen-levis-introduction-to-pilgrims-progress-the-graphic-novel/":
        "promotional, a product feature",
    "https://www.crossway.org/articles/introducing-an-exciting-new-cross-reference-system-for-the-esv/":
        "product announcement, not teaching",
    "https://www.crossway.org/articles/podcast-a-closer-look-at-the-new-cross-reference-system-for-the-esv-drayton-benner/":
        "a podcast episode page about a product",
    "https://www.crossway.org/articles/how-the-fall-of-jerusalem-fueled-the-spread-of-christianity/":
        "church history, and there is no page for it to sit on",
    "https://www.crossway.org/articles/a-devotion-for-talking-about-christs-righteousness-with-your-kids/":
        "a companion piece for a product, not teaching",
    "https://www.crossway.org/articles/crossway-black-friday-weekend-special-50-off-all-heirloom-bibles/":
        "promotional, a Black Friday sale",
    "https://www.crossway.org/articles/november-and-december-2026-new-releases/":
        "promotional, a list of new books",
    "https://www.crossway.org/articles/podcast-the-life-and-legacy-of-eric-liddell-champ-thornton/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/what-do-evangelicals-find-appealing-about-roman-catholicism-and-eastern-orthodoxy/":
        "no page for it to sit on",
    "https://www.crossway.org/articles/why-secular-ideologies-can-never-measure-up-to-the-christian-worldview/":
        "cultural commentary, and there is no page for it to sit on",
    "https://www.gotquestions.org/Bible-vs-Torah.html":
        "no clear page for a comparison of the Bible and the Torah to sit on",
    "https://www.crossway.org/articles/offer-the-good-news-of-the-gospel-without-promising-solutions-to-all-of-lifes-problems/":
        "evangelism advice with no passage at its centre",
    "https://www.crossway.org/articles/what-is-the-purpose-of-heaven/":
        "another excerpt promoting the same heaven book",
    "https://www.crossway.org/articles/three-pivotal-moments-on-the-way-to-zion-for-christian-and-myself/":
        "Pilgrim's Progress promotion",
    "https://www.crossway.org/articles/how-christians-can-navigate-an-increasingly-polarized-culture/":
        "cultural commentary, and there is no page for it to sit on",
    "https://www.crossway.org/articles/a-parents-guide-to-christmas-books/":
        "book promotion",
    "https://www.crossway.org/articles/coming-soon-the-beholding-christ-podcast-with-nancy-guthrie/":
        "podcast announcement",
    "https://www.crossway.org/articles/introducing-the-concise-bible-commentary-from-the-gospel-coalition/":
        "product announcement",
    "https://www.crossway.org/articles/introducing-thomas-terry-as-a-new-esv-audio-bible-voice/":
        "product announcement",
    "https://www.crossway.org/articles/worshipping-in-the-already-and-not-yet/":
        "worship-book excerpt; Romans 8 is quoted but is not its subject",
    "https://www.crossway.org/articles/the-march-of-redemptive-history-to-christmas/":
        "Advent devotional excerpt with no passage",
    "https://www.crossway.org/articles/the-importance-of-history-for-the-christian-doesnt-end-at-the-resurrection/":
        "church history, no passage",
    "https://www.crossway.org/articles/how-to-truly-eat-drink-and-be-merry-this-christmas-season/":
        "seasonal piece; Ecclesiastes is only touched in passing",
    "https://www.crossway.org/articles/3-reasons-why-you-and-your-kids-should-know-john-bunyan/":
        "Bunyan promotion",
    "https://www.crossway.org/articles/podcast-apologetics-at-the-christmas-table-michael-kruger/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/the-uniqueness-of-the-concise-bible-commentary/":
        "product promotion",
    "https://www.crossway.org/articles/making-an-esv-bible-a-behind-the-scenes-interview-about-bible-design-and-production/":
        "Bible production interview, not teaching",
    "https://www.crossway.org/articles/a-poem-for-those-in-need-of-forgiveness/":
        "excerpt from a poetry devotional, no passage",
    "https://www.crossway.org/articles/its-easier-than-you-think-to-read-the-new-testament-and-fail-to-see-jesus/":
        "general reading advice, no passage",
    "https://www.crossway.org/articles/the-pursuit-of-happiness-that-will-last/":
        "no passage, and no page for it to sit on",
    "https://www.crossway.org/articles/read-the-christmas-story-from-the-concise-bible-commentary/":
        "excerpt promoting the commentary",
    "https://www.crossway.org/articles/listen-to-christ-the-king-an-album-from-the-symphony-of-scripture/":
        "product promotion",
    "https://www.crossway.org/articles/watch-four-new-christmas-videos-from-the-biggest-story/":
        "product promotion",
    "https://www.crossway.org/articles/if-you-want-better-bible-study-habits-start-small/":
        "overlaps the Dec 2026 quiet-time article; Spiritual Disciplines is already full",
    "https://www.crossway.org/articles/what-christians-can-do-to-resist-despair-in-a-secular-culture/":
        "cultural commentary, no passage",
    "https://www.crossway.org/articles/consider-these-two-new-bible-reading-plans-for-2027/":
        "product promotion",
    "https://www.crossway.org/articles/50-off-esv-annual-subscriptions-for-new-subscribers/":
        "promotion",
    "https://www.crossway.org/articles/podcast-on-habits-the-best-of-the-crossway-podcast/":
        "a podcast episode page, not a written article",
    "https://www.crossway.org/articles/the-most-read-crossway-articles-from-2026/":
        "year-end roundup",
}

LINK = ('<a href="{url}" target="_blank" rel="noopener" '
        'style="color:var(--accent-link);text-decoration:none;'
        'border-bottom:1px dotted var(--accent-link);">{label}</a>')

GQ = "https://www.gotquestions.org/"
BP = "https://bibleproject.com/articles/"
CW = "https://www.crossway.org/articles/"
GQB = "https://www.gotquestions.blog/"


# ---------------------------------------------------------------------------
# Derived: one GotQuestions.org overview page per book, all 66
# ---------------------------------------------------------------------------

# Most books are Book-of-<Name>. The four Gospels are Gospel-of-<Name> and Song
# of Solomon has no prefix at all. Every one of these 66 was confirmed to return
# 200 before being written here.
GQ_BOOK_PAGE = {
    "genesis": "Book-of-Genesis",
    "exodus": "Book-of-Exodus",
    "leviticus": "Book-of-Leviticus",
    "numbers": "Book-of-Numbers",
    "deuteronomy": "Book-of-Deuteronomy",
    "joshua": "Book-of-Joshua",
    "judges": "Book-of-Judges",
    "ruth": "Book-of-Ruth",
    "1samuel": "Book-of-1-Samuel",
    "2samuel": "Book-of-2-Samuel",
    "1kings": "Book-of-1-Kings",
    "2kings": "Book-of-2-Kings",
    "1chronicles": "Book-of-1-Chronicles",
    "2chronicles": "Book-of-2-Chronicles",
    "ezra": "Book-of-Ezra",
    "nehemiah": "Book-of-Nehemiah",
    "esther": "Book-of-Esther",
    "job": "Book-of-Job",
    "psalms": "Book-of-Psalms",
    "proverbs": "Book-of-Proverbs",
    "ecclesiastes": "Book-of-Ecclesiastes",
    "songofsolomon": "Song-of-Solomon",
    "isaiah": "Book-of-Isaiah",
    "jeremiah": "Book-of-Jeremiah",
    "lamentations": "Book-of-Lamentations",
    "ezekiel": "Book-of-Ezekiel",
    "daniel": "Book-of-Daniel",
    "hosea": "Book-of-Hosea",
    "joel": "Book-of-Joel",
    "amos": "Book-of-Amos",
    "obadiah": "Book-of-Obadiah",
    "jonah": "Book-of-Jonah",
    "micah": "Book-of-Micah",
    "nahum": "Book-of-Nahum",
    "habakkuk": "Book-of-Habakkuk",
    "zephaniah": "Book-of-Zephaniah",
    "haggai": "Book-of-Haggai",
    "zechariah": "Book-of-Zechariah",
    "malachi": "Book-of-Malachi",
    "matthew": "Gospel-of-Matthew",
    "mark": "Gospel-of-Mark",
    "luke": "Gospel-of-Luke",
    "john": "Gospel-of-John",
    "acts": "Book-of-Acts",
    "romans": "Book-of-Romans",
    "1corinthians": "Book-of-1-Corinthians",
    "2corinthians": "Book-of-2-Corinthians",
    "galatians": "Book-of-Galatians",
    "ephesians": "Book-of-Ephesians",
    "philippians": "Book-of-Philippians",
    "colossians": "Book-of-Colossians",
    "1thessalonians": "Book-of-1-Thessalonians",
    "2thessalonians": "Book-of-2-Thessalonians",
    "1timothy": "Book-of-1-Timothy",
    "2timothy": "Book-of-2-Timothy",
    "titus": "Book-of-Titus",
    "philemon": "Book-of-Philemon",
    "hebrews": "Book-of-Hebrews",
    "james": "Book-of-James",
    "1peter": "Book-of-1-Peter",
    "2peter": "Book-of-2-Peter",
    "1john": "Book-of-1-John",
    "2john": "Book-of-2-John",
    "3john": "Book-of-3-John",
    "jude": "Book-of-Jude",
    "revelation": "Book-of-Revelation",
}

# Display name per book slug, for the generated overview description.
BOOK_TITLE = {
    "genesis": "Genesis", "exodus": "Exodus", "leviticus": "Leviticus",
    "numbers": "Numbers", "deuteronomy": "Deuteronomy", "joshua": "Joshua",
    "judges": "Judges", "ruth": "Ruth", "1samuel": "1 Samuel",
    "2samuel": "2 Samuel", "1kings": "1 Kings", "2kings": "2 Kings",
    "1chronicles": "1 Chronicles", "2chronicles": "2 Chronicles", "ezra": "Ezra",
    "nehemiah": "Nehemiah", "esther": "Esther", "job": "Job",
    "psalms": "Psalms", "proverbs": "Proverbs", "ecclesiastes": "Ecclesiastes",
    "songofsolomon": "Song of Solomon", "isaiah": "Isaiah",
    "jeremiah": "Jeremiah", "lamentations": "Lamentations",
    "ezekiel": "Ezekiel", "daniel": "Daniel", "hosea": "Hosea", "joel": "Joel",
    "amos": "Amos", "obadiah": "Obadiah", "jonah": "Jonah", "micah": "Micah",
    "nahum": "Nahum", "habakkuk": "Habakkuk", "zephaniah": "Zephaniah",
    "haggai": "Haggai", "zechariah": "Zechariah", "malachi": "Malachi",
    "matthew": "Matthew", "mark": "Mark", "luke": "Luke", "john": "John",
    "acts": "Acts", "romans": "Romans", "1corinthians": "1 Corinthians",
    "2corinthians": "2 Corinthians", "galatians": "Galatians",
    "ephesians": "Ephesians", "philippians": "Philippians",
    "colossians": "Colossians", "1thessalonians": "1 Thessalonians",
    "2thessalonians": "2 Thessalonians", "1timothy": "1 Timothy",
    "2timothy": "2 Timothy", "titus": "Titus", "philemon": "Philemon",
    "hebrews": "Hebrews", "james": "James", "1peter": "1 Peter",
    "2peter": "2 Peter", "1john": "1 John", "2john": "2 John",
    "3john": "3 John", "jude": "Jude", "revelation": "Revelation",
}

# Books the site treats as a single unit in prose, so the description reads
# "the book of Genesis" but "the Psalms" and "Song of Solomon".
NO_BOOK_OF = {"psalms", "songofsolomon", "lamentations"}


# ---------------------------------------------------------------------------
# Curated: chapter-specific picks
# ---------------------------------------------------------------------------

# (book slug, chapter) -> [(source label, url, description)]
#
# These are hand-checked. Every URL here returned 200 when it was added. An
# article that treats a passage spanning two chapters is listed under both.
CHAPTER_ARTICLES = {
    ("genesis", 1): [
        ("Crossway", CW + "where-the-story-of-jesus-begins/",
         "How the creation account sets up the whole story of Jesus, read "
         "alongside John 1."),
    ],
    ("genesis", 2): [
        ("Crossway", CW + "how-creations-design-invites-us-to-worship/",
         "How the rhythm of the creation week and the shape of the garden "
         "were meant to lead to worship."),
    ],
    ("genesis", 3): [
        ("Crossway", CW + "how-jesus-fulfilled-a-prophecy-from-genesis-3/",
         "How the promise made to the serpent in this chapter is read as the "
         "first announcement of the gospel."),
        ("Crossway", CW + "genesis-315-helps-you-see-jesus-throughout-all-of-the-bible/",
         "How the promise of a serpent-crushing offspring runs as a thread "
         "from Genesis to Revelation."),
    ],
    ("genesis", 18): [
        ("GotQuestions.org", GQ + "three-men-Genesis-18.html",
         "Who the three visitors to Abraham were, and why one of them speaks "
         "as the LORD."),
    ],
    ("exodus", 3): [
        ("GotQuestions.org", GQ + "I-AM-WHO-I-AM-Exodus-3-14.html",
         "What God's answer at the burning bush means, and why the name given "
         "here shapes the rest of Scripture."),
    ],
    ("exodus", 21): [
        ("GotQuestions.org", GQ + "Exodus-21-22-23-abortion.html",
         "A close reading of the disputed case law in verses 22-23 and what the "
         "Hebrew actually describes."),
    ],
    ("exodus", 25): [
        ("Crossway", CW + "why-was-the-tabernacle-so-intricate-exodus-2531/",
         "Why the instructions for the tabernacle run to seven chapters of "
         "detail rather than a summary."),
    ],
    ("exodus", 34): [
        ("Crossway", CW + "run-to-the-god-of-abundant-mercy/",
         "God's own description of his name in verses 6 and 7, and what it "
         "means to run to that mercy."),
    ],
    ("leviticus", 11): [
        ("Crossway", CW + "why-were-there-such-strict-dietary-laws-in-the-old-testament-leviticus-11/",
         "What the clean and unclean food laws were for, and why they read so "
         "strangely now."),
    ],
    ("leviticus", 23): [
        ("Crossway", CW + "what-were-the-israelite-feasts-and-why-did-they-matter-leviticus-23/",
         "The appointed feasts one by one, and what each pointed toward."),
    ],
    ("numbers", 31): [
        ("GotQuestions.org", GQ + "Numbers-31-17-Midianites.html",
         "One of the hardest commands in the Old Testament, taken seriously "
         "rather than explained away."),
    ],
    ("deuteronomy", 6): [
        ("GotQuestions.org", GQ + "Jesus-God-one-Deuteronomy-6-4.html",
         "The Shema in verse 4, and how the New Testament reads it alongside "
         "the deity of Christ."),
        ("BibleProject", BP + "what-is-the-shema/",
         "The prayer at the center of this chapter, and what it asks of the "
         "whole person."),
    ],
    ("deuteronomy", 22): [
        ("GotQuestions.org", GQ + "Deuteronomy-22-28-29-marry-rapist.html",
         "What verses 28-29 actually legislate, and why the common reading of "
         "them misses the Hebrew."),
    ],
    ("deuteronomy", 24): [
        ("GotQuestions.org", GQ + "Deuteronomy-24-divorce.html",
         "The divorce provision Jesus is asked about in the Gospels, read in "
         "its own setting first."),
    ],
    ("judges", 1): [
        ("Crossway", CW + "how-judges-prophesied-a-true-and-better-deliverer/",
         "How the cycle of judges and deliverers across this book points past "
         "itself."),
    ],
    ("2samuel", 12): [
        ("Crossway", CW + "the-story-behind-psalm-51/",
         "How Nathan's parable of the stolen lamb exposed David's sin and led "
         "to Psalm 51."),
    ],
    ("psalms", 8): [
        ("BibleProject", BP + "ruling-the-world-through-weakness-in-psalm-8/",
         "Why this psalm sets human smallness and human authority side by "
         "side, and what the New Testament does with it."),
    ],
    ("psalms", 14): [
        ("GotQuestions.org", GQ + "Psalms-14-53.html",
         "Why Psalm 14 and Psalm 53 are nearly the same psalm, and what the "
         "differences between them suggest."),
    ],
    ("psalms", 22): [
        ("GotQuestions.org", GQ + "Psalm-22-16-lion-pierced.html",
         "The textual question behind verse 16, and why translations differ "
         "between 'pierced' and 'like a lion'."),
    ],
    ("psalms", 23): [
        ("BibleProject", BP + "what-does-psalm-23-lord-my-shepherd-mean/",
         "The best known psalm read as a whole rather than a line at a time, "
         "including the valley and the table."),
        ("GotQuestions.org", GQ + "rod-staff-Psalm-23.html",
         "What a shepherd's rod and staff were actually for, and why they are "
         "described as a comfort."),
    ],
    ("psalms", 45): [
        ("Crossway", CW + "taking-a-closer-look-at-psalm-45/",
         "A royal wedding psalm, and how Hebrews reads it as addressed to the "
         "Son."),
    ],
    ("psalms", 49): [
        ("GotQuestions.org", GQ + "Psalm-49-7-Jesus.html",
         "Verse 7 says no one can redeem another, which raises the question "
         "the New Testament answers."),
    ],
    ("psalms", 51): [
        ("Crossway", CW + "the-worship-that-god-will-not-accept/",
         "Why David says God takes no delight in sacrifice in verses 16-17, "
         "and what kind of worship he does accept."),
        ("Crossway", CW + "how-to-sing-psalm-51/",
         "What it takes to set David's prayer of repentance to English meter "
         "so a congregation can sing it."),
        ("Crossway", CW + "the-glaring-difference-between-being-truly-repentant-and-being-merely-remorseful/",
         "How true repentance differs from regret over consequences, drawn "
         "from David's prayer."),
    ],
    ("psalms", 53): [
        ("GotQuestions.org", GQ + "Psalms-14-53.html",
         "Why Psalm 53 and Psalm 14 are nearly the same psalm, and what the "
         "differences between them suggest."),
    ],
    ("psalms", 90): [
        ("Crossway", CW + "psalm-90-reminds-us-that-our-suffering-is-temporary/",
         "The one psalm attributed to Moses, on the shortness of life and the "
         "permanence of God."),
    ],
    ("psalms", 119): [
        ("GotQuestions.org", GQ + "Psalm-119.html",
         "How the longest chapter in the Bible is built, and why its structure "
         "is part of its argument."),
    ],
    ("psalms", 148): [
        ("BibleProject", BP + "exalted-horn-of-psalm-148/",
         "What the closing image of a raised horn means, and how it ties this "
         "psalm to the rest of the Psalter."),
    ],
    ("proverbs", 6): [
        ("Crossway", CW + "what-the-sluggard-has-to-teach-us-about-living-wisely-in-a-tech-world/",
         "What the ant and the sluggard in verses 6-8 teach about where our "
         "attention goes."),
    ],
    ("proverbs", 8): [
        ("BibleProject", BP + "proverbs-8-how-gods-wisdom-leads-to-joy/",
         "Wisdom speaking in the first person, and why this chapter is quoted "
         "so often in discussions of Christ."),
    ],
    ("proverbs", 26): [
        ("GotQuestions.org", GQ + "Proverbs-26-4-5.html",
         "Two verses that appear to contradict each other in consecutive "
         "lines, and why they do not."),
    ],
    ("proverbs", 31): [
        ("GotQuestions.org", GQ + "Proverbs-31-virtuous-woman.html",
         "What the closing poem is and is not asking of a reader."),
    ],
    ("isaiah", 7): [
        ("Crossway", CW + "is-the-virgin-birth-actually-fulfilling-scripture/",
         "Whether the sign of Isaiah 7:14 really points to Mary, read "
         "alongside chapters 8 and 9."),
    ],
    ("isaiah", 40): [
        ("BibleProject", BP + "what-does-isaiah-4031-wings-eagles-verse-mean/",
         "The promise about waiting and renewed strength, read in the context "
         "of exile rather than as a slogan."),
    ],
    ("isaiah", 41): [
        ("BibleProject", BP + "what-does-isaiah-4110-do-not-fear-i-am-you-mean/",
         "Who 'do not fear' was first spoken to, and what that does to how it "
         "is heard now."),
    ],
    ("isaiah", 45): [
        ("GotQuestions.org", GQ + "Isaiah-45-7.html",
         "Verse 7 says God creates calamity, which is one of the hardest "
         "statements about God in the book."),
    ],
    ("isaiah", 46): [
        ("Crossway", CW + "remembering-past-grace-for-the-sake-of-future-grace/",
         "Why the chapter's call to 'remember the former things' is aimed at "
         "building confidence in what God will still do."),
    ],
    ("isaiah", 52): [
        ("BibleProject", BP + "isaiah-and-the-suffering-servant-king/",
         "The servant songs that begin here and run into chapter 53, and how "
         "they fit the shape of the whole book."),
    ],
    ("isaiah", 53): [
        ("GotQuestions.org", GQ + "suffering-servant-Isaiah-53.html",
         "Who the suffering servant is, and how Jewish and Christian readings "
         "of this chapter differ."),
        ("Crossway", CW + "how-isaiah-prophesied-that-jesus-would-submit-and-suffer/",
         "How the New Testament writers use this chapter when they describe "
         "the cross."),
    ],
    ("jeremiah", 29): [
        ("BibleProject", BP + "what-does-jeremiah-2911-mean-i-know-plans-i-have-you/",
         "Verse 11 is one of the most quoted and most misapplied in the Bible. "
         "What it promised, and to whom."),
        ("GotQuestions.org", GQ + "Jeremiah-29-11.html",
         "The same verse read against the seventy years of exile it was "
         "written into."),
    ],
    ("hosea", 11): [
        ("GotQuestions.org", GQ + "Hosea-11-1-Messianic.html",
         "Why Matthew applies a verse about Israel leaving Egypt to Jesus."),
    ],
    ("hosea", 13): [
        ("GotQuestions.org", GQ + "Hosea-13-14-God-will-deliver.html",
         "A verse of rescue set in the middle of judgment, and how Paul picks "
         "it up in 1 Corinthians 15."),
    ],
    ("joel", 1): [
        ("Crossway", CW + "joel-1-shows-us-that-it-is-not-too-late-to-seek-the-lord/",
         "What the locust plague opening this book is doing, and the call it "
         "leads to."),
    ],
    ("amos", 9): [
        ("Crossway", CW + "how-amos-prophesied-the-coming-of-jesus-and-salvation-for-the-world/",
         "How the promise closing this book is used at the Jerusalem council "
         "in Acts 15."),
    ],
    ("micah", 5): [
        ("GotQuestions.org", GQ + "Micah-5-2-Messianic.html",
         "The Bethlehem prophecy, and what the rest of the verse claims about "
         "the one who comes from there."),
    ],
    ("habakkuk", 1): [
        ("GotQuestions Blog", GQB + "Habakkuk-syndrome.html",
         "On praying the complaint this book opens with, and what happens when "
         "God answers it."),
    ],
    ("zechariah", 11): [
        ("GotQuestions.org", GQ + "Zechariah-11-12-13-Messianic.html",
         "The thirty pieces of silver, and how Matthew reads this passage."),
    ],
    ("zechariah", 12): [
        ("GotQuestions.org", GQ + "Zechariah-12-10-Messianic.html",
         "'They will look on me, the one they have pierced' -- who is speaking "
         "and who is pierced."),
    ],
    ("zechariah", 14): [
        ("GotQuestions.org", GQ + "Zechariah-14-4-second-coming.html",
         "The Mount of Olives in this chapter, and how it is read alongside "
         "Acts 1."),
    ],
    ("daniel", 9): [
        ("Crossway", CW + "how-to-plead-with-god-when-youve-blown-it-badly/",
         "Daniel's prayer of confession in this chapter as a pattern for "
         "praying after failure."),
    ],
    ("matthew", 2): [
        ("GotQuestions.org", GQ + "Matthew-2-23-Jesus-Nazarene.html",
         "Matthew quotes a prophecy about Nazareth that appears nowhere in the "
         "Old Testament. What he is doing."),
    ],
    ("matthew", 4): [
        ("Crossway", CW + "the-radical-calling-of-jesuss-first-disciples/",
         "What the fishermen gave up when they left their nets, and why "
         "following Jesus is never on our own terms."),
    ],
    ("matthew", 5): [
        ("BibleProject", BP + "what-is-the-sermon-on-the-mount/",
         "An overview of the sermon that begins here and runs through chapter "
         "7, and how its parts hold together."),
        ("BibleProject", BP + "what-jesus-meant-turn-other-cheek-matthew-539/",
         "What turning the other cheek asked of someone under Roman "
         "occupation."),
    ],
    ("matthew", 6): [
        ("BibleProject", BP + "jesus-gods-forgiveness-meaning-matthew-614-15/",
         "The line about forgiveness attached to the Lord's Prayer, and what "
         "it does and does not make conditional."),
        ("BibleProject", BP + "what-matthew-622-23-eye-lamp-body-means/",
         "The saying about the eye as the lamp of the body, and the Hebrew "
         "idiom behind it."),
        ("BibleProject", BP + "what-matthew-6-33-seek-first-the-kingdom-of-god-means/",
         "What seeking the kingdom first meant in a passage about food and "
         "clothing."),
    ],
    ("matthew", 7): [
        ("BibleProject", BP + "what-matthew-71-5-judge-not-lest-ye-be-judged-means/",
         "'Judge not' read with the plank and the speck rather than on its "
         "own."),
        ("BibleProject", BP + "what-narrow-gate-bible-matthew-713-14-meaning/",
         "The narrow gate and the hard road, and what the image assumed about "
         "its first hearers."),
        ("GotQuestions.org", GQ + "Matthew-7-21-23.html",
         "'I never knew you' -- one of the most sobering paragraphs in the "
         "Gospels."),
    ],
    ("matthew", 23): [
        ("GotQuestions.org", GQ + "father-Matthew-23-9.html",
         "Why Jesus says to call no one father, and how that has been read."),
    ],
    ("matthew", 27): [
        ("GotQuestions.org", GQ + "Matthew-27-9-Jeremiah-Zechariah.html",
         "Matthew attributes a quotation to Jeremiah that reads like "
         "Zechariah. The explanations, weighed."),
    ],
    ("mark", 6): [
        ("Crossway", CW + "a-devotional-for-those-in-the-midst-of-trial/",
         "Why Jesus sent his disciples straight into a storm he knew was "
         "coming, and what that says to anyone in a trial."),
    ],
    ("mark", 8): [
        ("Crossway", CW + "what-does-it-mean-to-pick-up-your-cross-and-follow-jesus-mark-8/",
         "What taking up a cross meant before it was a figure of speech."),
    ],
    ("mark", 16): [
        ("GotQuestions.org", GQ + "Mark-16-9-20.html",
         "Why most Bibles mark verses 9-20 as doubtful, and what the "
         "manuscript evidence actually shows."),
    ],
    ("luke", 2): [
        ("Crossway", CW + "the-most-important-announcement-ever/",
         "The angels' news to the shepherds, and why it was the best news "
         "ever told."),
    ],
    ("luke", 16): [
        ("GotQuestions.org", GQ + "Luke-16-19-31-parable.html",
         "Whether the rich man and Lazarus is a parable or an account, and "
         "what turns on the answer."),
        ("GotQuestions.org", GQ + "worldly-wealth-Luke-16-9.html",
         "The most puzzling commendation in the Gospels, and what the shrewd "
         "manager is being praised for."),
    ],
    ("john", 1): [
        ("BibleProject", BP + "john-1/",
         "How this prologue reaches back past Genesis 1, and why the Word is "
         "the term John chooses."),
        ("Crossway", CW + "when-god-became-seeable-knowable-touchable/",
         "What it means that the Word became flesh and was seen."),
    ],
    ("john", 2): [
        ("Crossway", CW + "only-servants-see-the-miracle/",
         "Why the servants who filled the jars were the ones who knew where "
         "the wine came from."),
    ],
    ("john", 3): [
        ("GotQuestions.org", GQ + "John-3-16.html",
         "The most quoted verse in the Bible, read in the conversation with "
         "Nicodemus that surrounds it."),
        ("GotQuestions.org", GQ + "John-3-13.html",
         "What Jesus claims about himself in verse 13, and why it is easy to "
         "read past."),
        ("GotQuestions.org", GQ + "baptism-John-3-5.html",
         "Whether being born of water in verse 5 refers to baptism."),
    ],
    ("john", 7): [
        ("GotQuestions.org", GQ + "John-7-53-8-11.html",
         "The account of the woman caught in adultery spans 7:53-8:11 and is "
         "absent from the earliest manuscripts. What that means for reading "
         "it."),
    ],
    ("john", 8): [
        ("GotQuestions.org", GQ + "John-7-53-8-11.html",
         "The account of the woman caught in adultery is absent from the "
         "earliest manuscripts. What that means for reading it."),
    ],
    ("john", 11): [
        ("Crossway", CW + "why-would-jesus-weep-right-before-raising-lazarus-john-11/",
         "Why Jesus wept at a tomb he was about to open."),
    ],
    ("john", 20): [
        ("GotQuestions.org", GQ + "John-20-23.html",
         "'If you forgive anyone's sins' -- what authority is being given and "
         "to whom."),
    ],
    ("acts", 2): [
        ("GotQuestions.org", GQ + "baptism-Acts-2-38.html",
         "Whether Peter's call to be baptized for the forgiveness of sins "
         "makes baptism a condition of salvation."),
    ],
    ("acts", 8): [
        ("GotQuestions.org", GQ + "Acts-8-receive-Holy-Spirit.html",
         "Why the Samaritan believers here receive the Spirit separately from "
         "their believing."),
    ],
    ("acts", 9): [
        ("GotQuestions.org", GQ + "Acts-9-7-22-9.html",
         "The three accounts of Paul's conversion differ in detail. The "
         "differences, set out plainly."),
    ],
    ("acts", 15): [
        ("Crossway", CW + "how-amos-prophesied-the-coming-of-jesus-and-salvation-for-the-world/",
         "How James uses Amos 9 at the council in this chapter to settle the "
         "Gentile question."),
    ],
    ("acts", 19): [
        ("GotQuestions.org", GQ + "receive-Spirit-Acts-19.html",
         "The disciples at Ephesus who had not heard of the Holy Spirit, and "
         "what their case does and does not establish."),
    ],
    ("acts", 22): [
        ("GotQuestions.org", GQ + "baptism-Acts-22-16.html",
         "'Be baptized and wash your sins away' -- what Paul is recounting "
         "here."),
    ],
    ("romans", 1): [
        ("Crossway", CW + "setting-the-stage-for-the-book-of-romans/",
         "Who Paul was writing to and why, before the argument begins."),
    ],
    ("romans", 2): [
        ("GotQuestions.org", GQ + "Romans-2-7-works-salvation.html",
         "A verse that appears to promise eternal life for doing good, read "
         "alongside the rest of the letter."),
    ],
    ("romans", 7): [
        ("GotQuestions.org", GQ + "Romans-7-14-25.html",
         "Whether Paul is describing his life before Christ or after it, and "
         "why the answer matters pastorally."),
    ],
    ("romans", 14): [
        ("Crossway", CW + "taking-a-closer-look-at-romans-14-1-4/",
         "How Paul handles disagreement between Christians over things "
         "Scripture does not settle."),
    ],
    ("1corinthians", 14): [
        ("GotQuestions.org", GQ + "1-Corinthians-14-34-35.html",
         "The instruction about women keeping silent, and the readings that "
         "have been offered of it."),
    ],
    ("2corinthians", 1): [
        ("Crossway", CW + "taking-a-closer-look-at-2-corinthians-1811/",
         "Why Paul admits he was burdened beyond his strength, and what that "
         "does to the idea that God never gives us more than we can handle."),
    ],
    ("2corinthians", 4): [
        ("Crossway", CW + "taking-a-closer-look-at-2-corinthians-417/",
         "Why Paul could call real suffering a \"light momentary affliction\" "
         "beside the glory it is preparing."),
    ],
    ("galatians", 3): [
        ("GotQuestions.org", GQ + "neither-Jew-nor-Greek-Galatians-3-28.html",
         "What 'neither Jew nor Greek, neither slave nor free' claims, and "
         "what it is often made to claim."),
        ("GotQuestions.org", GQ + "baptism-Galatians-3-27.html",
         "Being baptized into Christ in this chapter, and whether the water is "
         "in view."),
    ],
    ("ephesians", 1): [
        ("Crossway", CW + "what-is-distinct-about-the-theology-of-ephesians/",
         "What this letter is preoccupied with that the others are not."),
    ],
    ("ephesians", 2): [
        ("GotQuestions.org", GQ + "Ephesians-2-8-9.html",
         "Grace, faith and works in two verses, and how they fit together."),
    ],
    ("ephesians", 4): [
        ("GotQuestions.org", GQ + "tenderhearted-Ephesians-4-32.html",
         "What the word behind 'tenderhearted' meant, and what it asks."),
    ],
    ("ephesians", 6): [
        ("GotQuestions.org", GQ + "full-armor-of-God.html",
         "The armour described in this chapter, piece by piece."),
    ],
    ("philippians", 4): [
        ("GotQuestions.org", GQ + "Philippians-4-6.html",
         "'Do not be anxious about anything' as an instruction rather than a "
         "reassurance."),
    ],
    ("colossians", 3): [
        ("Crossway", CW + "taking-a-closer-look-at-colossians-31-4/",
         "What being raised with Christ means for what a reader does on an "
         "ordinary morning."),
    ],
    ("hebrews", 6): [
        ("GotQuestions.org", GQ + "Hebrews-6.html",
         "One of the most argued passages in the New Testament, on whether "
         "someone can fall away."),
    ],
    ("hebrews", 8): [
        ("Crossway", CW + "the-meaning-of-christmas-piper/",
         "Christ as mediator of the new covenant, and what his blood "
         "secured."),
    ],
    ("hebrews", 10): [
        ("GotQuestions.org", GQ + "Hebrews-10-26.html",
         "The warning about deliberate sin after receiving the truth."),
    ],
    ("hebrews", 11): [
        ("Crossway", CW + "the-old-testament-saints-show-us-how-to-have-faith-in-christ/",
         "Why the faithful of this chapter died without receiving what was "
         "promised, and how their faith pointed to Christ."),
    ],
    ("hebrews", 12): [
        ("GotQuestions.org", GQ + "Hebrews-12-2.html",
         "Fixing your eyes on Jesus, and the race image the chapter builds it "
         "on."),
    ],
    ("james", 1): [
        ("Crossway", CW + "10-things-you-should-know-about-the-book-of-james/",
         "Ten short observations that hold this letter together as one "
         "argument rather than a collection of sayings."),
    ],
    ("james", 2): [
        ("BibleProject", BP + "what-does-faith-without-works-dead-mean-james-214-26/",
         "The passage most often set against Paul, read on its own terms "
         "first."),
    ],
    ("james", 3): [
        ("Crossway", CW + "do-you-recognize-how-destructive-your-words-can-be/",
         "On the small size of the tongue against the size of the damage it "
         "can do, from the chapter's own forest-fire image."),
    ],
    ("2peter", 3): [
        ("GotQuestions.org", GQ + "2-Peter-3-8-thousand-years-day.html",
         "'A day is like a thousand years' -- what the comparison is for."),
    ],
    ("2timothy", 3): [
        ("Crossway", CW + "11-things-the-word-of-god-does-in-your-life/",
         "What Scripture actually does in a believer's life, from making wise "
         "to salvation to exposing the heart."),
    ],
    ("2thessalonians", 3): [
        ("GotQuestions.org", GQ + "2-Thessalonians-3-10-no-work-eat.html",
         "'If anyone is not willing to work, let him not eat' in its setting."),
    ],
    ("2chronicles", 7): [
        ("GotQuestions.org", GQ + "2-Chronicles-7-14.html",
         "A verse applied to nations constantly. Who it was spoken to, and "
         "what follows from that."),
    ],
    ("revelation", 21): [
        ("GotQuestions.org", GQ + "God-will-wipe-away-every-tear-Revelation-21-4.html",
         "The promise about tears, death and mourning, and what it says has "
         "passed away."),
        ("Crossway", CW + "10-things-you-should-know-about-heaven/",
         "Why the heaven believers go to at death is temporary, and what the "
         "renewed creation of this chapter adds to it."),
    ],
    ("revelation", 22): [
        ("GotQuestions.org", GQ + "Revelation-22-18-19.html",
         "The warning against adding to or taking from the words of this "
         "book, and its scope."),
        ("Crossway", CW + "from-paradise-lost-to-paradise-restored/",
         "How the Bible's story runs from Eden lost to Eden restored, with the "
         "river and tree of life returning in this chapter."),
    ],
}


# ---------------------------------------------------------------------------
# Curated: whole-book picks, shown on every chapter of that book
# ---------------------------------------------------------------------------

# book slug -> [(source label, url, description)]
#
# These appear on every chapter page of the book, after any chapter-specific
# entry. The description says plainly that it covers the whole book, so a
# reader on Genesis 37 knows why a Genesis-wide article is there.
BOOK_ARTICLES = {
    "genesis": [
        ("BibleProject", BP + "how-do-we-make-sense-of-the-book-of-genesis/",
         "On the whole book: how its opening chapters work as literature and "
         "how they set up everything that follows."),
    ],
    "exodus": [
        ("BibleProject", BP + "the-larger-story-of-exodus/",
         "On the whole book: the shape of the rescue from Egypt and where the "
         "story is going."),
    ],
    "leviticus": [
        ("BibleProject", BP + "why-leviticus-is-worth-your-time/",
         "On the whole book: a case for reading the book most reading plans "
         "stall in."),
    ],
    "numbers": [
        ("BibleProject", BP + "what-does-the-book-numbers-teach-us/",
         "On the whole book: what the census lists and wilderness years are "
         "doing in Scripture."),
    ],
    "job": [
        ("BibleProject", BP + "gods-gives-job-tour-wise-world/",
         "On the whole book: the speech from the whirlwind, and why it answers "
         "Job the way it does."),
    ],
    "isaiah": [
        ("BibleProject", BP + "isaiah-messianic-king/",
         "On the whole book: the promised king who runs through Isaiah from "
         "beginning to end."),
    ],
    "ruth": [
        ("Crossway", CW + "how-the-book-of-ruth-points-us-to-christ/",
         "On the whole book: how Boaz's kindness and his role as "
         "kinsman-redeemer foreshadow Christ."),
    ],
    "ephesians": [
        ("Crossway", CW + "ephesians-shows-us-how-to-walk/",
         "On the whole letter: how it moves from what God has done in Christ "
         "to how believers are called to walk."),
    ],
    "romans": [
        ("Crossway", CW + "why-romans-is-the-greatest-letter-ever-written/",
         "On the whole letter: why Romans has carried the weight it has in "
         "church history."),
        ("Crossway", CW + "preparing-our-minds-and-hearts-to-study-the-book-of-romans/",
         "Why Paul's own story of being overtaken by grace is the right way "
         "into the letter."),
    ],
    "psalms": [
        ("Crossway", CW + "theres-a-reason-we-see-so-much-repetition-in-the-psalms/",
         "On the whole book: why repetition is a deliberate feature of Hebrew "
         "poetry rather than a lack of imagination."),
    ],
}


# ---------------------------------------------------------------------------
# Curated: topical and life pages
# ---------------------------------------------------------------------------

# page filename -> [(source label, url, description)]
#
# These pages have no tabs, so the same entries render as a section block at the
# end of the page instead. See add_articles.py.
TOPIC_ARTICLES = {
    # --- life pages -------------------------------------------------------
    "addiction.html": [
        ("GotQuestions.org", GQ + "Bible-verses-about-addiction.html",
         "What Scripture says about addiction, gathered in one place."),
        ("GotQuestions.org", GQ + "Bible-alcohol.html",
         "A careful walk through what the Bible does and does not say about "
         "drinking."),
        ("GotQuestions Blog", GQB + "sin-alcohol.html",
         "A pastor's own answer to whether drinking is sin, written "
         "conversationally."),
        ("CCEF", "https://www.ccef.org/four-reasons-addictions/",
         "Ed Welch on four kinds of addicts, the hurt, the angry, the bored and the bewildered, and the truth each one most needs."),
    ],
    "anger.html": [
        ("GotQuestions.org", GQ + "Bible-anger.html",
         "The difference Scripture draws between anger and sin, and where the "
         "line falls."),
        ("GotQuestions.org", GQ + "Bible-verses-about-anger.html",
         "Passages on anger, patience and self-control, collected."),
    ],
    "anxiety-and-fear.html": [
        ("GotQuestions.org", GQ + "Bible-anxiety.html",
         "What the Bible says to someone who is anxious, without minimizing "
         "it."),
        ("GotQuestions.org", GQ + "Bible-verses-about-fear.html",
         "Passages on fear and courage, collected."),
        ("GotQuestions.org", GQ + "Bible-panic-attacks.html",
         "On panic attacks specifically, including when to seek medical help."),
        ("CCEF", "https://www.ccef.org/secret-dealing-fear-and-anxiety/",
         "Ed Welch on 1 Peter 5:6-7: humbling ourselves under God's hand is the way through fear and anxiety."),
    ],
    "depression-and-hopelessness.html": [
        ("GotQuestions.org", GQ + "Bible-despair.html",
         "On despair, and the biblical writers who wrote from inside it."),
        ("GotQuestions.org", GQ + "Bible-verses-about-suicide.html",
         "What Scripture says where suicide is concerned, handled carefully."),
        ("GotQuestions Blog", GQB + "Christian-depression.html",
         "Whether a Christian should be able to overcome depression by faith "
         "alone, answered honestly."),
        ("Desiring God", "https://www.desiringgod.org/articles/hope-for-the-despairing-heart",
         "A personal account of depression and how the finished work of Christ restored lasting hope."),
    ],
    "doubt-and-unbelief.html": [
        ("GotQuestions.org", GQ + "Bible-doubt.html",
         "Whether doubt is sin, and what the Bible does with the people in it "
         "who doubted."),
        ("GotQuestions.org", GQ + "Bible-verses-about-unbelief.html",
         "Passages on belief and unbelief, collected."),
        ("GotQuestions Blog", GQB + "understand-vs-trust.html",
         "On the difference between understanding God and trusting him."),
        ("Crossway", CW + "what-should-i-do-with-my-doubts-3-suggestions/",
         "Practical counsel for doubting: stay in community, and remember the "
         "church has faced these questions before."),
        ("Desiring God", "https://www.desiringgod.org/articles/thomas-was-not-judas",
         "Gavin Ortlund's counsel for doubters: doubt is not proof of fake faith, and God can use uncertainty for good."),
        ("Ligonier", "https://learn.ligonier.org/articles/doubt-and-assurance",
         "From Psalm 130, how believers move from doubt toward assurance by hoping in God's forgiveness and promises."),
    ],
    "greed-and-materialism.html": [
        ("GotQuestions.org", GQ + "Bible-greed.html",
         "What greed is, as Scripture describes it, and how it hides."),
        ("GotQuestions.org", GQ + "Bible-covetousness.html",
         "Coveting as the commandment that deals with the heart rather than "
         "the hands."),
        ("GotQuestions.org", GQ + "Bible-verses-about-money.html",
         "Passages on money, wealth and generosity, collected."),
        ("Crossway", CW + "a-battle-against-covetousness-is-a-battle-against-unbelief/",
         "Why coveting is ultimately a failure to trust God's provision, not "
         "just a wish for someone else's things."),
        ("Desiring God", "https://www.desiringgod.org/articles/be-content-with-what-you-have",
         "Contentment rooted in God's promise never to leave or forsake us (Hebrews 13:5), not in simply settling for less."),
    ],
    "grief-and-loss.html": [
        ("GotQuestions.org", GQ + "Bible-grief.html",
         "What Scripture gives to someone grieving, including permission to "
         "grieve."),
        ("GotQuestions.org", GQ + "Bible-mourning.html",
         "How mourning was practised in the Bible, and what that offers now."),
        ("GotQuestions Blog", GQB + "failed-adoption.html",
         "One family's account of a loss most people never hear about."),
        ("Crossway", CW + "how-do-you-deal-with-the-grief-sin-produces/",
         "Grief over one's own sin specifically, distinct from grief over "
         "loss."),
        ("Crossway", CW + "the-hope-christmas-brings-to-every-grieving-heart-god-with-us/",
         "A widow's first Christmas, and Immanuel traced from Genesis "
         "forward."),
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/misunderstood-grief/",
         "A father who lost a son on grief, every kind of loss, and the hope of restoration."),
    ],
    "identity-and-self-worth.html": [
        ("GotQuestions.org", GQ + "identity-in-Christ.html",
         "What it means to have an identity in Christ rather than in what you "
         "do."),
        ("GotQuestions.org", GQ + "self-worth.html",
         "Where Scripture locates human worth, and where it does not."),
        ("GotQuestions.org", GQ + "image-of-God.html",
         "The image of God, which is the ground everything else here stands "
         "on."),
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/sanctified-rehearse-identity/",
         "From Romans 6, why remembering who you are in Christ is the basis for growing in holiness."),
    ],
    "loneliness.html": [
        ("GotQuestions.org", GQ + "Bible-verses-about-loneliness.html",
         "Passages for someone who is alone, collected."),
        ("GotQuestions.org", GQ + "Bible-solitude.html",
         "The difference between loneliness and solitude, and why Jesus sought "
         "the second."),
        ("Crossway", CW + "how-christians-can-combat-the-loneliness-epidemic/",
         "Practical ways the church can answer the loneliness so many people "
         "now live with."),
        ("Desiring God", "https://www.desiringgod.org/articles/jesus-understands-loneliness",
         "Jesus knew isolation and forsakenness, so He understands and ends our loneliness."),
    ],
    "lust-and-sexual-sin.html": [
        ("GotQuestions.org", GQ + "Bible-verses-about-lust.html",
         "Passages on lust and purity, collected."),
        ("GotQuestions.org", GQ + "Bible-adultery.html",
         "What Scripture says about adultery, including Jesus' widening of the "
         "term."),
        ("GotQuestions Blog", GQB + "pornography-sin.html",
         "A direct pastoral answer on pornography."),
        ("Desiring God", "https://www.desiringgod.org/articles/anthem-strategies-for-fighting-lust",
         "John Piper's six practical strategies for resisting lust by turning to Christ's greater satisfaction."),
    ],
    "marriage-and-family.html": [
        ("GotQuestions.org", GQ + "Bible-verses-about-marriage.html",
         "Passages on marriage, collected."),
        ("GotQuestions.org", GQ + "Bible-parenting.html",
         "What the Bible actually gives parents, and what it leaves to "
         "wisdom."),
        ("GotQuestions.org", GQ + "Bible-verses-about-divorce.html",
         "Passages on divorce, collected, with the hard cases named."),
        ("Crossway", CW + "3-reasons-to-consider-using-a-devotional-with-your-family/",
         "A case for a regular family devotional time, and what a good one "
         "gives parents and children."),
        ("Crossway", CW + "is-my-kid-growing-in-christ/",
         "How parents can recognize real spiritual growth in a child, even "
         "when it looks small."),
        ("Crossway", CW + "four-steps-to-jump-start-your-family-bible-time/",
         "Simple first steps for making Bible reading a regular part of family "
         "life."),
        ("Desiring God", "https://www.desiringgod.org/articles/the-story-of-marriage-in-seven-verses",
         "Seven passages that tell the story of marriage from creation to Christ and the church."),
    ],
    "pride.html": [
        ("GotQuestions.org", GQ + "Bible-verses-about-pride.html",
         "Passages on pride, collected."),
        ("GotQuestions.org", GQ + "Bible-humility.html",
         "Humility as Scripture defines it, which is not self-contempt."),
        ("GotQuestions Blog", GQB + "pride-sin.html",
         "On pride as the sin underneath the other ones."),
        ("Crossway", CW + "a-checklist-to-diagnose-your-pride/",
         "A list of questions for spotting pride in yourself."),
        ("Desiring God", "https://www.desiringgod.org/articles/argue-with-your-pride",
         "From 1 Corinthians 1-4, how the cross destroys pride and grace humbles us."),
    ],
    "suffering.html": [
        ("GotQuestions.org", GQ + "Bible-suffering.html",
         "Why God allows suffering, taken as a real question rather than a "
         "rhetorical one."),
        ("GotQuestions.org", GQ + "Bible-verses-about-trials.html",
         "Passages on trials and endurance, collected."),
        ("BibleProject", BP + "how-does-the-bible-explain-suffering/",
         "How the whole Bible handles suffering, from Job to the cross."),
        ("GotQuestions Blog", GQB + "crash-turn.html",
         "On whether God uses injury and illness to get our attention."),
        ("Crossway", CW + "the-profound-connection-between-suffering-and-glory/",
         "Why Scripture ties present suffering to future glory, from the "
         "cross to 2 Corinthians 4:17."),
        ("CCEF", "https://www.ccef.org/an-open-letter-to-a-distressed-sufferer/",
         "A pastoral letter to someone in deep distress: Jesus, who suffered, is near by his Spirit, and we can bring our grief and doubts to God."),
    ],
    "temptation.html": [
        ("GotQuestions.org", GQ + "Bible-temptation.html",
         "What temptation is, how it works, and what Scripture says to do with "
         "it."),
        ("BibleProject", BP + "sin-iniquity-and-transgression-in-the-bible/",
         "Three words the Bible uses for sin, and why the distinctions "
         "matter."),
        ("GotQuestions.org", GQ + "Bible-verses-about-temptation.html",
         "The key passages on temptation gathered in one place, from James 1 "
         "to 1 Corinthians 10:13."),
        ("Ligonier", "https://learn.ligonier.org/articles/sovereign-help-temptation",
         "James 1, Hebrews 4 and 1 Corinthians 10:13 on why God allows temptation and the way of escape He provides."),
    ],
    "types-of-christ.html": [
        ("Crossway", CW + "beholding-christ-in-all-66-books-of-the-bible/",
         "A quick tour of how each part of Scripture points to Christ, from "
         "the Law through the Prophets."),
        ("Ligonier", "https://learn.ligonier.org/articles/what-is-typology",
         "How Old Testament people, events and institutions foreshadow Christ, and how to read them responsibly."),
    ],
    "unforgiveness-and-bitterness.html": [
        ("GotQuestions.org", GQ + "Bible-forgiveness.html",
         "What forgiveness is, and what it does not require."),
        ("GotQuestions.org", GQ + "Bible-bitterness.html",
         "How bitterness takes hold, and what Scripture says undoes it."),
        ("GotQuestions.org", GQ + "Bible-grudges.html",
         "On holding a grudge, and the cost of it."),
        ("Desiring God", "https://www.desiringgod.org/articles/we-cannot-cling-to-bitterness-and-god",
         "Why forgiving means giving up the right to retaliate, and how bitterness keeps us from God and joy."),
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/starve-bitterness/",
         "How bitterness grows when offenses are replayed, and how meditating on God's forgiveness starves it."),
    ],

    # --- topical pages ----------------------------------------------------
    "armor-of-god.html": [
        ("GotQuestions.org", GQ + "full-armor-of-God.html",
         "The armour of Ephesians 6, piece by piece."),
        ("GotQuestions.org", GQ + "spiritual-warfare.html",
         "What spiritual warfare is in Scripture, and what it is not."),
        ("Desiring God", "https://www.desiringgod.org/articles/tempted-and-unarmed",
         "Why we need the armor of God, and how it is put on daily by faith in ordinary battles with temptation."),
        ("Crossway", CW + "how-to-be-strong-in-the-lord/",
         "What standing firm in the Lord's strength looks like, from the "
         "opening of the armor passage."),
    ],
    "beatitudes.html": [
        ("GotQuestions.org", GQ + "beatitudes.html",
         "The Beatitudes as a set, and what 'blessed' translates."),
        ("BibleProject", BP + "what-is-the-sermon-on-the-mount/",
         "The sermon the Beatitudes open, and how its parts hold together."),
        ("BibleProject", BP + "what-does-it-mean-hunger-and-thirst-righteousness/",
         "One Beatitude at length: what righteousness meant to hunger for."),
        ("Ligonier", "https://learn.ligonier.org/articles/blessed-are-poor-spirit",
         "Why being poor in spirit, owning our spiritual bankruptcy, is the doorway into the Beatitudes."),
    ],
    "covenants.html": [
        ("BibleProject", BP + "covenants-the-backbone-bible/",
         "How the covenants connect into one storyline across both "
         "Testaments."),
        ("GotQuestions.org", GQ + "Bible-covenants.html",
         "Each covenant listed with its parties, promises and conditions."),
        ("GotQuestions.org", GQ + "new-covenant.html",
         "The new covenant, and what it does with the earlier ones."),
        ("Ligonier", "https://learn.ligonier.org/articles/what-covenant",
         "What a covenant is and how God's covenants structure His dealings with humanity."),
    ],
    "fruits-of-the-spirit.html": [
        ("BibleProject", BP + "fruits-spirit-and-their-meanings-bible/",
         "The nine fruits, with what each word meant in Greek."),
        ("GotQuestions.org", GQ + "fruit-of-the-Holy-Spirit.html",
         "Why Paul writes fruit singular rather than fruits plural, and what "
         "follows from it."),
    ],
    "i-am-statements.html": [
        ("GotQuestions.org", GQ + "Good-Shepherd.html",
         "'I am the good shepherd' against its Old Testament background."),
        ("GotQuestions.org", GQ + "bread-of-life.html",
         "'I am the bread of life' and the crowd that had just been fed."),
        ("GotQuestions.org", GQ + "I-AM-WHO-I-AM-Exodus-3-14.html",
         "The name at the burning bush that every 'I am' saying reaches back "
         "to."),
        ("Ligonier", "https://learn.ligonier.org/articles/how-is-jesus-the-bread-of-life",
         "John 6: Jesus as the true bread from heaven, echoing the manna."),
    ],
    "kings-of-israel.html": [
        ("GotQuestions.org", GQ + "kings-Israel-Judah.html",
         "The kings of both kingdoms in order, with reigns and assessments."),
        ("GotQuestions.org", GQ + "Israel-Northern-Southern-kingdoms.html",
         "How and why the kingdom split, which is what makes two king lists "
         "necessary."),
        ("BibleProject", BP + "david-whats-big-deal/",
         "Why David occupies so much of the Old Testament."),
        ("BibleProject", BP + "solomon-love-hate/",
         "Solomon read as the Bible itself reads him, admiringly and "
         "critically at once."),
        ("Ligonier", "https://learn.ligonier.org/articles/3-things-kings",
         "Three things to know about 1 and 2 Kings as theological history written for exiles."),
    ],
    "men-of-the-bible.html": [
        ("GotQuestions.org", GQ + "life-Abraham.html",
         "Abraham's life, gathered from across Genesis."),
        ("GotQuestions.org", GQ + "life-Moses.html",
         "Moses' life, from the basket to Mount Nebo."),
        ("BibleProject", BP + "abraham-melchizedek-jesus/",
         "The strangest encounter in Abraham's story, and where Hebrews takes "
         "it."),
    ],
    "miracles-of-jesus.html": [
        ("GotQuestions.org", GQ + "miracles-of-Jesus.html",
         "The miracles listed by Gospel, with where each is recorded."),
        ("BibleProject", BP + "teaching-and-signs-in-the-bible/",
         "Why John calls the miracles signs, and what they are signs of."),
        ("Ligonier", "https://learn.ligonier.org/articles/why-jesus-heal",
         "John MacArthur on what Jesus' healings revealed about His power, compassion and the deeper purpose of His coming."),
    ],
    "names-of-god.html": [
        ("GotQuestions.org", GQ + "names-of-God.html",
         "The names and titles of God, with the Hebrew behind each."),
        ("BibleProject", BP + "god-name-many-actually/",
         "Whether God has one name or many, and what the question is really "
         "asking."),
        ("BibleProject", BP + "what-is-the-shema/",
         "The confession that God is one, and what it asks of a reader."),
        ("Ligonier", "https://learn.ligonier.org/articles/many-names-of-god",
         "R.C. Sproul on how the names Scripture gives God reveal His character."),
    ],
    "parables-of-jesus.html": [
        ("GotQuestions.org", GQ + "Jesus-parables.html",
         "The parables listed with their references and their point."),
        ("BibleProject", BP + "are-the-parables-of-jesus-confusing-on-purpose/",
         "Why Jesus taught in a form that some of his hearers did not "
         "understand."),
        ("Crossway", CW + "4-things-you-have-in-common-with-the-prodigals-older-brother/",
         "On the parable of the prodigal son, from the older brother's side "
         "of the story."),
        ("Ligonier", "https://learn.ligonier.org/articles/purpose-parables",
         "Why Jesus spoke in parables, and what Matthew 13:13 shows about God's grace in giving understanding."),
    ],
    "prayers-in-the-bible.html": [
        ("GotQuestions.org", GQ + "Lords-Prayer.html",
         "The Lord's Prayer line by line."),
        ("GotQuestions.org", GQ + "Bible-verses-about-prayer.html",
         "Passages on prayer, collected."),
        ("Crossway", CW + "how-to-pray-for-the-soul-yours-or-anothers/",
         "How to pray Scripture's own requests for spiritual sight and desire, "
         "for yourself or someone else."),
        ("Desiring God", "https://www.desiringgod.org/articles/a-simple-way-to-pray-every-day",
         "Praying through the Lord's Prayer one petition at a time, after Luther."),
    ],
    "promises-of-god.html": [
        ("GotQuestions.org", GQ + "promises-of-God.html",
         "What the promises of God are, and how to tell which ones are "
         "addressed to you."),
        ("BibleProject", BP + "if-god-remembers-does-he-also-forget/",
         "What biblical language about God remembering and forgetting is "
         "doing."),
        ("Ligonier", "https://learn.ligonier.org/articles/doubt-killing-promises",
         "From Pilgrim's Progress, how the key called Promise opens the door out of doubt and despair."),
    ],
    "prophecy-and-fulfillment.html": [
        ("GotQuestions.org", GQ + "messianic-prophecies.html",
         "The messianic prophecies with their fulfillments, side by side."),
        ("GotQuestions.org", GQ + "Bible-prophecy.html",
         "What biblical prophecy is, which is broader than prediction."),
        ("BibleProject", BP + "how-does-the-bibles-story-lead-to-jesus/",
         "How the Old Testament story arrives where it does, read as one "
         "narrative."),
    ],
    "spiritual-disciplines.html": [
        ("GotQuestions.org", GQ + "spiritual-disciplines.html",
         "The disciplines named, with what each is for."),
        ("GotQuestions.org", GQ + "Bible-meditation.html",
         "Biblical meditation, and how it differs from other things by that "
         "name."),
        ("BibleProject", BP + "what-happens-when-we-read-bible-together/",
         "On reading Scripture in company rather than alone."),
        ("Crossway", CW + "5-steps-to-help-you-practice-meditation/",
         "A practical walk through biblical meditation, step by step."),
        ("Crossway", CW + "how-should-we-think-about-meditation-and-mindfulness/",
         "How meditating on God's word differs from mindfulness techniques "
         "aimed at clearing the mind."),
        ("Crossway", CW + "do-not-limit-your-engagement-with-scripture-to-your-quiet-time/",
         "On taking Scripture into the whole day, not only a set time of "
         "devotion."),
        ("Desiring God", "https://www.desiringgod.org/articles/put-yourself-in-the-path-of-gods-grace",
         "David Mathis on the disciplines as ways of putting ourselves in the path of God's grace: His word, prayer and fellowship."),
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/effort-is-not-the-opposite-of-grace/",
         "Why the effort the Christian life takes is a response to grace, not a way of earning God's favor."),
    ],
    "ten-commandments.html": [
        ("GotQuestions.org", GQ + "Ten-Commandments.html",
         "The ten, listed, with the numbering differences between traditions "
         "explained."),
        ("BibleProject", BP + "keeping-the-sabbath-is-it-still-relevant-to-christians-today/",
         "The fourth commandment specifically, and whether it still binds."),
        ("BibleProject", BP + "how-does-jesus-fulfill-law/",
         "What Jesus meant by fulfilling the law rather than abolishing it."),
        ("Ligonier", "https://learn.ligonier.org/articles/how-does-gods-law-apply-to-us-today",
         "The three uses of God's moral law, and why the gospel does not make it less important for believers."),
    ],
    "the-12-apostles.html": [
        ("GotQuestions.org", GQ + "twelve-apostles-disciples-12.html",
         "The twelve named, with what is known about each."),
        ("GotQuestions.org", GQ + "apostles-die.html",
         "How the apostles died, separating the recorded from the "
         "traditional."),
        ("GotQuestions.org", GQ + "difference-disciple-apostle.html",
         "The difference between a disciple and an apostle."),
    ],
    "the-church.html": [
        ("Crossway", CW + "what-is-the-communion-of-saints/",
         "What the creed means by the communion of saints, and why it is "
         "more than attendance."),
        ("9Marks", "https://www.9marks.org/article/what-is-a-church/",
         "What the word church means, and why a church is a committed gathering of believers rather than any group of Christians."),
        ("Ligonier", "https://learn.ligonier.org/articles/churchless-christian-oxymoron",
         "Why every Christian belongs in a local church, and why a churchless Christian is a contradiction."),
    ],
    "the-gospel.html": [
        ("GotQuestions.org", GQ + "what-is-the-gospel.html",
         "The gospel stated plainly, in the terms the New Testament uses."),
        ("BibleProject", BP + "what-are-the-gospels/",
         "What kind of writing the four Gospels are, and why there are four."),
        ("BibleProject", BP + "why-did-jesus-have-to-die-a-question-worth-unpacking/",
         "Why the cross was necessary, treated as a question rather than a "
         "formula."),
        ("Crossway", CW + "we-must-commit-to-the-functional-centrality-of-the-gospel/",
         "Why the gospel is meant to shape the whole Christian life day to "
         "day, not just how it begins."),
    ],
    "the-trinity.html": [
        ("GotQuestions.org", GQ + "Trinity-Bible.html",
         "The doctrine set out, with the passages it rests on."),
        ("GotQuestions.org", GQ + "Jesus-God-one-Deuteronomy-6-4.html",
         "How the confession that God is one sits alongside the deity of "
         "Christ."),
        ("Crossway", CW + "did-jesus-really-claim-to-be-god/",
         "The places in the Gospels where Jesus speaks and acts as only God "
         "can, taken one at a time."),
        ("Ligonier", "https://learn.ligonier.org/articles/5-things-trinity",
         "Five things to know about the Trinity, from Nicaea to why analogies fall short."),
    ],
    "women-of-the-bible.html": [
        ("GotQuestions.org", GQ + "women-in-the-Bible.html",
         "The women of Scripture, with where each appears."),
        ("BibleProject", BP + "7-powerful-women-bible-who-help-rescue-gods-people/",
         "Seven women whose actions turn the story, several of them easy to "
         "read past."),
        ("BibleProject", BP + "what-hagar-and-ishmaels-story-reveals-about-gods-purposes/",
         "Hagar, who is met by God in the wilderness and names him."),
    ],
    "aging-and-finishing-well.html": [
        ("Desiring God", "https://www.desiringgod.org/articles/do-not-fear-growing-old-with-him",
         "Why hope prevails when bodies fail: facing aging and dementia with resurrection hope."),
    ],
    "angels-and-demons.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/what-is-spiritual-warfare",
         "Fighting spiritual battles from Christ's already-won victory."),
    ],
    "courage.html": [
        ("Desiring God", "https://www.desiringgod.org/articles/courage-for-normal-christians",
         "From Acts 4\u20135: Spirit-given boldness to speak plainly about Jesus under pressure."),
    ],
    "fear-of-man.html": [
        ("Desiring God", "https://www.desiringgod.org/articles/you-cannot-please-god-and-people",
         "Five remedies for people-pleasing, chiefly fearing God more than people."),
    ],
    "how-we-got-the-bible.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/what-is-the-canon-of-scripture",
         "R.C. Sproul on how the church recognized the canon and the Apocrypha question."),
    ],
    "leaders-of-the-early-church.html": [
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/most-overlooked-missionary/",
         "Lessons from Barnabas, the New Testament's most overlooked missionary."),
    ],
    "sermon-on-the-mount.html": [
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/3-things-didnt-know-sermon-mount/",
         "The Sermon as grace-enabled discipleship, meant to be memorized and lived."),
    ],
    "sickness-and-healing.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/dealing-death-and-disease",
         "A writer facing cancer on five ways to meet disease and death trusting Christ."),
    ],
    "the-tongue.html": [
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/words-kill-words-give-life/",
         "From Proverbs: how everyday words wound or give life."),
    ],
    "attributes-of-god.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/what-is-holiness",
         "What God's holiness is, and how it shapes Christian integrity and purity."),
    ],
    "envy-and-comparison.html": [
        ("CCEF", "https://www.ccef.org/the-danger-of-comparison/",
         "How measuring ourselves against others breeds envy and discontent, and where to find our worth instead."),
    ],
    "exodus-and-wilderness.html": [
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/get-out-keller-exodus/",
         "Tim Keller on the Red Sea crossing: God saves completely by grace, not by the strength of our faith."),
    ],
    "feasts-of-israel.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/meeting-jesus-old-testament-feast",
         "How Passover and Firstfruits foreshadow Christ's death, resurrection and the new creation."),
    ],
    "gratitude-and-joy.html": [
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/give-thanks-find-joy/",
         "Gratitude that looks past the gifts to the Giver deepens both humility and joy."),
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/4-reasons-can-thankful-times-trouble/",
         "Four grounds for giving thanks in the middle of hardship, not for the hardship itself."),
    ],
    "heaven-and-the-last-things.html": [
        ("Desiring God", "https://www.desiringgod.org/articles/heaven-will-be-better-than-eden",
         "Nancy Guthrie on why the new creation will be better than Eden restored."),
    ],
    "holy-week.html": [
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/9-things-you-should-know-about-holy-week/",
         "A short guide to the days of Holy Week and how Christians have marked them."),
    ],
    "hope.html": [
        ("Desiring God", "https://www.desiringgod.org/articles/the-only-certain-hope-on-earth",
         "How Christian hope differs from optimism: a Spirit-given expectation grounded in God's promises in Christ."),
    ],
    "judges-of-israel.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/learning-judges",
         "R.C. Sproul on the cycle of sin, judgment, repentance and rescue in Judges, and God's faithfulness to restore."),
    ],
    "kingdom-of-god.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/what-is-kingdom-god",
         "R.C. Sproul on the messianic kingdom Jesus inaugurated and how Christians live as its citizens."),
    ],
    "knowing-gods-will.html": [
        ("Desiring God", "https://www.desiringgod.org/articles/when-gods-will-isnt-clear",
         "Why God leaves many decisions unspoken in Scripture, and how the Good Shepherd still guides us through them."),
    ],
    "money-and-generosity.html": [
        ("Desiring God", "https://www.desiringgod.org/articles/stinginess-and-the-generosity-of-god",
         "Randy Alcorn on how grasping God's generosity toward us turns stinginess into joyful giving."),
    ],
    "shame-and-guilt.html": [
        ("CCEF", "https://www.ccef.org/scripture-about-shame/",
         "Ed Welch traces shame through Scripture and shows relief comes by being joined to Jesus, not by earning it."),
    ],
    "sharing-your-faith.html": [
        ("Desiring God", "https://www.desiringgod.org/articles/too-afraid-to-say-nothing",
         "How fear of rejection silences our witness, and how a healthy fear of God and love for others can open our mouths."),
    ],
    "singleness-and-dating.html": [
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/singleness-with-purpose",
         "Singleness as a calling, not an identity, lived in contentment in Christ and service to the church."),
        ("Desiring God", "https://www.desiringgod.org/articles/single-is-never-second-best",
         "Lydia Brownback on why singleness is never God's second best."),
    ],
    "tabernacle-and-temple.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/jesus-is-the-new-temple",
         "How Eden, the tabernacle and Solomon's temple point to Jesus as the true temple, and the church as God's dwelling."),
    ],
    "the-prophets.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/how-to-read-the-prophets",
         "Four keys for reading the prophets: history, covenant, prophetic idiom and New Testament use."),
    ],
    "waiting-and-uncertainty.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/fruit-patience",
         "R.C. Sproul on Habakkuk 2: living by faith means patiently waiting on God's promises."),
    ],
    "words-of-salvation.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/5-things-justification",
         "Five things to know about justification by faith alone, from present peace with God to future hope."),
    ],
    "work-rest-and-burnout.html": [
        ("CCEF", "https://www.ccef.org/im-so-tired/",
         "A personal reflection on weariness and how Jesus meets tired people with compassion, one step at a time."),
    ],
    "worship.html": [
        ("Desiring God", "https://www.desiringgod.org/articles/singing-helps-us-feel-the-gospel",
         "Why God designed singing to join what we know of the gospel to what we feel."),
    ],
    "conflict-and-reconciliation.html": [
        ("Crossway", "https://www.crossway.org/articles/3-ways-we-handle-conflict/",
         "Handling conflict actively, diligently and quickly, from Matthew 5 and 18."),
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/peacemaking-a-gospel-necessity/",
         "Why humble, direct reconciliation rooted in God's forgiveness shows the gospel to a watching world."),
        ("Desiring God", "https://www.desiringgod.org/articles/conflict-an-opportunity-to-be-more-like-christ",
         "How conflict can become an opportunity to grow more like Christ the peacemaker."),
    ],
    "creation-and-the-fall.html": [
        ("GotQuestions.org", "https://www.gotquestions.org/fall-of-man.html",
         "What happened in Genesis 3, what it cost humanity, and the hope of redemption it points to."),
        ("Ligonier", "https://learn.ligonier.org/articles/made-in-gods-image",
         "What it means to be made in God's image, and how Christ is the true image of God."),
        ("Ligonier", "https://learn.ligonier.org/articles/the-cosmic-conflict",
         "R.C. Sproul on the serpent's offer of autonomy in Genesis 3 and the conflict it began."),
    ],
    "friendship-and-community.html": [
        ("Crossway", "https://www.crossway.org/articles/a-brief-biblical-theology-of-friendship/",
         "Friendship traced through Scripture, from Eden through the fall to its restoration in Jesus."),
        ("The Gospel Coalition", "https://www.thegospelcoalition.org/article/the-gospel-and-friendship/",
         "What John 15 teaches about sacrificial, gospel-shaped friendship."),
    ],
    "names-of-jesus.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/who-is-jesus",
         "How the names Jesus, Immanuel and Christ reveal who He is."),
        ("GotQuestions.org", "https://www.gotquestions.org/what-does-Christ-mean.html",
         "Why \"Christ\" is a title meaning Anointed One, Messiah, and not a surname."),
        ("Desiring God", "https://www.desiringgod.org/articles/beloved-roads-to-bethlehem",
         "Sinclair Ferguson on the four names of Isaiah 9:6: Wonderful Counselor, Mighty God, Everlasting Father, Prince of Peace."),
    ],
    "parenting.html": [
        ("Ligonier", "https://learn.ligonier.org/articles/wisdom-principles-for-christian-parenting",
         "Three principles: parenting as a sacred trust, being present, and taking the long view."),
        ("Desiring God", "https://www.desiringgod.org/articles/good-parents-connect-not-just-correct",
         "Why good parenting nourishes and encourages a child's heart, not only corrects behavior."),
        ("Crossway", "https://www.crossway.org/articles/the-best-parenting-passage-in-the-entire-bible/",
         "Why the Great Commission frames a parent's main task: raising children as disciples of Jesus."),
    ],
    "the-holy-spirit.html": [
        ("GotQuestions.org", "https://www.gotquestions.org/who-Holy-Spirit.html",
         "Who the Holy Spirit is: the third Person of the Godhead, personal and fully divine."),
        ("GotQuestions.org", "https://www.gotquestions.org/Holy-Spirit-person.html",
         "Why Scripture treats the Spirit as a Person who speaks, grieves and guides, not an impersonal force."),
    ],
    # Dec 2026: pages built this month
    'advent-and-the-incarnation.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/what-is-Advent.html',
         "What the Advent season is, where its traditions come from, and how it looks to both Christmas and Christ's return."),
        ('Desiring God', 'https://www.desiringgod.org/articles/what-is-the-incarnation',
         'A clear explanation of how the eternal Son of God became fully man without ceasing to be God.'),
        ('Crossway', 'https://www.crossway.org/articles/what-does-the-bible-say-about-the-incarnation/',
         'Elyse Fitzpatrick on why the Son took on a real human body to live and die in our place.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/10-things-you-should-know-about-the-incarnation/',
         "Stephen Wellum's ten key truths about the incarnation and why it matters for our salvation."),
    ],
    'assurance-of-salvation.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/assurance-salvation.html',
         "Why assurance rests on God's promises in his Word rather than on feelings or performance."),
        ('Ligonier', 'https://learn.ligonier.org/qas/how-can-i-obtain-assurance-of-salvation',
         'John MacArthur on how a sound grasp of salvation and the marks of a believer bring assurance.'),
        ('Desiring God', 'https://www.desiringgod.org/interviews/how-do-i-know-im-saved',
         "John Piper answers a listener: salvation comes through trusting Jesus, and assurance is the Spirit's gift."),
    ],
    'caring-for-aging-parents.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/caring-for-old-parents.html',
         'What 1 Timothy 5 and Ephesians 6 teach about our duty to care for elderly parents.'),
        ('Desiring God', 'https://www.desiringgod.org/articles/honor-your-elderly-parents',
         'Kathleen Nielson on honoring aging parents as a God-given calling, with practical counsel for the work.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/caring-aging-parents/',
         "A daughter's story of caring for a believing and an unbelieving parent, and how it grew her faith."),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/forget-care-caregivers/',
         'Practical ways the church can pray for, include and support worn-out caregivers.'),
    ],
    'baptism-and-the-lords-supper.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/Christian-baptism.html',
         'Why baptism matters as a step of obedience after salvation, and how it differs from the baptism of John.'),
        ('Crossway', 'https://www.crossway.org/articles/why-do-we-get-baptized-one-time-but-take-communion-many-times/',
         'How baptism marks the beginning of union with Christ and the Supper our continuing communion with Him.'),
        ('Crossway', 'https://www.crossway.org/articles/4-questions-about-the-lords-supper/',
         "Short answers on what the Lord's Supper means, who it is for and how to take part well."),
    ],
    'reasons-to-believe.html': [
        ('Crossway', 'https://www.crossway.org/articles/4-points-of-evidence-for-the-resurrection/',
         "Neil Shenvi on the burial, the empty tomb, the apostles' belief and the conversion of Paul."),
        ('Desiring God', 'https://www.desiringgod.org/articles/historical-evidence-for-the-resurrection',
         'Matt Perman sets out the historical case that Jesus rose from the dead.'),
        ('GotQuestions.org', 'https://www.gotquestions.org/why-believe-resurrection.html',
         'Several lines of evidence for the resurrection, beginning with the sincerity of the eyewitnesses.'),
    ],
    'divorce-and-separation.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/grounds-for-divorce.html',
         'The biblical grounds for divorce, and why separation is right when a spouse or child is at risk.'),
        ('Crossway', 'https://www.crossway.org/articles/practical-counsel-to-those-who-have-experienced-painful-divorce',
         'Wayne Grudem offers comfort and counsel to Christians who have been through a divorce.'),
        ('Desiring God', 'https://www.desiringgod.org/articles/the-divorced-need-you-to-draw-near',
         'Vaneetha Rendall Risner on how church leaders and members can walk with divorced believers.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/care-divorced-people-church/',
         'Practical ways a church can include and encourage people who have been through divorce.'),
    ],
    'church-history.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/church-history.html',
         'Why knowing church history keeps us grounded and helps us spot old errors dressed up as new ideas.'),
        ('Crossway', 'https://www.crossway.org/articles/why-should-christians-care-about-church-history/',
         'Michael Haykin on how God works through history and what studying the past does for our faith.'),
    ],
    'denominations.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/what-is-a-denomination.html',
         'What a denomination is, and how believers stay united across denominational lines.'),
        ('GotQuestions.org', 'https://www.gotquestions.org/one-church.html',
         'The one universal church and the many local churches, and how to hold differences without division.'),
        ('Crossway', 'https://www.crossway.org/articles/5-questions-about-the-reformation/',
         'Gerald Bray answers five questions on the Reformation, including why Protestants divided and how they differ from Catholics.'),
    ],
    'heroes-of-church-history.html': [
        ('Crossway', 'https://www.crossway.org/articles/21-key-christian-figures-you-should-know/',
         "Short sketches of 21 leaders from church history, adapted from John Piper's biographies."),
        ('Desiring God', 'https://www.desiringgod.org/interviews/friends-you-need-are-buried-in-the-past-q-and-a-on-christian-biographies',
         'John Piper on why and how to read Christian biographies, from Edwards to Spurgeon and Lewis.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/blogs/evangelical-history/70-biography-recommendations-from-christian-historians/',
         'Christian historians each recommend their top biographies of faithful believers.'),
    ],
    'heroes-of-faith.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/Hall-of-Faith.html',
         'What the "Hall of Faith" in Hebrews 11 is and why its readers were urged to imitate these believers.'),
        ('GotQuestions.org', 'https://www.gotquestions.org/faith-evidence-of-things-not-seen.html',
         'What Hebrews 11:1 means by faith as the assurance of things hoped for and the conviction of things not seen.'),
        ('Desiring God', 'https://www.desiringgod.org/articles/forgotten-today-remembered-forever',
         "Hebrews 11's unnamed sufferers remind us that believers the world forgets are known to God."),
    ],
    'holiness-and-sanctification.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/sanctification.html',
         'Sanctification in its three tenses: set apart in Christ, growing now, and made perfect in glory.'),
        ('Ligonier', 'https://learn.ligonier.org/articles/being-and-becoming',
         'W. Duncan Rankin on how believers are declared holy in Christ and then made more like him by grace.'),
        ('Desiring God', 'https://www.desiringgod.org/interviews/if-all-my-sins-are-forgiven-why-pursue-holiness',
         'John Piper on why forgiven people still pursue holiness, and how sanctification confirms justification.'),
        ('Crossway', 'https://www.crossway.org/articles/10-key-bible-verses-on-sanctification/',
         'Ten key passages on sanctification with brief notes from the ESV Study Bible.'),
    ],
    'infertility-and-pregnancy-loss.html': [
        ('Crossway', 'https://www.crossway.org/articles/a-story-of-grace-in-the-face-of-infertility/',
         "A couple's honest story of infertility, miscarriage and adoption, and how they saw God at work."),
        ('Desiring God', 'https://www.desiringgod.org/articles/through-the-valley-of-miscarriage',
         'Gentle, Scripture-filled encouragement for mothers grieving a miscarriage.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/joy-sorrow-miscarriage-childlessness/',
         "One woman's journey through repeated loss and childlessness to God's sufficiency."),
        ('GotQuestions.org', 'https://www.gotquestions.org/miscarriage-Bible.html',
         'What the Bible says to grieving parents after a miscarriage, and the compassion of God toward them.'),
    ],
    'job-loss-and-career-change.html': [
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/spiritual-care-unemployed/',
         'Joe Carter on job loss as a spiritual as well as financial crisis, and how the church can help.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/when-you-are-in-between-jobs/',
         'Ten lessons about faith, work and identity learned in a season between jobs.'),
        ('GotQuestions.org', 'https://www.gotquestions.org/finding-a-job.html',
         'Staying encouraged when the job search drags on: trust, prayer, gratitude and fellowship.'),
    ],
    'joshua-and-the-promised-land.html': [
        ('BibleProject', 'https://bibleproject.com/guides/book-of-joshua/',
         'A guide to the book of Joshua: entering the land, the battles, the tribal allotments and the call to faithfulness.'),
        ('GotQuestions.org', 'https://www.gotquestions.org/conquest-of-Canaan.html',
         'What happened in the conquest of Canaan, from Jericho and Ai to the southern and northern campaigns.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/read-joshua-boring-chapters/',
         'Why the land-division chapters of Joshua are worth reading: they show God keeping every promise.'),
    ],
    'law-and-grace.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/not-under-the-law.html',
         'What it means that Christians are not under the law, and why that never means living lawlessly.'),
        ('Ligonier', 'https://learn.ligonier.org/articles/one-genuine-cure-legalism-and-antinomianism',
         'Sinclair Ferguson on why union with Christ is the one real cure for both legalism and license.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/blogs/kevin-deyoung/theological-primer-law-and-gospel/',
         "Kevin DeYoung's short primer on how the law and the gospel fit together."),
        ('9Marks', 'https://www.9marks.org/article/what-do-christians-obey-from-the-old-testament-and-why/',
         'Which Old Testament laws Christians still obey today, and the reasons why.'),
    ],
    'life-of-jesus.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/timeline-of-Jesus-life.html',
         "A broad timeline of the key events in Jesus' life, with a note on why the Gospels group events by theme."),
        ('GotQuestions.org', 'https://www.gotquestions.org/life-of-Christ.html',
         "The first part of a walk through Jesus' life, from His birth to the Sermon on the Mount."),
        ('Crossway', 'https://www.crossway.org/articles/setting-the-stage-for-the-four-gospels/',
         'How the four Gospels give reliable eyewitness accounts of Jesus, each for a different audience.'),
    ],
    'return-from-exile.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/Book-of-Ezra.html',
         'A survey of Ezra: who wrote it, when, why, and the key verses to know.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/commentary/nehemiah/',
         "Russell Meek's commentary on Nehemiah and how God's sovereignty worked through the rebuilding of the wall."),
        ('BibleProject', 'https://bibleproject.com/guides/book-of-esther/',
         'A guide to Esther, where God is never named but His providence is at work in every scene.'),
    ],
    'samuel-saul-and-david.html': [
        ('BibleProject', 'https://bibleproject.com/guides/books-of-samuel/',
         "A guide to 1 and 2 Samuel and Israel's move from the judges to a united kingdom under Saul and David."),
        ('Crossway', 'https://www.crossway.org/articles/the-gospel-in-12-samuel/',
         'How the stories of Saul and David point to God as the true King and to the coming Savior.'),
        ('Desiring God', 'https://www.desiringgod.org/articles/how-to-fail-as-a-leader',
         "Four warnings from King Saul's pride and disobedience for anyone who leads."),
        ('GotQuestions.org', 'https://www.gotquestions.org/Book-of-1-Samuel.html',
         "A survey of 1 Samuel from Samuel's birth through Saul's fall and David's rise."),
    ],
    'technology-and-social-media.html': [
        ('Desiring God', 'https://www.desiringgod.org/articles/going-deep-on-our-smartphone-and-social-media-habits',
         'Tony Reinke and Alastair Roberts on how phones and social media shape our habits and relationships.'),
        ('Crossway', 'https://www.crossway.org/articles/how-to-fight-your-phone-idolatry/',
         'Brett McCracken on recognizing phone habits as idolatry and three steps to fight it.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/limiting-phone-view-god/',
         'A mother and teacher on how cutting back her phone use sharpened her prayer and Bible reading.'),
        ('Crossway', 'https://www.crossway.org/articles/how-to-help-your-teens-use-their-phones-for-good/',
         'Practical help for parents guiding teenagers toward wise, Christ-centered phone use.'),
    ],
    'the-book-of-acts.html': [
        ('BibleProject', 'https://bibleproject.com/guides/book-of-acts/',
         'A guide to Acts and how the early Jesus community grew into a movement for every nation.'),
        ('Ligonier', 'https://learn.ligonier.org/articles/3-things-acts',
         'Three things to know about Acts, including the risen Christ at work through His church.'),
        ('Crossway', 'https://www.crossway.org/articles/the-gospel-in-acts/',
         'How the gospel crossed every barrier in Acts on its way from Jerusalem to the ends of the earth.'),
    ],
    'the-book-of-revelation.html': [
        ('Ligonier', 'https://learn.ligonier.org/articles/interpreting-revelation',
         'Cornelis Venema weighs the main ways Christians read Revelation, fairly and carefully.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/literal-symbolic-reading-revelation/',
         "Benjamin Gladd on reading Revelation's symbols responsibly."),
        ('GotQuestions.org', 'https://www.gotquestions.org/Book-Revelation.html',
         'An outline of Revelation and how to understand it, from a futurist point of view.'),
    ],
    'the-crusades.html': [
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/article/the-speech-that-launched-the-crusades/',
         'Dan Doriani on the 1095 speech that launched the Crusades and the cultural ideas it drew on.'),
    ],
    'the-letters-of-paul.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/Pauline-epistles.html',
         "An overview of Paul's thirteen letters and what they teach."),
        ('Desiring God', 'https://www.desiringgod.org/articles/the-chronology-of-the-new-testament',
         "John Piper's timeline of the New Testament, with approximate dates for each of Paul's letters."),
        ('Ligonier', 'https://learn.ligonier.org/articles/5-things-paul',
         'Five lesser-known facts about the apostle Paul and his letters.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/essay/epistles-revelation/',
         "Benjamin Merkle's introduction to reading the New Testament letters well."),
    ],
    'the-patriarchs.html': [
        ('GotQuestions.org', 'https://www.gotquestions.org/biblical-patriarchs.html',
         "Who the patriarchs were, centered on Abraham, Isaac, Jacob and Jacob's twelve sons."),
        ('GotQuestions.org', 'https://www.gotquestions.org/God-of-Abraham-Isaac-Jacob.html',
         'Why God calls Himself the God of Abraham, Isaac and Jacob, and how that name echoes through Scripture.'),
        ('Ligonier', 'https://learn.ligonier.org/articles/ancient-promises',
         'R.C. Sproul on the covenant promises of Genesis and how they point forward to Christ.'),
    ],
    'the-wisdom-books.html': [
        ('Ligonier', 'https://learn.ligonier.org/articles/how-to-read-wisdom-literature',
         "How to read the Bible's wisdom books with humility, seeing both the patterns and the exceptions."),
        ('GotQuestions.org', 'https://www.gotquestions.org/wisdom-literature.html',
         'What wisdom literature is and which books of the Bible belong to it.'),
        ('The Gospel Coalition', 'https://www.thegospelcoalition.org/essay/wisdom-literature/',
         'An introduction to Old Testament wisdom in Proverbs, Job, Ecclesiastes and the Psalms.'),
    ],
}


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

def link_label(source):
    """The text the reader sees for a source's link."""
    return SOURCES[source][0]


def render_item(source, url, note):
    """The inner content of one entry, without the <li> wrapper."""
    return (f"<strong>{source}:</strong> "
            f"{LINK.format(url=url, label=link_label(source))} {note}")


def render_li(source, url, note):
    """One list item for a chapter page's tab pane, matching the Commentary
    tab's shape exactly. .tab-content in site/style.css supplies the indent and
    the gold star bullet, so nothing is needed here."""
    return f"<li>{render_item(source, url, note)}</li>"


# Styling for a list item on a topical or life page, which has no .tab-content
# ancestor to inherit from.
#
# style.css opens with `* { margin: 0; padding: 0; box-sizing: border-box; }`,
# which zeroes a ul's default padding-left. It does not reset list-style, so a
# plain <ul> there keeps its disc marker with no room to sit in, and because
# markers are drawn outside the content box the discs hang left of the text --
# visibly flush against the card's left edge on mobile, where .section-block
# padding drops from 32px to 16px. Chapter pages avoid this because
# `.tab-content ul { padding-left: 20px; list-style: none; }` restores the room
# and swaps the disc for the gold star.
#
# These declarations reproduce that rule's box model exactly rather than merely
# approximating it: 20px of padding on the ul, no list marker, the star as the
# first inline content of each item followed by a space, and the same
# 0.92rem / 1.7 / --text-secondary body with 10px between items.
#
# Inline content, not an absolutely positioned marker. Absolute positioning would
# give a hanging indent where wrapped lines clear the star, which looks tidier but
# is NOT what the chapter pages do -- `content: "✦ "` on a ::before is inline, so
# there the star sits at the 20px mark and wrapped lines return to 20px, under it.
# Matching the tab meant copying that, not improving on it.
#
# Each repo resolves --accent-gold-light to its own gold, #c49a2a upstream and
# #c9a96e on New River, so no color is hardcoded.
#
# The star is markup rather than a ::before rule on purpose. site/style.css is on
# the sync's preserve list, so a rule there has to be added by hand in both
# repos, and both WORKFLOW.md and CLAUDE_HANDOFF.md flag that as the mistake that
# has already been made twice. Keeping it inline keeps it in one regenerable
# script.
TOPIC_UL_STYLE = "padding-left:20px;list-style:none;margin:0;"
TOPIC_LI_STYLE = ("font-size:0.92rem;line-height:1.7;"
                  "color:var(--text-secondary);margin-bottom:10px;")
TOPIC_MARKER_STYLE = "color:var(--accent-gold-light);"

# U+2726 BLACK FOUR POINTED STAR, the same glyph style.css uses. Written as a
# numeric reference rather than the literal character so it cannot be turned into
# U+FFFD by a non-UTF-8 tool, which has happened to this repo before -- 173 video
# captions needed repairing for exactly that reason. The verification pass greps
# for U+FFFD and expects zero.
STAR = "&#10022;"


def render_li_standalone(source, url, note):
    """One list item for a topical or life page, carrying its own star because no
    stylesheet rule covers it. The trailing space after the star matches the
    `content: "✦ "` it is standing in for. See TOPIC_UL_STYLE above."""
    return (f'<li style="{TOPIC_LI_STYLE}">'
            f'<span aria-hidden="true" style="{TOPIC_MARKER_STYLE}">{STAR}</span> '
            f"{render_item(source, url, note)}</li>")


def gq_book_entry(book_slug):
    """The derived GotQuestions.org overview link for a book. This is what
    guarantees every chapter page has at least one article."""
    page = GQ_BOOK_PAGE[book_slug]
    title = BOOK_TITLE[book_slug]
    subject = title if book_slug in NO_BOOK_OF else f"the book of {title}"
    return ("GotQuestions.org", f"{GQ}{page}.html",
            f"On the whole book: an overview of {subject} -- who wrote it, "
            f"when, why, and how it fits the rest of Scripture.")


def chapter_entries(book_slug, chapter):
    """Ordered entries for one chapter page: anything specific to this chapter
    first, then whole-book material, then the derived overview last.

    Chapter-first ordering matters. A reader on Psalm 23 should meet the article
    about Psalm 23 before the one about the Psalms in general.
    """
    out = []
    out += list(CHAPTER_ARTICLES.get((book_slug, chapter), []))
    out += list(BOOK_ARTICLES.get(book_slug, []))
    out.append(gq_book_entry(book_slug))
    return [e for e in out if e[1] not in DROP_ARTICLE_URLS]


def page_entries(filename):
    """Entries for a topical or life page. Empty list if the page has none."""
    out = list(TOPIC_ARTICLES.get(filename, []))
    return [e for e in out if e[1] not in DROP_ARTICLE_URLS]


def all_urls():
    """Every URL this module would put on the site, for link checking."""
    seen = set()
    for entries in list(CHAPTER_ARTICLES.values()) + \
            list(BOOK_ARTICLES.values()) + list(TOPIC_ARTICLES.values()):
        for _, url, _ in entries:
            seen.add(url)
    for slug in GQ_BOOK_PAGE:
        seen.add(gq_book_entry(slug)[1])
    return sorted(seen - set(DROP_ARTICLE_URLS))


def source_of(url):
    """Which allowed source a URL belongs to, or None if it is not one of ours."""
    for label, (_, home, _why) in SOURCES.items():
        host = re.match(r"https?://[^/]+", home).group(0)
        if url.startswith(host):
            return label
    return None


# ---------------------------------------------------------------------------
# Weekly polling
# ---------------------------------------------------------------------------
#
# What check_new_articles.py fetches. Kept here rather than in that script so
# the allow list and the feed list cannot disagree about which sites are in
# scope.
#
# Two shapes, because the sources offer different things:
#
#   rss       Crossway. It has no article sitemap at all -- its sitemap.xml is
#             11,588 URLs of books, authors, bibles and tracts with zero
#             articles -- and ?page=N on the archive is ignored. What it does
#             have is a feed per topic tag, each carrying the latest 15. Fanning
#             out across the tags below is the only way to see more than 15
#             articles, and it is also the freshest view of the four sources.
#             /search/ is Disallow in their robots.txt and is not touched.
#
#   sitemap   The other three. BibleProject has no feed but a clean 76-article
#             sitemap; both GotQuestions properties publish a sitemap with
#             lastmod on every URL.

# Crossway topic feeds worth watching. Chosen to match what this site actually
# has pages for: chapter study, the topical pages, and the life pages. The 20-odd
# tags left out are company-news, book-news, digital-news, bible-news, giveaway,
# interview, video, product-series, ministry-projects and similar -- they carry
# announcements and sales rather than teaching.
CROSSWAY_TAGS = [
    # scripture and study
    "the-bible", "old-testament", "new-testament", "biblical-theology",
    "bible-study", "bible-translation", "theology", "the-gospel",
    "how-jesus-fulfilled-prophecy", "breaking-down-jesuss-most-famous-sermons",
    # God and doctrine
    "god-the-father", "god-the-son", "god-the-holy-spirit", "the-trinity",
    "grace", "salvation", "justification", "sanctification", "sin", "humanity",
    "angels-and-demons", "spiritual-warfare", "the-end-times",
    "heaven-and-hell", "death",
    # the topical pages
    "prayer", "discipleship", "apologetics", "baptism", "the-lords-supper",
    "corporate-worship", "the-church", "women", "men",
    # the life pages
    "fear-and-anxiety", "trials-and-suffering", "marriage", "family",
    "parenting", "motherhood", "fatherhood", "money", "sex", "singleness",
    "dating", "hope-for-idolaters", "putting-on-the-new-self",
    "the-christian-life", "work-and-vocation", "health",
    "infertility-miscarriage",
]

# Slug shapes on gotquestions.org that could plausibly become an Articles entry.
#
# The English sitemap is 10,887 URLs. Tracking all of them would mean a 550 KB
# state file committed every week, and most of those pages answer questions this
# site has no page for. These five patterns select the 920 URLs that map onto
# something here -- the per-book overviews, the two large curated series, the
# pages naming a book and chapter, and the per-person life summaries. Anything
# outside them is out of scope for the weekly poll, not forbidden: a page found
# by hand can still be added to the tables above.
_GQ_BOOKS = (
    "Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1-Samuel|"
    "2-Samuel|1-Kings|2-Kings|1-Chronicles|2-Chronicles|Ezra|Nehemiah|Esther|"
    "Job|Psalms|Psalm|Proverbs|Ecclesiastes|Isaiah|Jeremiah|Lamentations|"
    "Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|"
    "Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|"
    "1-Corinthians|2-Corinthians|Galatians|Ephesians|Philippians|Colossians|"
    "1-Thessalonians|2-Thessalonians|1-Timothy|2-Timothy|Titus|Philemon|"
    "Hebrews|James|1-Peter|2-Peter|1-John|2-John|3-John|Jude|Revelation"
)
GQ_KEEP = [
    r"/(?:Book|Gospel)-of-[A-Za-z0-9-]+\.html$",
    r"/Bible-[A-Za-z][A-Za-z0-9-]*\.html$",
    r"/life-[A-Z][A-Za-z0-9-]*\.html$",
    r"/[A-Za-z0-9-]*(?<![A-Za-z0-9])(?:%s)-\d{1,3}(?![0-9])[A-Za-z0-9-]*\.html$"
    % _GQ_BOOKS,
]

# Navigation and housekeeping pages on the blog, which sits in the same flat
# directory as its posts and so cannot be told apart by URL shape.
GQB_SKIP = {
    "about", "cultural", "insights", "life", "musings", "new", "top20",
    "haters", "testimony", "s-michael-houdmann", "recommended-resources",
    "follow-up", "got-donations", "got-debate", "got-hate-mail",
    "favorite-question", "funny-questions", "stupid-questions",
    "question-wording", "millstone-award", "copy-it-right",
}

FEEDS = {
    "Crossway": {
        "kind": "rss",
        "urls": [CW + "rss/"] + [CW + f"tag/{t}/rss/" for t in CROSSWAY_TAGS],
        "keep": [r"^https://www\.crossway\.org/articles/[a-z0-9][^/]*/$"],
    },
    "BibleProject": {
        "kind": "sitemap",
        "urls": ["https://bibleproject.com/en/sitemap.xml"],
        "keep": [r"^https://bibleproject\.com/articles/[a-z0-9][^/]*/$"],
    },
    "GotQuestions.org": {
        "kind": "sitemap",
        "urls": [GQ + "sitemap.xml"],
        "keep": GQ_KEEP,
    },
    "GotQuestions Blog": {
        "kind": "sitemap",
        "urls": [GQB + "sitemap.xml"],
        "keep": [r"^https://www\.gotquestions\.blog/[A-Za-z0-9][A-Za-z0-9-]*\.html$"],
    },
    # Added Dec 2026. A source with no state yet is seeded on its first run
    # (check_new_articles.py), so Ligonier's full sitemap is recorded as seen
    # rather than reported. CCEF's feed redirects to control.ccef.org; links on
    # that host are rewritten to www by check_new_articles.normalise_url.
    "CCEF": {
        "kind": "rss",
        "urls": ["https://www.ccef.org/feed/"],
        "keep": [r"^https://www\.ccef\.org/[a-z0-9][a-z0-9-]*/$"],
    },
    "Ligonier": {
        "kind": "sitemap",
        "urls": ["https://learn.ligonier.org/sitemap-articles.xml"],
        "keep": [r"^https://learn\.ligonier\.org/articles/[a-z0-9][a-z0-9-]*/?$"],
    },
    "Desiring God": {
        # Item links are tracking redirects; the checker takes the real
        # desiringgod.org/articles/ link from the item's guid or description.
        "kind": "rss",
        "urls": ["https://rss.desiringgod.org/"],
        "keep": [r"^https://www\.desiringgod\.org/articles/[a-z0-9][a-z0-9-]*$"],
    },
    "The Gospel Coalition": {
        "kind": "rss",
        "urls": ["https://www.thegospelcoalition.org/feed/"],
        "keep": [r"^https://www\.thegospelcoalition\.org/article/[a-z0-9][a-z0-9-]*/$"],
    },
    "9Marks": {
        "kind": "rss",
        "urls": ["https://www.9marks.org/feed/"],
        "keep": [r"^https://www\.9marks\.org/article/[a-z0-9][a-z0-9-]*/$"],
    },
}


def in_scope(source, url):
    """True if a URL found in a feed is the kind of thing this source is watched
    for. Keeps navigation pages, tag indexes and non-article sections out of the
    weekly report."""
    spec = FEEDS.get(source)
    if not spec:
        return False
    if not any(re.search(p, url) for p in spec["keep"]):
        return False
    if source == "GotQuestions Blog":
        slug = url.rstrip("/").rsplit("/", 1)[-1][: -len(".html")]
        if slug in GQB_SKIP:
            return False
    return True


def already_on_site(url):
    """True if this URL is already linked from a page, or has been ruled out.
    Either way it should never be suggested again."""
    return url in set(all_urls()) or url in DROP_ARTICLE_URLS
