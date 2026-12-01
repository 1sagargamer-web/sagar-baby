"""Devanagari -> Roman Hinglish for captions ("dekho bhai, ye hack hai").

Whisper writes Hindi speech in Devanagari (English words it recognises stay Latin). Captions must be Roman Hinglish,
so every word goes through `to_roman(word)`: first the per-video overrides, then a dictionary of very common
Hinglish spellings, then a rule-based transliteration with schwa deletion. Latin words pass through unchanged.

    python3 scripts/hinglish.py "तो गाइस मैं देखता हूँ" [overrides.json]      # quick test
    from hinglish import to_roman, caption_text

Per-video fixes (names, odd words): a JSON dict {"देवनागरी": "roman"} next to the project, passed as `overrides`.
"""
import json
import re
import sys
import unicodedata

CONS = {"क": "k", "ख": "kh", "ग": "g", "घ": "gh", "ङ": "n", "च": "ch", "छ": "chh", "ज": "j", "झ": "jh", "ञ": "n",
        "ट": "t", "ठ": "th", "ड": "d", "ढ": "dh", "ण": "n", "त": "t", "थ": "th", "द": "d", "ध": "dh", "न": "n",
        "प": "p", "फ": "ph", "ब": "b", "भ": "bh", "म": "m", "य": "y", "र": "r", "ल": "l", "व": "v", "श": "sh",
        "ष": "sh", "स": "s", "ह": "h", "ळ": "l",
        "क़": "k", "ख़": "kh", "ग़": "g", "ज़": "z", "ड़": "d", "ढ़": "dh", "फ़": "f"}
INDEP = {"अ": "a", "आ": "aa", "इ": "i", "ई": "ee", "उ": "u", "ऊ": "oo", "ऋ": "ri", "ए": "e", "ऐ": "ai", "ओ": "o",
         "औ": "au", "ऑ": "o", "ऍ": "e"}
MATRA = {"ा": "aa", "ि": "i", "ी": "ee", "ु": "u", "ू": "oo", "ृ": "ri", "े": "e", "ै": "ai", "ो": "o", "ौ": "au",
         "ॉ": "o", "ॅ": "e"}
HALANT, NUKTA, ANUSVARA, CHANDRA, VISARGA = "्", "़", "ं", "ँ", "ः"

