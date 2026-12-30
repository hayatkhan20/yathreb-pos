"""Urdu display labels; existing template keys remain stable."""
LABELS = {
    "Pakistani Waistcoat": "پاکستانی واسکٹ", "Three-Piece Waistcoat": "تھری پیس واسکٹ",
    "Coat": "کوٹ", "Sherwani": "شیروانی", "Pant": "پتلون", "Shirt": "شرٹ",
    "Shalwar Kameez": "شلوار قمیض", "Other / Custom Item": "دیگر",
    "Length": "لمبائی", "Shoulder": "تیرا", "Neck": "گلا", "Chest": "چھاتی کی چوڑائی",
    "Waist": "کمر", "Hip": "کولہے", "Sleeves": "بازو", "Arm-hole": "مونڈہ",
    "Butt": "نشست", "Thigh (Raan)": "ران", "Knee": "گھٹنا", "Paincha": "پائنچہ",
    "Kameez Length": "لمبائی قمیض", "Shalwar Length": "لمبائی شلوار",
    "Collar": "کالر", "Band Collar": "بین کالر", "Round Neck": "گول گلا",
    "V Neck": "وی گلا", "Rounded Daman": "دامن گول", "Square Daman": "دامن چورس",
    "Band Coat": "بین کوٹ", "Collar Coat": "کالر کوٹ", "English Coat": "انگلش کوٹ",
    "Two Button": "دو بٹن", "Single-Breasted": "سنگل بریسٹ", "Double-Breasted": "ڈبل بریسٹ",
    "Plain": "سادہ", "Double Dart": "ڈبل ڈارٹ", "Baggy Pant": "بیگی پتلون",
    "Patti": "پٹی", "Cuff": "کف", "Front Pocket": "آگے جیب", "Side Pocket": "سائیڈ جیب",
    "Shalwar Pocket": "شلوار کی جیب", "Daman": "دامن", "Chak": "چاک پٹی",
    "Dado": "ڈاڈو", "Zip": "زیپ", "Design": "ڈیزائننگ", "Plain Band": "بین سادہ",
    "Hem width": "چوڑائی دامن", "Cuff size": "کف کی پیمائش", "Pleat": "پلیٹ",
    "Pocket count": "سائیڈ جیب کی تعداد", "Button": "بٹن", "Colour": "رنگ",
    "Cuff shape": "کف کی شکل", "Hem shape": "دامن کی شکل",
}

# Optional entries on the shop's Shalwar Kameez slip, kept with the style snapshot.
EXTRAS = {
    "Hem width": "inch", "Cuff size": "inch", "Pleat": "text",
    "Cuff shape": ("گول", "چورس"), "Hem shape": ("گول", "چورس"),
    "Pocket count": "count", "Button": "text", "Colour": "text",
}


def urdu(label):
    return LABELS.get(label, label)


def inches(value):
    whole, frac = divmod(value, 1000)
    if frac in (250, 500, 750):
        return (str(whole) if whole else "") + {250: "¼", 500: "½", 750: "¾"}[frac]
    return f"{whole}.{frac:03d}".rstrip("0").rstrip(".")
