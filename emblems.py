"""Line emblems for the study banners. 64x64 viewBox, drawn with stroke only.
Stroke width, colour and caps come from CSS (.hero-emblem svg), so these hold
paths and nothing else. Keys are page filenames without .html."""
import math


def _ring(n, cx, cy, r, dot):
    out = []
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        out.append(f'<circle cx="{cx + r * math.cos(a):.1f}" cy="{cy + r * math.sin(a):.1f}" r="{dot}"/>')
    return "".join(out)


def _wheat():
    parts = ['<path d="M32 58V10"/>', '<path d="M32 10C29 14 29 18 32 22C35 18 35 14 32 10Z"/>']
    for y in (26, 38, 50):
        parts.append(f'<path d="M32 {y}C25 {y} 20 {y-5} 20 {y-12}C27 {y-12} 32 {y-7} 32 {y}Z"/>')
        parts.append(f'<path d="M32 {y}C39 {y} 44 {y-5} 44 {y-12}C37 {y-12} 32 {y-7} 32 {y}Z"/>')
    return "".join(parts)


E = {
    # ---- life studies -------------------------------------------------------
    "addiction": '<rect x="6" y="34" width="26" height="14" rx="7" transform="rotate(-38 19 41)"/><rect x="32" y="16" width="26" height="14" rx="7" transform="rotate(-38 45 23)"/><path d="M27 21L23 16"/><path d="M33 26L33 20"/><path d="M38 32L44 33"/>',
    "aging-and-finishing-well": '<path d="M32 58V30"/><path d="M32 30C32 20 24 14 14 14C14 24 22 30 32 30Z"/><path d="M32 38C32 28 40 22 50 22C50 32 42 38 32 38Z"/><path d="M20 58H44"/><path d="M38 8C40 10 40 12 38 14"/><path d="M44 6C47 9 47 13 44 16"/>',
    "anger": '<path d="M6 42H58"/><path d="M20 42A12 12 0 0 1 44 42"/><path d="M32 17V23"/><path d="M14.5 24.5L19 29"/><path d="M49.5 24.5L45 29"/><path d="M8 34H13"/><path d="M51 34H56"/><path d="M16 50H48"/><path d="M25 57H39"/>',
    "anxiety-and-fear": '<path d="M17 38A9 9 0 0 1 19 21A12 12 0 0 1 42 19A10 10 0 0 1 47 38Z"/><path d="M34 38L27 48H35L29 58"/>',
    "conflict-and-reconciliation": '<path d="M6 34L18 22L28 26L36 20"/><path d="M58 34L46 22L36 20L30 26C28 28 29 31 32 31L38 29L46 37"/><path d="M18 22V40L28 48"/><path d="M46 37L40 43"/><path d="M28 48C30 50 33 50 34 48L40 43"/><path d="M32 6V12"/><path d="M24 9L26 13"/><path d="M40 9L38 13"/>',
    "courage": '<path d="M32 6L52 14V30C52 43 43 52 32 58C21 52 12 43 12 30V14Z"/><path d="M32 18L35 26H43L37 31L39 39L32 34L25 39L27 31L21 26H29Z"/>',
    "depression-and-hopelessness": '<path d="M32 7C38 14 39 20 32 27C25 20 26 14 32 7Z"/><path d="M32 27V32"/><path d="M26 32H38V54H26Z"/><path d="M20 54H44"/>',
    "doubt-and-unbelief": '<path d="M22 24C22 16 27 11 33 11C40 11 44 16 44 21C44 28 36 29 33 35V38"/><circle cx="33" cy="50" r="2.2" fill="currentColor" stroke="none"/>',
    "envy-and-comparison": '<path d="M8 32C14 21 22 16 32 16C42 16 50 21 56 32C50 43 42 48 32 48C22 48 14 43 8 32Z"/><circle cx="32" cy="32" r="8"/><circle cx="32" cy="32" r="2.5"/><path d="M12 56L22 46"/><path d="M52 56L42 46"/>',
    "fear-of-man": '<path d="M7 27C15 15 49 15 57 27C49 39 15 39 7 27Z"/><circle cx="32" cy="27" r="6.5"/><path d="M32 39V45"/><circle cx="32" cy="51" r="6"/>',
    "friendship-and-community": '<path d="M10 40C16 34 22 34 28 38L36 44C38 46 37 49 34 49H26"/><path d="M54 40C48 34 42 34 36 38"/><path d="M28 38L22 32"/><path d="M6 36L12 48"/><path d="M58 36L52 48"/><path d="M12 48L26 54H38L52 48"/><path d="M32 22C28 19 25 17 25 14A3.5 3.5 0 0 1 32 12A3.5 3.5 0 0 1 39 14C39 17 36 19 32 22Z"/>',
    "gratitude-and-joy": '<circle cx="32" cy="32" r="10"/><path d="M32 8V14"/><path d="M32 50V56"/><path d="M8 32H14"/><path d="M50 32H56"/><path d="M15 15L19 19"/><path d="M45 45L49 49"/><path d="M49 15L45 19"/><path d="M19 45L15 49"/><path d="M27 34C29 37 35 37 37 34"/>',
    "greed-and-materialism": '<ellipse cx="32" cy="19" rx="16" ry="6"/><path d="M16 19V28C16 31.3 23 34 32 34C41 34 48 31.3 48 28V19"/><path d="M16 28V37C16 40.3 23 43 32 43C41 43 48 40.3 48 37V28"/><path d="M16 37V46C16 49.3 23 52 32 52C41 52 48 49.3 48 46V37"/>',
    "grief-and-loss": '<path d="M32 7C32 7 16 24 16 37A16 16 0 0 0 48 37C48 24 32 7 32 7Z"/><path d="M24 39A8 8 0 0 0 31 47"/>',
    "hope": '<path d="M32 8V46"/><circle cx="32" cy="12" r="4"/><path d="M22 20H42"/><path d="M12 38C12 50 22 56 32 56C42 56 52 50 52 38"/><path d="M12 38L8 42"/><path d="M12 38L16 42"/><path d="M52 38L48 42"/><path d="M52 38L56 42"/>',
    "identity-and-self-worth": '<path d="M19 11H45L57 26L32 55L7 26Z"/><path d="M7 26H57"/><path d="M25 11L20 26L32 55L44 26L39 11"/>',
    "knowing-gods-will": '<circle cx="32" cy="32" r="24"/><path d="M32 8V14"/><path d="M32 50V56"/><path d="M8 32H14"/><path d="M50 32H56"/><path d="M38 26L32 44L26 38L44 20Z"/><path d="M26 38L38 26"/>',
    "loneliness": '<path d="M40 9A23 23 0 1 0 55 41A19 19 0 0 1 40 9Z"/><path d="M46 12V20"/><path d="M42 16H50"/><path d="M54 26V32"/><path d="M51 29H57"/>',
    "lust-and-sexual-sin": '<path d="M32 8C39 16 39 28 32 38C25 28 25 16 32 8Z"/><path d="M32 38C23 36 15 29 13 19C23 19 30 26 32 38Z"/><path d="M32 38C41 36 49 29 51 19C41 19 34 26 32 38Z"/><path d="M32 38V57"/><path d="M32 52C26 52 22 49 20 44"/>',
    "money-and-generosity": '<path d="M12 40C12 30 22 24 32 24C42 24 52 30 52 40"/><path d="M8 40H56"/><path d="M14 40C16 50 24 56 32 56C40 56 48 50 50 40"/><circle cx="32" cy="12" r="6"/><path d="M32 18V24"/><path d="M24 32C28 30 36 30 40 32"/>',
    "parenting": '<circle cx="24" cy="14" r="6"/><path d="M14 56V34C14 27 18 23 24 23C30 23 34 27 34 34V40"/><circle cx="44" cy="30" r="4.5"/><path d="M38 56V44C38 40 40 38 44 38C48 38 50 40 50 44V56"/><path d="M34 40L39 42"/><path d="M8 56H56"/>',
    "pride": '<circle cx="32" cy="23" r="17"/><circle cx="32" cy="23" r="12.5"/><path d="M32 40V50"/><path d="M26 50H38V57H26Z"/><path d="M24 19A9 9 0 0 1 30 14"/>',
    "shame-and-guilt": '<path d="M22 10L32 15L42 10L54 20L47 27L44 24V56H20V24L17 27L10 20Z"/><path d="M32 29V47"/><path d="M25.5 35H38.5"/>',
    "sharing-your-faith": '<circle cx="32" cy="32" r="22"/><path d="M10 32H54"/><path d="M32 10C25 17 22 24 22 32C22 40 25 47 32 54"/><path d="M32 10C39 17 42 24 42 32C42 40 39 47 32 54"/><path d="M32 4V10"/><path d="M28 7H36"/>',
    "sickness-and-healing": '<path d="M32 56C18 46 8 37 8 24A12 12 0 0 1 32 17A12 12 0 0 1 56 24C56 37 46 46 32 56Z"/><path d="M28 24H36V31H43V39H36V46H28V39H21V31H28Z"/>',
    "singleness-and-dating": '<circle cx="32" cy="16" r="7"/><path d="M20 56V36C20 29 25 25 32 25C39 25 44 29 44 36V56"/><path d="M50 22L54 18"/><path d="M52 28H57"/><path d="M14 22L10 18"/><path d="M12 28H7"/><path d="M32 40C29 38 27 36 27 34A2.5 2.5 0 0 1 32 33A2.5 2.5 0 0 1 37 34C37 36 35 38 32 40Z"/>',
    "suffering": '<path d="M32 6C34 17 47 22 47 37C47 47 40 56 32 56C24 56 17 47 17 37C17 29 23 25 25 17C28 21 30 20 32 6Z"/><path d="M32 56C26 56 24 50 27 45C29 42 32 39 32 36C34 40 39 42 39 48C39 52 36 56 32 56Z"/>',
    "temptation": '<path d="M32 22C26 16 14 20 14 34C14 46 22 56 28 56C30 56 31 55 32 55C33 55 34 56 36 56C42 56 50 46 50 34C50 20 38 16 32 22Z"/><path d="M32 22C32 16 34 12 38 9"/><path d="M38 9C42 7 47 9 48 14C43 16 40 14 38 9Z"/>',
    "the-tongue": '<path d="M10 14H54V40H30L18 52V40H10Z"/><path d="M32 33C26 29 22 26 22 22A5 5 0 0 1 32 20A5 5 0 0 1 42 22C42 26 38 29 32 33Z"/>',
    "unforgiveness-and-bitterness": '<circle cx="21" cy="21" r="10"/><circle cx="21" cy="21" r="3"/><path d="M28 28L54 54"/><path d="M43 43L49 37"/><path d="M49 49L54 44"/>',
    "waiting-and-uncertainty": '<path d="M20 8H44"/><path d="M20 56H44"/><path d="M23 8C23 22 41 22 41 32C41 42 23 42 23 56"/><path d="M41 8C41 22 23 22 23 32C23 42 41 42 41 56"/><path d="M28 50H36"/><path d="M32 46V50"/>',
    "work-rest-and-burnout": '<path d="M44 8A12 12 0 1 0 56 22A9 9 0 0 1 44 8Z"/><path d="M8 54H56"/><path d="M14 48L36 42"/><path d="M33 35L43 32L46 42L36 45Z"/>',
    "spiritual-dryness": '<path d="M32 8C37 15 41 21 41 27A9 9 0 0 1 23 27C23 21 27 15 32 8Z"/><path d="M10 48H54"/><path d="M20 48L23 53L20 57"/><path d="M34 48L31 54L35 58"/><path d="M46 48L49 53"/>',
    "perfectionism": '<path d="M16 11H48V57H16Z"/><path d="M26 7H38V15H26Z"/><path d="M21 25L24.5 28.5L30 22"/><path d="M34 25H43"/><path d="M21 37L24.5 40.5L30 34"/><path d="M34 37H43"/><circle cx="25" cy="49" r="3.5"/><path d="M34 49H43"/>',
    "church-hurt": '<path d="M32 4V13"/><path d="M27.5 8H36.5"/><path d="M10 30L32 14L54 30"/><path d="M15 26V56H49V26"/><path d="M33 26L28 35L35 41L30 49"/>',
    "honesty-and-integrity": '<path d="M32 12V54"/><path d="M22 54H42"/><path d="M14 18H50"/><circle cx="32" cy="9" r="2.5"/><path d="M14 18L7 34M14 18L21 34"/><path d="M5 34H23C22 41 6 41 5 34Z"/><path d="M50 18L43 34M50 18L57 34"/><path d="M41 34H59C58 41 42 41 41 34Z"/>',
    # ---- topical studies ----------------------------------------------------
    "angels-and-demons": '<path d="M32 8V44"/><path d="M24 40H40"/><path d="M32 44V53"/><circle cx="32" cy="56" r="2.5"/><path d="M29 19C22 13 12 13 6 19C12 21 16 25 18 31C21 27 25 25 29 25"/><path d="M35 19C42 13 52 13 58 19C52 21 48 25 46 31C43 27 39 25 35 25"/><path d="M11 19C15 20 18 22 20 26"/><path d="M53 19C49 20 46 22 44 26"/>',
    "armor-of-god": '<path d="M32 7L52 14V30C52 43 43.5 52 32 57C20.5 52 12 43 12 30V14Z"/><path d="M32 19V45"/><path d="M22.5 28.5H41.5"/>',
    "attributes-of-god": '<circle cx="32" cy="32" r="10"/><path d="M32 6V14"/><path d="M32 50V58"/><path d="M6 32H14"/><path d="M50 32H58"/><path d="M13.6 13.6L19.3 19.3"/><path d="M44.7 44.7L50.4 50.4"/><path d="M13.6 50.4L19.3 44.7"/><path d="M44.7 19.3L50.4 13.6"/>',
    "beatitudes": '<path d="M5 52L24 22L34 37L42 26L59 52Z"/><circle cx="48" cy="13" r="5"/><path d="M24 22L28 28L21 29"/>',
    "covenants": '<path d="M6 48A26 26 0 0 1 58 48"/><path d="M14 48A18 18 0 0 1 50 48"/><path d="M22 48A10 10 0 0 1 42 48"/><path d="M4 56H60"/>',
    "creation-and-the-fall": '<circle cx="32" cy="24" r="15"/><path d="M17 24H47"/><path d="M32 9C26 15 26 33 32 39"/><path d="M32 9C38 15 38 33 32 39"/><path d="M8 56H56"/><path d="M32 56V46"/><path d="M32 50C28 50 25 47 25 43C29 43 32 46 32 50Z"/><path d="M32 48C36 48 39 45 39 41C35 41 32 44 32 48Z"/>',
    "exodus-and-wilderness": '<path d="M6 56V24C10 20 14 28 18 24C20 22 22 23 24 24V56"/><path d="M58 56V24C54 20 50 28 46 24C44 22 42 23 40 24V56"/><path d="M29 56L30.5 40"/><path d="M35 56L33.5 40"/><path d="M32 6C35 10 36 13 34 16C33 18 31 18 30 16C28 13 30 10 32 6Z"/><path d="M32 19V31"/>',
    "feasts-of-israel": '<path d="M10 46C20 53 36 51 45 39C51 31 53 22 51 11"/><path d="M17 40C25 44 35 42 41 34C46 27 47 19 46 12"/><path d="M10 46L17 40"/><path d="M51 11L46 12"/><path d="M24 45L27 39"/><path d="M33 43L34 37"/><path d="M20 9A8 8 0 1 0 29 21A6.5 6.5 0 0 1 20 9Z"/><path d="M10 56H54"/>',
    "fruits-of-the-spirit": '<path d="M32 24V10"/><path d="M32 14C37 7 46 6 52 10C48 17 39 19 32 14Z"/><circle cx="22.5" cy="31" r="5"/><circle cx="32" cy="31" r="5"/><circle cx="41.5" cy="31" r="5"/><circle cx="27.25" cy="40" r="5"/><circle cx="36.75" cy="40" r="5"/><circle cx="32" cy="49" r="5"/>',
    "gifts-of-the-holy-spirit": '<path d="M10 26H54V35H10Z"/><path d="M14 35V56H50V35"/><path d="M32 26V56"/><path d="M32 26C26 14 15 18 21 26"/><path d="M32 26C38 14 49 18 43 26"/>',
    "heaven-and-the-last-things": '<path d="M18 56V31A14 14 0 0 1 46 31V56"/><path d="M26 56V37A6 6 0 0 1 38 37V56"/><path d="M10 56H54"/><path d="M32 11V5"/><path d="M19 17L15 13"/><path d="M45 17L49 13"/><path d="M13 29H7"/><path d="M51 29H57"/>',
    "holy-week": '<path d="M32 6V30"/><path d="M24 13H40"/><path d="M8 56H56"/><path d="M14 56V46A10 10 0 0 1 34 46V56"/><circle cx="45" cy="49" r="7"/>',
    "how-we-got-the-bible": '<path d="M14 10V54"/><path d="M50 10V54"/><path d="M10 10H18"/><path d="M10 54H18"/><path d="M46 10H54"/><path d="M46 54H54"/><path d="M14 15H50"/><path d="M14 49H50"/><path d="M21 24H43"/><path d="M21 30H43"/><path d="M21 36H43"/><path d="M21 42H35"/>',
    "i-am-statements": '<path d="M38 58V24C38 15 32 9 24 9C16 9 11 15 11 21"/><path d="M30 58H46"/><path d="M11 21L16 25"/>',
    "judges-of-israel": '<path d="M32 8V54"/><path d="M20 54H44"/><path d="M12 18H52"/><path d="M12 18L5 36H19Z"/><path d="M52 18L45 36H59Z"/><path d="M5 36A7 5 0 0 0 19 36"/><path d="M45 36A7 5 0 0 0 59 36"/><circle cx="32" cy="12" r="3"/>',
    "kingdom-of-god": '<path d="M12 30L18 14L26 24L32 10L38 24L46 14L52 30Z"/><path d="M12 30H52V36H12Z"/><path d="M32 58V42"/><path d="M32 51C27 51 24 48 23 43C28 43 31 46 32 51Z"/><path d="M32 47C37 47 40 44 41 39C36 39 33 42 32 47Z"/>',
    "kings-of-israel": '<path d="M10 44L6 21L21 31L32 12L43 31L58 21L54 44Z"/><path d="M10 52H54"/>',
    "leaders-of-the-early-church": '<path d="M32 8V42"/><path d="M32 12L47 36H32"/><path d="M32 17L21 36H32"/><path d="M10 42H54L48 50H16Z"/><path d="M8 57C12 54 16 54 20 57C24 60 28 60 32 57C36 54 40 54 44 57C48 60 52 60 56 57"/>',
    "life-of-jesus": '<path d="M32 6L35 15L44 15L37 21L40 30L32 24L24 30L27 21L20 15L29 15Z"/><path d="M14 58V44L32 34L50 44V58"/><path d="M8 58H56"/><path d="M27 58V48H37V58"/>',
    "men-of-the-bible": '<circle cx="32" cy="20" r="10"/><path d="M12 56C12 43 20 36 32 36C44 36 52 43 52 56"/><path d="M26 25C28 29 36 29 38 25"/>',
    "miracles-of-jesus": '<path d="M7 32C16 18 34 17 44 27L58 18V46L44 37C34 47 16 46 7 32Z"/><circle cx="20" cy="30" r="2" fill="currentColor" stroke="none"/><path d="M30 25C32 30 32 34 30 39"/>',
    "names-of-god": '<path d="M20 12H48V45A9 9 0 0 1 39 54H15A9 9 0 0 0 20 45Z"/><path d="M15 54A9 9 0 0 1 6 45V41H20"/><path d="M27 22H41"/><path d="M27 30H41"/><path d="M27 38H35"/>',
    "names-of-jesus": '<path d="M14 28L18 12L26 20L32 8L38 20L46 12L50 28Z"/><path d="M14 28H50"/><circle cx="32" cy="8" r="1.5"/><path d="M12 36H52V56H12Z"/><path d="M19 43H45"/><path d="M19 49H37"/>',
    "parables-of-jesus": _wheat(),
    "prayers-in-the-bible": '<path d="M12 36H52C52 47 43 54 32 54C21 54 12 47 12 36Z"/><path d="M24 56H40"/><path d="M24 29C20 25 28 21 24 15"/><path d="M32 29C28 25 36 21 32 12"/><path d="M40 29C36 25 44 21 40 15"/>',
    "promises-of-god": '<path d="M32 7L38.5 23.5L56 25L42.5 36.5L46.5 54L32 44.5L17.5 54L21.5 36.5L8 25L25.5 23.5Z"/>',
    "prophecy-and-fulfillment": '<circle cx="28" cy="36" r="22"/><circle cx="28" cy="36" r="14"/><circle cx="28" cy="36" r="6"/><path d="M28 36L55 9"/><path d="M55 9H46"/><path d="M55 9V18"/>',
    "sermon-on-the-mount": '<path d="M32 6C29 10 29 14 32 18C35 14 35 10 32 6Z"/><path d="M18 26C18 21 46 21 46 26C46 31 39 34 32 34C25 34 18 31 18 26Z"/><path d="M46 25L54 21"/><path d="M32 34V50"/><path d="M26 50H38"/><path d="M20 56H44"/>',
    "spiritual-disciplines": '<path d="M32 56V32"/><path d="M32 38C23 38 17 32 17 24C26 24 32 29 32 38Z"/><path d="M32 30C41 30 47 24 47 16C38 16 32 21 32 30Z"/><path d="M14 56H50"/>',
    "tabernacle-and-temple": '<path d="M6 54H58"/><path d="M10 54V40H22"/><path d="M42 40H54V54"/><path d="M22 54V31L32 24L42 31V54"/><path d="M29 54V44H35V54"/><path d="M27 17C24 17 24 12 28 12C29 8 35 8 36 12C40 12 40 17 37 17Z"/>',
    "ten-commandments": '<path d="M8 56V22A11 11 0 0 1 30 22V56Z"/><path d="M34 56V22A11 11 0 0 1 56 22V56Z"/><path d="M14 28H24"/><path d="M14 36H24"/><path d="M14 44H24"/><path d="M40 28H50"/><path d="M40 36H50"/><path d="M40 44H50"/>',
    "the-12-apostles": _ring(12, 32, 32, 22, 3.6) + '<path d="M32 21V43"/><path d="M24 28H40"/>',
    "the-church": '<path d="M32 4V13"/><path d="M28 8H36"/><path d="M22 26L32 13L42 26"/><path d="M14 56V34L32 22L50 34V56"/><path d="M27 56V45A5 5 0 0 1 37 45V56"/><path d="M8 56H56"/><path d="M20 40H24V46H20Z"/><path d="M40 40H44V46H40Z"/>',
    "the-gospel": '<path d="M32 8V56"/><path d="M19 22H45"/><path d="M22 12L17 7"/><path d="M42 12L47 7"/><path d="M12 30L6 28"/><path d="M52 30L58 28"/>',
    "the-holy-spirit": '<path d="M32 20C28 26 28 34 32 39C36 34 36 26 32 20Z"/><path d="M31 27C24 19 15 16 8 18C13 25 21 30 31 32"/><path d="M33 27C40 19 49 16 56 18C51 25 43 30 33 32"/><path d="M32 20L27 11"/><path d="M32 20V9"/><path d="M32 20L37 11"/><circle cx="32" cy="44" r="4.5"/><path d="M23 56L26 51"/><path d="M32 58V52"/><path d="M41 56L38 51"/>',
    "the-patriarchs": '<path d="M8 54L26 22L44 54Z"/><path d="M26 22V54"/><path d="M20 54L26 40L32 54"/><path d="M4 54H60"/><path d="M48 10L49.5 14.5L54 16L49.5 17.5L48 22L46.5 17.5L42 16L46.5 14.5Z"/><circle cx="56" cy="30" r="1.5"/><circle cx="40" cy="8" r="1.5"/><circle cx="58" cy="6" r="1.2"/>',
    "the-prophets": '<path d="M32 6C35 12 41 16 41 23C41 28 37 31 32 31C27 31 23 28 23 23C23 18 26 16 27 12C29 15 30 14 32 6Z"/><path d="M32 31C29.5 31 28.5 28.5 29.5 26C30.5 24 32 22.5 32 20.5C34 23 35.5 24.5 35.5 27C35.5 29.5 34 31 32 31Z"/><ellipse cx="13" cy="46" rx="4" ry="9"/><ellipse cx="51" cy="46" rx="4" ry="9"/><path d="M13 37H51"/><path d="M13 55H51"/><path d="M22 43H42"/><path d="M22 49H38"/>',
    "the-trinity": '<circle cx="32" cy="24" r="13"/><circle cx="22.5" cy="40" r="13"/><circle cx="41.5" cy="40" r="13"/>',
    "marriage-and-family": '<circle cx="25" cy="36" r="13"/><circle cx="39" cy="36" r="13"/><path d="M32 9L36.5 14.500L32 20L27.5 14.500Z"/>',
    "types-of-christ": '<path d="M20 57V16"/><path d="M44 57V16"/><path d="M13 16H51"/><path d="M13 57H51"/><circle cx="26" cy="16" r="2.2" fill="currentColor" stroke="none"/><circle cx="32" cy="16" r="2.2" fill="currentColor" stroke="none"/><circle cx="38" cy="16" r="2.2" fill="currentColor" stroke="none"/><circle cx="20" cy="30" r="2.2" fill="currentColor" stroke="none"/><circle cx="20" cy="42" r="2.2" fill="currentColor" stroke="none"/><circle cx="44" cy="30" r="2.2" fill="currentColor" stroke="none"/><circle cx="44" cy="42" r="2.2" fill="currentColor" stroke="none"/>',
    "women-of-the-bible": '<circle cx="32" cy="15" r="8"/><path d="M24 17C21 24 21 31 25 35"/><path d="M40 17C43 24 43 31 39 35"/><path d="M32 25L22 35L10 57H54L42 35Z"/>',
    "words-of-salvation": '<path d="M32 6V34"/><path d="M22 15H42"/><rect x="6" y="40" width="22" height="12" rx="6"/><rect x="36" y="40" width="22" height="12" rx="6"/><path d="M31 38L28 34"/><path d="M33 38L36 34"/>',
    "worship": '<path d="M20 12C13 24 15 40 24 50H40C49 40 51 24 44 12"/><path d="M20 16H44"/><path d="M28 16V50"/><path d="M32 16V50"/><path d="M36 16V50"/><path d="M22 56H42"/><path d="M32 50V56"/>',
    "the-book-of-revelation": '<path d="M14 46L10 26L22 35L32 20L42 35L54 26L50 46Z"/><path d="M14 54H50"/><circle cx="8" cy="15" r="1.6"/><circle cx="16" cy="10" r="1.6"/><circle cx="24" cy="7" r="1.6"/><circle cx="32" cy="6" r="1.6"/><circle cx="40" cy="7" r="1.6"/><circle cx="48" cy="10" r="1.6"/><circle cx="56" cy="15" r="1.6"/>',
    "samuel-saul-and-david": '<path d="M14 40L18 20L26 30L32 16L38 30L46 20L50 40Z"/><path d="M14 46H50"/><path d="M8 56H56"/><circle cx="32" cy="9" r="3"/>',
    "the-wisdom-books": '<path d="M8 42H46C46 49 38 54 27 54S8 49 8 42Z"/><path d="M46 42L56 36"/><path d="M8 44C3 43 3 36 9 37"/><path d="M57 32C53 28 55 23 58 18C61 23 62 28 57 32Z"/><path d="M27 42V36"/><path d="M14 30L18 34"/><path d="M40 30L36 34"/><path d="M27 26V31"/>',
    "joshua-and-the-promised-land": '<path d="M4 48C11 43 17 53 24 48S37 43 44 48 53 53 60 48"/><path d="M4 57C11 52 17 62 24 57S37 52 44 57 53 62 60 57"/><circle cx="22" cy="34" r="7"/><circle cx="38" cy="34" r="7"/><circle cx="30" cy="20" r="7"/><circle cx="52" cy="14" r="4"/><path d="M52 4V6"/><path d="M60 14H62"/><path d="M44 14H42"/>',
    "return-from-exile": '<path d="M8 56H56"/><path d="M12 56V30H52V56"/><path d="M12 30V24H20V30"/><path d="M28 30V24H36V30"/><path d="M44 30V24H52V30"/><path d="M26 56V46A6 6 0 0 1 38 46V56"/><path d="M32 6V18"/><path d="M26 12L32 6L38 12"/>',
    "the-book-of-acts": '<path d="M10 42H54L47 54H17Z"/><path d="M32 8V42"/><path d="M32 12L50 36H32"/><path d="M32 16L18 36H32"/><path d="M6 60C10 57 14 57 18 60C22 63 26 63 30 60C34 57 38 57 42 60C46 63 50 63 54 60"/>',
    "the-letters-of-paul": '<path d="M10 14H42V54H10Z"/><path d="M16 24H36"/><path d="M16 32H36"/><path d="M16 40H30"/><path d="M58 6C48 10 40 22 36 36"/><path d="M58 6C56 18 48 28 38 32"/><path d="M36 36L33 44"/>',
    "heroes-of-faith": '<path d="M32 6C25 14 23 20 27 26C29 29 35 29 37 26C41 20 39 14 32 6Z"/><path d="M32 16C30 19 29 21 31 24"/><path d="M22 30H42L38 38H26Z"/><path d="M29 38V58H35V38"/><circle cx="10" cy="14" r="1.6"/><circle cx="54" cy="14" r="1.6"/><circle cx="8" cy="30" r="1.6"/><circle cx="56" cy="30" r="1.6"/><circle cx="12" cy="46" r="1.6"/><circle cx="52" cy="46" r="1.6"/>',
    "advent-and-the-incarnation": '<path d="M32 4L34.4 11.2H42L35.8 15.6L38.2 22.8L32 18.4L25.8 22.8L28.2 15.6L22 11.2H29.6Z"/><path d="M32 26V32"/><path d="M12 36H52L48 46H16Z"/><path d="M16 46L10 58"/><path d="M48 46L54 58"/><path d="M20 46L27 58"/><path d="M44 46L37 58"/>',
    "law-and-grace": '<path d="M8 56V20A8 8 0 0 1 24 20V56"/><path d="M24 56V20A8 8 0 0 1 40 20V56"/><path d="M12 30H20"/><path d="M12 38H20"/><path d="M28 30H36"/><path d="M28 38H36"/><path d="M50 10V56"/><path d="M43 22H57"/><path d="M4 56H60"/>',
    "holiness-and-sanctification": '<path d="M32 6C40 18 46 24 46 36A14 14 0 0 1 18 36C18 28 24 24 26 16C30 24 32 26 34 28C36 22 34 14 32 6Z"/><path d="M10 58H54"/><path d="M16 50H48"/>',
    "assurance-of-salvation": '<circle cx="32" cy="10" r="5"/><path d="M32 15V56"/><path d="M22 24H42"/><path d="M10 40C12 50 22 56 32 56C42 56 52 50 54 40"/><path d="M10 40L6 46"/><path d="M10 40L16 44"/><path d="M54 40L58 46"/><path d="M54 40L48 44"/>',
    "caring-for-aging-parents": '<path d="M20 56V40C20 34 24 30 30 30H34C40 30 44 34 44 40V56"/><circle cx="32" cy="18" r="8"/><path d="M8 36C12 30 18 30 20 36"/><path d="M44 36C46 30 52 30 56 36"/><path d="M10 56H54"/>',
    "infertility-and-pregnancy-loss": '<path d="M32 54C16 44 10 35 10 26A11 11 0 0 1 32 21A11 11 0 0 1 54 26C54 35 48 44 32 54Z"/><path d="M32 30V44"/><path d="M26 37H38"/><path d="M46 8L47.2 11.8L51 13L47.2 14.2L46 18L44.8 14.2L41 13L44.8 11.8Z"/>',
    "job-loss-and-career-change": '<rect x="10" y="22" width="44" height="30" rx="4"/><path d="M24 22V16A4 4 0 0 1 28 12H36A4 4 0 0 1 40 16V22"/><path d="M10 34H54"/><path d="M32 58V46"/><path d="M27 51L32 46L37 51"/>',
    "technology-and-social-media": '<rect x="18" y="6" width="28" height="52" rx="5"/><path d="M28 12H36"/><circle cx="32" cy="51" r="2"/><path d="M25 24L32 31L25 38"/><path d="M34 38H40"/>',
    "church-history": '<path d="M32 4V14"/><path d="M28 8H36"/><path d="M20 30L32 16L44 30"/><path d="M22 28V46H42V28"/><path d="M29 46V38A3 3 0 0 1 35 38V46"/><path d="M8 50H56A4 4 0 0 1 56 58H8A4 4 0 0 1 8 50Z"/><path d="M12 54H52"/>',
    "heroes-of-church-history": '<path d="M26 30H38L35 58H29Z"/><path d="M24 30H40"/><path d="M32 26C24 20 26 12 32 4C38 12 40 20 32 26Z"/><path d="M32 22C29 19 30 15 32 12"/><path d="M14 16L18 18"/><path d="M50 16L46 18"/><path d="M10 28H15"/><path d="M49 28H54"/>',
    "denominations": '<path d="M32 58V30"/><path d="M32 42C24 40 18 34 14 26"/><path d="M32 42C40 40 46 34 50 26"/><path d="M32 30C28 24 26 16 28 9"/><path d="M32 30C36 24 38 16 36 9"/><circle cx="13" cy="22" r="3.5"/><circle cx="51" cy="22" r="3.5"/><circle cx="28" cy="6" r="2.5"/><circle cx="36" cy="6" r="2.5"/><path d="M22 58H42"/>',
    "the-crusades": '<path d="M32 6L52 13V30C52 43 43 52 32 58C21 52 12 43 12 30V13Z"/><path d="M32 18V44"/><path d="M23 28H41"/>',
    "baptism-and-the-lords-supper": '<path d="M32 6C24 16 20 21 20 27A12 12 0 0 0 44 27C44 21 40 16 32 6Z"/><path d="M8 44C14 40 20 40 26 44C32 48 38 48 44 44C48 41 53 41 56 44"/><path d="M8 54C14 50 20 50 26 54C32 58 38 58 44 54C48 51 53 51 56 54"/><path d="M32 18V32"/><path d="M27 23H37"/>',
    "reasons-to-believe": '<circle cx="26" cy="26" r="18"/><path d="M39 39L56 56"/><path d="M26 15V37"/><path d="M18 22H34"/>',
    "divorce-and-separation": '<path d="M32 56C14 42 8 34 8 24A12 12 0 0 1 30 16L34 24L27 32L35 40Z"/><path d="M38 14A12 12 0 0 1 56 24C56 33 51 40 40 50"/>',
    "study-path-2027": '<path d="M10 14H54V56H10Z"/><path d="M10 24H54"/><path d="M20 8V18"/><path d="M44 8V18"/><path d="M32 30V50"/><path d="M24 37H40"/>',
    "seven-sayings-from-the-cross": '<path d="M32 16V58"/><path d="M23 26H41"/><path d="M18 58H46"/><circle cx="8.0" cy="32.0" r="1.6"/><circle cx="11.2" cy="20.0" r="1.6"/><circle cx="20.0" cy="11.2" r="1.6"/><circle cx="32.0" cy="8.0" r="1.6"/><circle cx="44.0" cy="11.2" r="1.6"/><circle cx="52.8" cy="20.0" r="1.6"/><circle cx="56.0" cy="32.0" r="1.6"/>',
    "encounters-with-jesus": '<circle cx="22" cy="18" r="6"/><path d="M10 50V40A12 12 0 0 1 34 40V50"/><circle cx="44" cy="23" r="5"/><path d="M34 50V44A10 10 0 0 1 54 44V50"/><path d="M8 56H56"/>',
    "hard-sayings-of-jesus": '<path d="M8 14L16 8"/><path d="M12 11L34 40"/><path d="M22 25L54 31"/><path d="M34 40L46 48H30Z"/><path d="M6 54H58"/><path d="M36 59H58"/>',
    "the-apostles-creed": '<path d="M20 18V50"/><path d="M44 18V50"/><path d="M20 18A4 4 0 0 1 24 10H48A4 4 0 0 1 48 18H44"/><path d="M44 50A4 4 0 0 1 40 58H16A4 4 0 0 1 16 50H20"/><path d="M32 20V40"/><path d="M26 26H38"/><path d="M26 46H38"/>',
}