COMMON = {
    "है": "hai", "हैं": "hain", "हूँ": "hoon", "हूं": "hoon", "हो": "ho", "था": "tha", "थी": "thi", "थे": "the",
    "मैं": "main", "में": "mein", "मैंने": "maine", "मेरा": "mera", "मेरी": "meri", "मेरे": "mere", "मुझे": "mujhe",
    "मेरो": "mere", "तुम": "tum", "तुम्हारा": "tumhara", "तू": "tu", "तुझे": "tujhe", "हम": "hum", "हमारी": "hamari",
    "हमारा": "hamara", "हमें": "humein", "आप": "aap", "आपको": "aapko", "आपका": "aapka", "आपकी": "aapki",
    "आपके": "aapke", "ये": "ye", "यह": "yeh", "वो": "wo", "वह": "woh", "इस": "is", "उस": "us", "इसे": "ise",
    "उसे": "use", "इसका": "iska", "इसकी": "iski", "इसके": "iske", "उसका": "uska", "उसकी": "uski", "उसके": "uske",
    "इसमें": "isme", "इसको": "isko", "उसको": "usko", "इन": "in", "उन": "un", "को": "ko", "से": "se", "का": "ka",
    "की": "ki", "के": "ke", "पर": "par", "पे": "pe", "ने": "ne", "भी": "bhi", "ही": "hi", "तो": "to", "ना": "na",
    "नहीं": "nahi", "नही": "nahi", "न": "na", "और": "aur", "या": "ya", "कि": "ki", "जो": "jo", "जब": "jab",
    "तब": "tab", "अब": "ab", "फिर": "phir", "क्या": "kya", "क्यों": "kyun", "कैसे": "kaise", "कैसा": "kaisa",
    "कौन": "kaun", "कहाँ": "kahan", "कहां": "kahan", "यहाँ": "yahan", "यहां": "yahan", "वहाँ": "wahan",
    "वहां": "wahan", "कुछ": "kuch", "सब": "sab", "सारा": "sara", "बहुत": "bahut", "ज़्यादा": "zyada",
    "ज्यादा": "zyada", "थोड़ा": "thoda", "थोड़ी": "thodi", "बस": "bas", "सिर्फ": "sirf", "सिर्फ़": "sirf",
    "भाई": "bhai", "यार": "yaar", "गाइस": "guys", "गाईस": "guys", "दोस्तों": "doston", "लोग": "log",
    "लोगों": "logon", "बंदे": "bande", "बंदा": "banda", "बंदों": "bando", "अच्छा": "accha", "अच्छे": "acche",
    "अच्छी": "acchi", "ठीक": "theek", "सही": "sahi", "गलत": "galat", "देखो": "dekho", "देख": "dekh",
    "देखते": "dekhte", "देखना": "dekhna", "देखा": "dekha", "देखता": "dekhta", "देखिए": "dekhiye", "चलो": "chalo",
    "चलता": "chalta", "चल": "chal", "चलते": "chalte", "कर": "kar", "करो": "karo", "करना": "karna", "करते": "karte",
    "करूंगा": "karunga", "करूँगा": "karunga", "करता": "karta", "कर्ता": "karta", "किया": "kiya", "करके": "karke",
    "कर्के": "karke", "होगा": "hoga", "होगी": "hogi", "होता": "hota", "होती": "hoti", "होते": "hote", "हुआ": "hua",
    "हुई": "hui", "हुए": "hue", "गया": "gaya", "गई": "gayi", "गए": "gaye", "गये": "gaye", "जाओगे": "jaoge",
    "जा": "ja", "जाता": "jata", "जाते": "jate", "जाएगा": "jayega", "जाएगी": "jayegi", "आया": "aaya", "आ": "aa",
    "आई": "aayi", "आए": "aaye", "आता": "aata", "आते": "aate", "आएगा": "aayega", "लगा": "laga", "लग": "lag",
    "लगता": "lagta", "लगाया": "lagaya", "मिला": "mila", "मिलता": "milta", "मिल": "mil", "बोल": "bol",
    "बोला": "bola", "बोलता": "bolta", "बता": "bata", "बताता": "batata", "बताऊंगा": "bataunga", "समझ": "samajh",
    "समझे": "samjhe", "समझ्": "samajh", "पता": "pata", "चाहिए": "chahiye", "पड़ेगा": "padega", "पड़ता": "padta",
    "रहा": "raha", "रही": "rahi", "रहे": "rahe", "रहता": "rehta", "रहती": "rehti", "वाला": "wala", "वाली": "wali",
    "वाले": "wale", "वाय": "wai", "एक": "ek", "दो": "do", "तीन": "teen", "चार": "char", "पांच": "paanch",
    "पाँच": "paanch", "सौ": "sau", "हजार": "hazaar", "बार": "baar", "पहले": "pehle", "पहला": "pehla",
    "आखिर": "aakhir", "आखिरी": "aakhri", "अगर": "agar", "लेकिन": "lekin", "मगर": "magar", "बट": "but",
    "बाद": "baad", "साथ": "saath", "अंदर": "andar", "बाहर": "bahar", "ऊपर": "upar", "नीचे": "neeche",
    "सामने": "saamne", "पीछे": "peeche", "आगे": "aage", "बीच": "beech", "जल्दी": "jaldi", "पूरा": "poora",
    "पूरी": "poori", "बिल्कुल": "bilkul", "बिलकुल": "bilkul", "सच": "sach", "सच्ची": "sachchi", "झूठ": "jhooth",
    "भगवान": "bhagwan", "अरे": "are", "अरे": "arre", "ओए": "oye", "हां": "haan", "हाँ": "haan", "ओके": "okay",
    "ओ": "o", "अच्छा": "accha", "वाह": "wah", "कमाल": "kamaal", "मजा": "maza", "मज़ा": "maza", "डर": "dar",
    "खतरनाक": "khatarnak", "खतम": "khatam", "ख़तम": "khatam", "खत्म": "khatam", "मार": "maar", "मारा": "maara",
    "मरा": "mara", "मर": "mar", "मारूंगा": "maarunga", "मारेंगे": "maarenge", "मर्": "mar",
    # gaming / English words written in Devanagari
    "पैनल": "panel", "यूज": "use", "यूज़": "use", "लिए": "liye", "ओटो": "auto", "लाइन": "line", "एडशॉट": "headshot", "पेनल": "panel", "हैक": "hack", "हैक्स": "hacks", "चीट": "cheat", "आईडी": "ID", "आइडी": "ID",
    "आई": "aayi", "बैन": "ban", "बैंड": "ban", "मैच": "match", "मैचेस": "matches", "मैचस": "matches", "गेम": "game",
    "गेमप्ले": "gameplay", "फ्री": "free", "फ्रीफायर": "Free Fire", "फायर": "fire", "फ़ायर": "fire", "लेवल": "level",
    "रैंक": "rank", "रैंकिंग": "ranking", "टूर्नामेंट": "tournament", "कस्टम": "custom", "क्लैश": "clash",
    "स्क्वाड": "squad", "क्लेस": "clash", "स्क्वेड": "squad", "विन": "win", "विनिंग": "winning", "लॉस्ट": "lost",
    "किल": "kill", "किल्स": "kills", "हेडशॉट": "headshot", "हेड": "head", "शॉट": "shot", "एम": "aim", "एमबॉट": "aimbot",
    "एंड": "end", "स्टार्ट": "start", "ऑन": "on", "ऑफ": "off", "ओपन": "open", "क्लिक": "click", "फीचर": "feature",
    "फीचर्स": "features", "लोकेशन": "location", "फाइनली": "finally", "बेसिकली": "basically", "लिटरली": "literally",
    "प्रॉब्लम": "problem", "सेफ": "safe", "रिस्क": "risk", "वीडियो": "video", "चैनल": "channel", "सब्सक्राइब": "subscribe",
    "लाइक": "like", "कमेंट": "comment", "शेयर": "share", "लिंक": "link", "डिस्क्रिप्शन": "description",
    "टेलीग्राम": "telegram", "डिस्कॉर्ड": "discord", "प्राइस": "price", "पैसे": "paise", "रुपये": "rupaye",
    "रुपए": "rupaye", "अकाउंट": "account", "पासवर्ड": "password", "लॉगिन": "login", "लॉग": "log", "इन": "in",
    "इंजेक्ट": "inject", "ट्रेनिंग": "training", "ग्राउंड": "ground", "सर्किल": "circle", "रेडी": "ready",
    "राउंड": "round", "टीम": "team", "मेट": "mate", "टाइम": "time", "नाइस": "nice", "टॉप": "top", "प्रो": "pro",
    "नूब": "noob", "सेटअप": "setup", "कम्प्लीट": "complete", "कम्प्रीट": "complete", "एक्सपेरिमेंट": "experiment",
    "एक्सपीरियंस": "experience", "इंटरफेस": "interface", "रिपोर्ट": "report", "गरेना": "Garena", "गरीना": "Garena",
    "गैरेना": "Garena", "ग्रेनेड": "grenade", "ग्रेनेड्स": "grenades", "स्पीड": "speed", "फास्ट": "fast",
    "रिलोड": "reload", "ऑटो": "auto", "अनलिमिटेड": "unlimited", "एमो": "ammo", "पिंग": "ping", "ओके": "okay",
    "अल्राइट": "alright", "सो": "so", "वेरी": "very", "ट्राई": "try", "टेस्ट": "test", "रिजल्ट": "result",
    "अलर्ट": "alert", "वार्निंग": "warning", "सर्वाइव": "survive", "डिटेक्ट": "detect", "डिपेंड": "depend",
    "चांस": "chance", "चांसेस": "chances", "मैक्सिमम": "maximum", "पेड": "paid", "इंक्रीज": "increase",
    "खतरा": "khatra", "सर्वर": "server", "फोन": "phone", "मोबाइल": "mobile", "पीसी": "PC", "ग्लिच": "glitch",
    "बॉडी": "body", "कंट्रोल": "control", "चेंज": "change", "मूव": "move", "लैग": "lag", "सीन": "scene",
    "कनेक्ट": "connect", "डैमेज": "damage", "सेकंड": "second", "सेकेंड": "second", "रिकॉर्डिंग": "recording",
    "रिकोर्डिंग": "recording", "इश्यू": "issue", "फॉरवर्ड": "forward", "फोरवर्ड": "forward", "बुलेट": "bullet",
    "काफी": "kaafi", "फटाफट": "fatafat", "फिलहाल": "filhaal", "फिलाल": "filhaal", "धीरे": "dheere", "मुश्किल": "mushkil",
    "मस्त": "mast", "मतलब": "matlab", "सबको": "sabko", "सबका": "sabka", "कितने": "kitne", "कितना": "kitna",
    "कितनी": "kitni", "जितने": "jitne", "इतना": "itna", "इतने": "itne", "इतनी": "itni", "उतना": "utna", "ऐसा": "aisa",
    "ऐसे": "aise", "वैसे": "waise", "जैसे": "jaise", "जैसा": "jaisa", "तभी": "tabhi", "अभी": "abhi", "कभी": "kabhi",
    "कहीं": "kahin", "कोई": "koi", "किसी": "kisi", "किस": "kis", "सबसे": "sabse", "टीमेट": "teammate",
    "रिवाइव": "revive", "रिवाइब": "revive", "नेट": "net", "हीट": "heat", "फील": "feel", "फुल": "full", "एचपी": "HP",
    "हेल्थ": "health", "गन": "gun", "गोली": "goli", "बंदूक": "bandook", "शॉटगन": "shotgun", "स्नाइपर": "sniper",
    "आर्मर": "armor", "हेलमेट": "helmet", "वेपन": "weapon", "वेपन्स": "weapons", "लूट": "loot", "ड्रॉप": "drop",
    "जोन": "zone", "ज़ोन": "zone", "प्लेयर": "player", "प्लेयर्स": "players", "बैकग्राउंड": "background",
    "म्यूजिक": "music", "थंबनेल": "thumbnail", "फॉलो": "follow", "नोटिफिकेशन": "notification", "बेल": "bell",
    "आइकन": "icon", "बटन": "button", "सेटिंग": "setting", "सेटिंग्स": "settings", "मेन": "main", "लेवल्स": "levels",
    "रैंक्ड": "ranked", "डिटेक्शन": "detection", "सस्पेंड": "suspend", "सस्पेंशन": "suspension",
    "ब्लैकलिस्ट": "blacklist", "ब्लैक": "black", "लिस्ट": "list", "प्रमोट": "promote", "प्रमोशन": "promotion",
    "अवेयरनेस": "awareness", "सावधान": "saavdhaan", "धोखा": "dhokha", "चोरी": "chori", "फ्रॉड": "fraud",
    "स्कैम": "scam", "वायरस": "virus", "सेफ्टी": "safety",
}
_COMMON = {unicodedata.normalize("NFC", k): v for k, v in COMMON.items()}


def _tokens(word):
    """Split a Devanagari word into [consonant_roman or None, explicit_vowel or None, kind] tokens."""
    word = unicodedata.normalize("NFC", word)
    toks, i = [], 0
    while i < len(word):
        ch = word[i]
        nxt = word[i + 1] if i + 1 < len(word) else ""
        if ch in CONS or (nxt == NUKTA and ch + NUKTA in CONS):
            key = ch + NUKTA if nxt == NUKTA and ch + NUKTA in CONS else ch
            i += 2 if key != ch else 1
            if i < len(word) and word[i] == HALANT:
                toks.append({"c": CONS[key], "v": "", "halant": True})
                i += 1
            elif i < len(word) and word[i] in MATRA:
                toks.append({"c": CONS[key], "v": MATRA[word[i]], "halant": False})
                i += 1
            else:
                toks.append({"c": CONS[key], "v": None, "halant": False})  # inherent 'a'
        elif ch in INDEP:
            toks.append({"c": "", "v": INDEP[ch], "halant": False})
            i += 1
        elif ch in (ANUSVARA, CHANDRA):
            toks.append({"c": "n", "v": "", "halant": True, "nasal": True})
            i += 1
        elif ch == VISARGA:
            toks.append({"c": "h", "v": "", "halant": True})
            i += 1
        else:
            i += 1  # nukta strays, danda, zero-width joiners
    return toks