# Banner emblems for the home page and its three section heroes (same marks
# as the app's tab bar, so the sections read the same everywhere).
SECTION = {
    "home": '<path d="M32 27C26 22 16 22 9 25V50C16 47 26 47 32 52C38 47 48 47 55 50V25C48 22 38 22 32 27Z"/><path d="M32 27V52"/><path d="M32 8V17"/><path d="M19 11L23 18"/><path d="M45 11L41 18"/>',
    "bible": '<path d="M13 13A5 5 0 0 1 18 8H51V56H18A5 5 0 0 1 13 51Z"/><path d="M32 17V36"/><path d="M24 25H40"/><path d="M13 51A5 5 0 0 1 18 46H51"/>',
    "topical": '<path d="M32 8A15 15 0 0 0 23 35C25 37 26 39 26 42H38C38 39 39 37 41 35A15 15 0 0 0 32 8Z"/><path d="M26 47H38"/><path d="M28 53H36"/>',
    "life": '<path d="M32 54C14 42 8 33 8 24A12 12 0 0 1 32 18A12 12 0 0 1 56 24C56 33 50 42 32 54Z"/>',
}


def svg(inner):
    return f'<svg viewBox="0 0 64 64" aria-hidden="true">{inner}</svg>'


def emblem_html(inner):
    return f'<div class="hero-emblem" aria-hidden="true">{svg(inner)}</div>'