def _roman_rules(word):
    toks = _tokens(word)
    if not toks:
        return word
    has_vowel = [t["v"] not in (None, "") or (t["v"] is None) for t in toks]  # inherent counts until deleted
    # schwa deletion: final consonant, then right-to-left for medial ones (see module notes)
    if toks[-1]["v"] is None and len(toks) > 1:
        toks[-1]["v"] = ""
        has_vowel[-1] = False
    for i in range(len(toks) - 2, 0, -1):
        t = toks[i]
        if t["v"] is None and has_vowel[i + 1] and has_vowel[i - 1] and toks[i + 1]["c"] != "":
            t["v"] = ""
            has_vowel[i] = False
    out = []
    for k, t in enumerate(toks):
        v = "a" if t["v"] is None else t["v"]
        if t.get("nasal"):  # anusvara/chandrabindu: n after the vowel it belongs to
            out.append("n")
            continue
        # long vowels at the very end of a word are written short in Hinglish (bhi, ji, tu)
        if k == len(toks) - 1 and v in ("ee", "oo", "aa") and len(toks) > 1:
            v = {"ee": "i", "oo": "u", "aa": "a"}[v]
        out.append(t["c"] + v)
    s = "".join(out)
    s = s.replace("aaa", "aa").replace("aao", "au")
    return s


UNKNOWN = {}  # Devanagari word -> [rule-based result, count]: words not in the dictionary (reported for review)


def to_roman(word, overrides=None):
    """One word (any script) -> Roman Hinglish. Punctuation around it is kept."""
    if "-" in word.strip("-") and re.search(r"[\u0900-\u097F]", word):
        return "-".join(to_roman(part, overrides) for part in word.strip().split("-") if part)
    m = re.match(r"^([^\wऀ-ॿ]*)([\wऀ-ॿ]+)([^\wऀ-ॿ]*)$", word)
    if not m:
        return word
    pre, core, post = m.groups()
    core_nfc = unicodedata.normalize("NFC", core)
    if not re.search(r"[ऀ-ॿ]", core_nfc):
        return word  # already Latin or digits ("guys", "24")
    if overrides and core_nfc in overrides:
        return pre + overrides[core_nfc] + post
    if core_nfc in _COMMON:
        return pre + _COMMON[core_nfc] + post
    res = _roman_rules(core_nfc)
    UNKNOWN.setdefault(core_nfc, [res, 0])[1] += 1
    return pre + res + post


def caption_text(words, overrides=None):
    return " ".join(to_roman(w, overrides) for w in words)


if __name__ == "__main__":
    ov = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    print(caption_text(sys.argv[1].split(), ov))
