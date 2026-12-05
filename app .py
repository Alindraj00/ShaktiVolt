import os
import csv
import smtplib
import urllib.parse
from email.message import EmailMessage
from datetime import datetime, date

import streamlit as st

# ================= CONFIG =================
BRAND = "SHAKTIVOLT"
COMPANY = "Pranusha Industry & Trading Company"
CONTACT_NAME = "Anshdeep Singh"
PHONE = "7052955275"
ADDRESS_EN = "Near Ghantaghar, Tareen, Bahadurganj, Shahjahanpur, Uttar Pradesh 242001"
ADDRESS_HI = "घंटाघर के पास, तारीन, बहादुरगंज, शाहजहाँपुर, उत्तर प्रदेश 242001"
WHATSAPP = "91" + PHONE
NAVY = "#14284b"
ORANGE = "#f08a3c"

st.set_page_config(page_title=f"{BRAND} - Voltage ka Vaccine", page_icon="⚡", layout="wide")

# ================= TRANSLATIONS =================
TXT = {
    "en": {
        "tagline": "Voltage ka Vaccine",
        "hero": "Automatic voltage stabilizers engineered to protect valuable electrical appliances and equipment from voltage fluctuations - shielding everyday homes and growing businesses against sudden low- and high-voltage surges.",
        "call": "📞 Call Now", "wa": "💬 WhatsApp", "map": "📍 View on Map",
        "tabs": ["🏠 About", "🔌 Products", "🛡️ Warranty & Support", "🤖 AI Assistant", "📍 Contact"],
        "about_h": "About Us & the Shaktivolt Promise",
        "about_p": f"{COMPANY} manufactures and supplies automatic voltage stabilizers engineered to protect valuable electrical appliances and equipment from voltage fluctuations. Built under our flagship brand SHAKTIVOLT - inspired by our promise of 'Voltage ka Vaccine'.",
        "quality": "🏅 **Quality & Durability** - Every unit undergoes rigorous performance and safety testing prior to dispatch.",
        "badges": [("⚡", "Stable voltage"), ("⚙️", "High efficiency"), ("⏳", "Long life"), ("✅", "Reliable performance"), ("🏭", "Domestic & commercial use")],
        "why": "Why choose Shaktivolt?",
        "for_cust": "For Customers - Protection & Peace of Mind",
        "for_dealer": "For Dealers & Business Partners - Trust & Growth",
        "features": [
            ("Steady Voltage Output", "Smoothly regulates fluctuating input voltage to keep connected appliances safe and running reliably."),
            ("Built for Everyday & Heavy Demands", "Practical engineering, dependable switching and durable internal components."),
            ("Clear Voltage Visibility", "Easy-to-read digital display so you can check performance at a glance."),
            ("Versatile Application", "Ideal for domestic appliances as well as commercial setups, shops and light-duty installations."),
        ],
        "dealer": [
            ("Consistent Product Quality", "Standardized assembly and quality checks build repeat customer confidence."),
            ("Clear Range & Easy Selection", "Structured capacity and model options make recommending the right unit simple and fast."),
            ("Strong Brand Recall", "Distinct identity, bold branding and memorable positioning."),
            ("Dependable Supply & Support", "Steady availability and responsive post-sale support for long-term partnerships."),
        ],
        "range": "Our Range", "filter": "Filter", "all": "All",
        "enq": "Enquire on WhatsApp", "pill1": "Automatic voltage stabilizer", "pill2": "Digital display",
        "helper": "🧮 Size Helper",
        "helper_cap": "Tell us your appliances' total load to get a rough capacity suggestion. Please confirm the final choice by calling us.",
        "load": "Approximate total load (Watts)", "suggest": "Suggested",
        "w_tabs": ["🛡️ Claim Warranty / Guarantee", "🛠️ Report a Defect / Query"],
        "w_intro": "Fill this form and our team will contact you.",
        "name": "Full name *", "phone": "Mobile number *", "city": "City / Address", "model": "Model",
        "notsure": "Not sure", "serial": "Serial number / Invoice number", "pdate": "Date of purchase",
        "dealer_in": "Purchased from (dealer / shop)", "issue": "What is the problem? *",
        "w_submit": "Submit Warranty Claim",
        "err_fill": "Please fill all required (*) fields.", "err_phone": "Please enter a valid mobile number.",
        "w_ok": "Claim received! Your reference no:",
        "send_wa_claim": "📲 Send this claim on WhatsApp for a faster response",
        "q_intro": "Facing a problem or have a question? Tell us.",
        "q_name": "Your name *", "q_type": "Type",
        "q_types": ["Defect / Not working", "Output voltage problem", "Display problem", "Installation help", "Dealer enquiry", "Other query"],
        "q_msg": "Describe your issue / query *", "q_send": "Send",
        "q_ok": "Thank you! Reference no:", "q_ok2": "We will call you soon.",
        "send_wa_q": "📲 Also send on WhatsApp",
        "safety": "⚠️ Safety: if you see smoke, sparks or a burning smell, switch OFF and unplug the stabilizer immediately.",
        "chat_h": "🤖 Shaktivolt Assistant",
        "chat_cap": "Ask about products, sizing, warranty or support. Hindi / English both fine.",
        "chat_hi": f"Namaste! 👋 I'm the {BRAND} assistant. How can I help you today?",
        "chat_in": "Type your question...", "typing": "Typing...",
        "contact_h": "Contact Us", "map_cap": "Map is approximate (Shahjahanpur). Tap 'View on Map' above for exact directions.",
        "owner": "Owner login", "pw": "Password",
    },
    "hi": {
        "tagline": "वोल्टेज का वैक्सीन",
        "hero": "ऑटोमैटिक वोल्टेज स्टेबलाइज़र, जो आपके कीमती बिजली के उपकरणों को वोल्टेज के उतार-चढ़ाव से बचाते हैं - घरों और बढ़ते व्यापार को अचानक कम या ज़्यादा वोल्टेज से सुरक्षा।",
        "call": "📞 अभी कॉल करें", "wa": "💬 व्हाट्सऐप", "map": "📍 मैप देखें",
        "tabs": ["🏠 हमारे बारे में", "🔌 प्रोडक्ट्स", "🛡️ वारंटी और सपोर्ट", "🤖 AI असिस्टेंट", "📍 संपर्क"],
        "about_h": "हमारे बारे में और शक्तिवोल्ट का वादा",
        "about_p": f"{COMPANY} ऑटोमैटिक वोल्टेज स्टेबलाइज़र बनाती और सप्लाई करती है, जो कीमती बिजली के उपकरणों को वोल्टेज के उतार-चढ़ाव से बचाते हैं। हमारे ब्रांड SHAKTIVOLT के तहत बने, 'वोल्टेज का वैक्सीन' के हमारे वादे के साथ।",
        "quality": "🏅 **क्वालिटी और टिकाऊपन** - हर यूनिट भेजने से पहले परफॉर्मेंस और सेफ्टी की सख़्त जाँच से गुज़रती है।",
        "badges": [("⚡", "स्थिर वोल्टेज"), ("⚙️", "उच्च दक्षता"), ("⏳", "लंबी उम्र"), ("✅", "भरोसेमंद परफॉर्मेंस"), ("🏭", "घरेलू और व्यावसायिक उपयोग")],
        "why": "शक्तिवोल्ट ही क्यों?",
        "for_cust": "ग्राहकों के लिए - सुरक्षा और बेफ़िक्री",
        "for_dealer": "डीलर और बिज़नेस पार्टनर के लिए - भरोसा और ग्रोथ",
        "features": [
            ("स्थिर वोल्टेज आउटपुट", "घटते-बढ़ते इनपुट वोल्टेज को सहजता से नियंत्रित करता है, ताकि जुड़े उपकरण सुरक्षित और ठीक चलते रहें।"),
            ("रोज़मर्रा और भारी ज़रूरतों के लिए", "व्यावहारिक इंजीनियरिंग, भरोसेमंद स्विचिंग और टिकाऊ अंदरूनी पुर्ज़े।"),
            ("वोल्टेज साफ़ दिखे", "आसानी से पढ़ी जाने वाली डिजिटल डिस्प्ले, ताकि एक नज़र में परफॉर्मेंस देख सकें।"),
            ("हर जगह उपयोगी", "घरेलू उपकरणों के साथ-साथ दुकानों, व्यावसायिक सेटअप और हल्के कामों के लिए बढ़िया।"),
        ],
        "dealer": [
            ("एक जैसी प्रोडक्ट क्वालिटी", "मानकीकृत असेंबली और क्वालिटी चेक से ग्राहकों का भरोसा बढ़ता है।"),
            ("साफ़ रेंज, आसान चुनाव", "क्षमता और मॉडल के विकल्प तय हैं, इसलिए सही यूनिट सुझाना आसान और तेज़ है।"),
            ("मज़बूत ब्रांड पहचान", "अलग पहचान, दमदार ब्रांडिंग और यादगार पोज़िशनिंग।"),
            ("भरोसेमंद सप्लाई और सपोर्ट", "लंबे साथ के लिए लगातार उपलब्धता और बिक्री के बाद तेज़ सहयोग।"),
        ],
        "range": "हमारी रेंज", "filter": "फ़िल्टर", "all": "सभी",
        "enq": "व्हाट्सऐप पर पूछें", "pill1": "ऑटोमैटिक वोल्टेज स्टेबलाइज़र", "pill2": "डिजिटल डिस्प्ले",
        "helper": "🧮 साइज़ हेल्पर",
        "helper_cap": "अपने उपकरणों का कुल लोड बताएँ, हम मोटा अंदाज़ा देंगे। अंतिम चुनाव से पहले हमें कॉल करके पक्का कर लें।",
        "load": "अनुमानित कुल लोड (वाट)", "suggest": "सुझाव",
        "w_tabs": ["🛡️ वारंटी / गारंटी क्लेम करें", "🛠️ खराबी / सवाल भेजें"],
        "w_intro": "यह फ़ॉर्म भरें, हमारी टीम आपसे संपर्क करेगी।",
        "name": "पूरा नाम *", "phone": "मोबाइल नंबर *", "city": "शहर / पता", "model": "मॉडल",
        "notsure": "पक्का नहीं पता", "serial": "सीरियल नंबर / इनवॉइस नंबर", "pdate": "खरीदने की तारीख",
        "dealer_in": "कहाँ से खरीदा (डीलर / दुकान)", "issue": "क्या समस्या है? *",
        "w_submit": "वारंटी क्लेम भेजें",
        "err_fill": "कृपया सभी ज़रूरी (*) जानकारी भरें।", "err_phone": "कृपया सही मोबाइल नंबर डालें।",
        "w_ok": "क्लेम मिल गया! आपका रेफ़रेंस नंबर:",
        "send_wa_claim": "📲 जल्दी जवाब के लिए यह क्लेम व्हाट्सऐप पर भेजें",
        "q_intro": "कोई समस्या या सवाल है? हमें बताएँ।",
        "q_name": "आपका नाम *", "q_type": "प्रकार",
        "q_types": ["खराबी / चल नहीं रहा", "आउटपुट वोल्टेज की समस्या", "डिस्प्ले की समस्या", "इंस्टॉलेशन में मदद", "डीलरशिप पूछताछ", "अन्य सवाल"],
        "q_msg": "अपनी समस्या / सवाल लिखें *", "q_send": "भेजें",
        "q_ok": "धन्यवाद! रेफ़रेंस नंबर:", "q_ok2": "हम जल्द ही आपको कॉल करेंगे।",
        "send_wa_q": "📲 व्हाट्सऐप पर भी भेजें",
        "safety": "⚠️ सुरक्षा: अगर धुआँ, चिंगारी या जलने की गंध आए तो स्टेबलाइज़र तुरंत बंद करके प्लग निकाल दें।",
        "chat_h": "🤖 शक्तिवोल्ट असिस्टेंट",
        "chat_cap": "प्रोडक्ट, साइज़, वारंटी या सपोर्ट के बारे में पूछें। हिंदी / English दोनों चलेगा।",
        "chat_hi": f"नमस्ते! 👋 मैं {BRAND} का असिस्टेंट हूँ। मैं आपकी क्या मदद कर सकता हूँ?",
        "chat_in": "अपना सवाल लिखें...", "typing": "लिख रहा हूँ...",
        "contact_h": "संपर्क करें", "map_cap": "मैप अनुमानित है (शाहजहाँपुर)। सही रास्ते के लिए ऊपर 'मैप देखें' दबाएँ।",
        "owner": "ओनर लॉगिन", "pw": "पासवर्ड",
    },
}

PRODUCTS = [
    ("1 kVA", "Home", "घरेलू", "Small domestic appliances - TV, fridge, fans, lights.", "छोटे घरेलू उपकरण - टीवी, फ्रिज, पंखे, लाइट।"),
    ("3 kVA", "Home", "घरेलू", "Whole-home protection for everyday domestic appliances.", "रोज़मर्रा के घरेलू उपकरणों के लिए पूरे घर की सुरक्षा।"),
    ("3 kVA", "Mainline", "मेनलाइन", "Mainline installation to protect the full connected load.", "मेनलाइन इंस्टॉलेशन, पूरे जुड़े लोड की सुरक्षा के लिए।"),
    ("5 kVA", "Mainline", "मेनलाइन", "Higher-capacity mainline protection for larger homes and shops.", "बड़े घरों और दुकानों के लिए ज़्यादा क्षमता की मेनलाइन सुरक्षा।"),
    ("5 kVA", "Commercial", "कमर्शियल", "Commercial setups, shops and light-duty installations.", "कमर्शियल सेटअप, दुकानें और हल्के कामों के लिए।"),
    ("5 kVA (Digital)", "Commercial", "कमर्शियल", "Commercial use with clear digital voltage display.", "साफ़ डिजिटल वोल्टेज डिस्प्ले के साथ कमर्शियल उपयोग।"),
]
TYPE_KEYS = ["Home", "Mainline", "Commercial"]

# ================= LANGUAGE =================
if "lang" not in st.session_state:
    st.session_state.lang = "en"
lang_choice = st.radio("Language / भाषा", ["English", "हिन्दी"], horizontal=True,
                       index=0 if st.session_state.lang == "en" else 1)
st.session_state.lang = "en" if lang_choice == "English" else "hi"
L = st.session_state.lang
T = TXT[L]
ADDRESS = ADDRESS_EN if L == "en" else ADDRESS_HI

st.markdown(f"""
<style>
#MainMenu, footer {{visibility: hidden;}}
.hero {{background: linear-gradient(135deg,{NAVY},#27487f); color:white; padding:30px 26px; border-radius:16px; margin-bottom:16px;}}
.hero h1 {{margin:0; font-size:2.3rem; letter-spacing:1px; color:white;}}
.hero h3 {{margin:6px 0 0 0; color:{ORANGE}; font-weight:600;}}
.hero p {{margin-top:12px; opacity:.93; color:white;}}
.badge {{display:inline-block; background:{ORANGE}; color:white; padding:4px 12px; border-radius:20px; font-size:.8rem; font-weight:700; margin-bottom:10px;}}
.card {{border:1px solid #e3e6ec; border-radius:14px; padding:16px; background:#fff; color:#1b1b1b; margin-bottom:8px;}}
.card h4 {{margin:0 0 6px 0; color:{NAVY};}}
.pill {{display:inline-block; background:#eef2fa; color:{NAVY}; border-radius:12px; padding:2px 10px; font-size:.75rem; margin-top:6px;}}
.contact {{background:{NAVY}; color:white; padding:16px 20px; border-radius:14px; line-height:1.9;}}
.contact a {{color:{ORANGE}; font-weight:700; text-decoration:none;}}
</style>""", unsafe_allow_html=True)


def wa_link(text):
    return f"https://wa.me/{WHATSAPP}?text={urllib.parse.quote(text)}"


def secret(name, default=None):
    try:
        v = st.secrets.get(name)
    except Exception:
        v = None
    return v or os.getenv(name) or default


# ================= STORAGE: CSV + GOOGLE SHEETS + EMAIL =================
DATA_DIR = "submissions"
os.makedirs(DATA_DIR, exist_ok=True)


def save_csv(sheet, row):
    path = os.path.join(DATA_DIR, f"{sheet}.csv")
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(row.keys()))
        if new:
            w.writeheader()
        w.writerow(row)


@st.cache_resource(show_spinner=False)
def get_spreadsheet():
    import gspread
    info = dict(st.secrets["gcp_service_account"])
    gc = gspread.service_account_from_dict(info)
    return gc.open_by_key(secret("GSHEET_ID"))


def get_ws(sheet, header):
    import gspread
    sh = get_spreadsheet()
    try:
        ws = sh.worksheet(sheet)
    except gspread.WorksheetNotFound:
        ws = sh.add_worksheet(title=sheet, rows=1000, cols=max(len(header), 10))
    if not ws.get_all_values():
        ws.append_row(header)
    return ws


def save_gsheet(sheet, row):
    try:
        ws = get_ws(sheet, list(row.keys()))
        ws.append_row([str(v) for v in row.values()])
        return True
    except Exception:
        return False


def send_email(subject, body):
    user, pwd, to = secret("SMTP_USER"), secret("SMTP_PASSWORD"), secret("NOTIFY_EMAIL")
    if not (user and pwd and to):
        return False
    try:
        msg = EmailMessage()
        msg["Subject"], msg["From"], msg["To"] = subject, user, to
        msg.set_content(body)
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as s:
            s.login(user, pwd)
            s.send_message(msg)
        return True
    except Exception:
        return False


def save_all(sheet, row, subject):
    save_csv(sheet, row)
    sheets_ok = save_gsheet(sheet, row) if secret("GSHEET_ID") else False
    body = "\n".join(f"{k}: {v}" for k, v in row.items())
    mail_ok = send_email(subject, body)
    st.session_state["last_status"] = {"google_sheet": sheets_ok, "email": mail_ok}


# ================= CHATBOT =================
SYSTEM_PROMPT = f"""You are the friendly virtual assistant of {BRAND} (Voltage ka Vaccine), automatic voltage
stabilizers made by {COMPANY}. Reply briefly in the language the customer uses (English, Hindi or Hinglish).
Facts you may use:
- Products: 1kVA Home, 3kVA Home, 3kVA Mainline, 5kVA Mainline, 5kVA Commercial (digital display).
- Features: steady voltage output, digital voltage display, built for everyday and heavy demands,
  domestic and commercial use, every unit tested for performance and safety before dispatch.
- Contact: {CONTACT_NAME}, phone/WhatsApp {PHONE}. Address: {ADDRESS_EN}.
- Warranty/guarantee claims and defect complaints can be submitted in the 'Warranty & Support' tab of this website.
Rules: do NOT invent prices, warranty duration, or technical specs you were not given - say you are not sure and
ask the customer to call {PHONE}. For defects, ask for model, purchase date and the problem, and point them to the
Warranty & Support tab. Safety: tell customers to switch off and unplug the unit if there is smoke, burning smell or sparks."""


def fallback_bot(msg):
    m = msg.lower()
    hi = L == "hi"
    def r(e, h):
        return h if hi else e
    if any(k in m for k in ["warranty", "guarantee", "claim", "वारंटी", "गारंटी", "क्लेम"]):
        return r(f"You can claim warranty/guarantee in the **Warranty & Support** tab. You can also call/WhatsApp {PHONE}.",
                 f"आप **वारंटी और सपोर्ट** टैब में वारंटी/गारंटी क्लेम कर सकते हैं। आप {PHONE} पर कॉल/व्हाट्सऐप भी कर सकते हैं।")
    if any(k in m for k in ["not working", "defect", "problem", "issue", "complaint", "fault", "kharab", "burn", "smoke", "spark", "खराब", "समस्या", "शिकायत", "धुआँ", "चिंगारी"]):
        return r(f"Sorry about that! For safety, switch off and unplug the unit if there is smoke, a burning smell or sparks. Then submit a complaint in the **Warranty & Support** tab or call {PHONE}.",
                 f"असुविधा के लिए खेद है! सुरक्षा के लिए धुआँ, जलने की गंध या चिंगारी हो तो यूनिट बंद करके प्लग निकाल दें। फिर **वारंटी और सपोर्ट** टैब में शिकायत भेजें या {PHONE} पर कॉल करें।")
    if any(k in m for k in ["price", "cost", "rate", "kitne", "quote", "कीमत", "दाम", "रेट"]):
        return r(f"For the latest price and quote, please call or WhatsApp {CONTACT_NAME} at {PHONE}.",
                 f"ताज़ा कीमत और कोटेशन के लिए {CONTACT_NAME} को {PHONE} पर कॉल या व्हाट्सऐप करें।")
    if any(k in m for k in ["which", "size", "capacity", "kva", "choose", "recommend", "konsa", "कौन", "साइज़", "क्षमता"]):
        return r("Rough guide: 1 kVA ~ up to 800 W; 3 kVA ~ up to 2400 W; 5 kVA ~ up to 4000 W. Try the **Size Helper** in the Products tab and confirm by calling us.",
                 "मोटा अंदाज़ा: 1 kVA ~ 800 W तक; 3 kVA ~ 2400 W तक; 5 kVA ~ 4000 W तक। प्रोडक्ट्स टैब में **साइज़ हेल्पर** आज़माएँ और हमें कॉल करके पक्का करें।")
    if any(k in m for k in ["address", "location", "where", "shop", "kahan", "visit", "पता", "कहाँ", "दुकान"]):
        return r(f"We are at: {ADDRESS_EN}.", f"हमारा पता: {ADDRESS_HI}।")
    if any(k in m for k in ["phone", "call", "number", "contact", "whatsapp", "फ़ोन", "फोन", "नंबर", "संपर्क"]):
        return r(f"Call or WhatsApp {CONTACT_NAME}: **{PHONE}**.", f"{CONTACT_NAME} को कॉल/व्हाट्सऐप करें: **{PHONE}**।")
    if any(k in m for k in ["dealer", "partner", "business", "distribut", "डीलर", "पार्टनर"]):
        return r(f"We welcome dealers and business partners! Please contact {CONTACT_NAME} on {PHONE}.",
                 f"हम डीलर और बिज़नेस पार्टनर का स्वागत करते हैं! कृपया {CONTACT_NAME} से {PHONE} पर बात करें।")
    if any(k in m for k in ["product", "stabilizer", "stabiliser", "range", "model", "प्रोडक्ट", "स्टेबलाइज़र"]):
        return r("Our range: 1kVA Home, 3kVA Home, 3kVA Mainline, 5kVA Mainline and 5kVA Commercial. See the **Products** tab.",
                 "हमारी रेंज: 1kVA होम, 3kVA होम, 3kVA मेनलाइन, 5kVA मेनलाइन और 5kVA कमर्शियल। **प्रोडक्ट्स** टैब देखें।")
    if any(k in m for k in ["hello", "hi", "namaste", "hey", "नमस्ते"]):
        return r(f"Namaste! 👋 I'm the {BRAND} assistant. Ask me about products, warranty or support.",
                 f"नमस्ते! 👋 मैं {BRAND} असिस्टेंट हूँ। प्रोडक्ट, वारंटी या सपोर्ट के बारे में पूछें।")
    return r(f"I'm not fully sure about that. Please call or WhatsApp {CONTACT_NAME} at {PHONE}.",
             f"मुझे इसके बारे में पक्का नहीं पता। कृपया {CONTACT_NAME} को {PHONE} पर कॉल या व्हाट्सऐप करें।")


def ai_reply(history):
    key = secret("ANTHROPIC_API_KEY")
    if not key:
        return fallback_bot(history[-1]["content"])
    try:
        import anthropic
        client = anthropic.Anthropic(api_key=key)
        resp = client.messages.create(
            model="claude-sonnet-4-6", max_tokens=400, system=SYSTEM_PROMPT,
            messages=[{"role": h["role"], "content": h["content"]} for h in history[-10:]],
        )
        return resp.content[0].text
    except Exception:
        return fallback_bot(history[-1]["content"])


# ================= HEADER =================
st.markdown(f"""
<div class="hero">
  <span class="badge">POWERING TRUST</span>
  <h1>⚡ {BRAND}</h1>
  <h3>{T['tagline']}</h3>
  <p>{T['hero']}<br><small>A product by {COMPANY}</small></p>
</div>""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
c1.link_button(T["call"], f"tel:{PHONE}", use_container_width=True)
c2.link_button(T["wa"], wa_link("Hello Shaktivolt, I need information."), use_container_width=True)
c3.link_button(T["map"], "https://www.google.com/maps/search/" + urllib.parse.quote(ADDRESS_EN), use_container_width=True)

tab_home, tab_prod, tab_warranty, tab_chat, tab_contact = st.tabs(T["tabs"])

# ================= ABOUT =================
with tab_home:
    st.subheader(T["about_h"])
    st.write(T["about_p"])
    st.info(T["quality"])
    for col, (icon, label) in zip(st.columns(5), T["badges"]):
        col.markdown(f"<div class='card' style='text-align:center'><div style='font-size:1.8rem'>{icon}</div><b>{label}</b></div>", unsafe_allow_html=True)
    st.subheader(T["why"])
    a, b = st.columns(2)
    with a:
        st.markdown(f"#### {T['for_cust']}")
        for t_, d_ in T["features"]:
            with st.expander(t_):
                st.write(d_)
    with b:
        st.markdown(f"#### {T['for_dealer']}")
        for t_, d_ in T["dealer"]:
            with st.expander(t_):
                st.write(d_)

# ================= PRODUCTS =================
with tab_prod:
    st.subheader(T["range"])
    opts = ["All"] + TYPE_KEYS
    labels = {"All": T["all"], "Home": "Home" if L == "en" else "घरेलू",
              "Mainline": "Mainline" if L == "en" else "मेनलाइन",
              "Commercial": "Commercial" if L == "en" else "कमर्शियल"}
    kind = st.radio(T["filter"], opts, format_func=lambda x: labels[x], horizontal=True)
    shown = [p for p in PRODUCTS if kind == "All" or p[1] == kind]
    cols = st.columns(3)
    for i, p in enumerate(shown):
        with cols[i % 3]:
            tname = p[1] if L == "en" else p[2]
            desc = p[3] if L == "en" else p[4]
            st.markdown(f"<div class='card'><h4>{p[0]} - {tname}</h4><p>{desc}</p>"
                        f"<span class='pill'>{T['pill1']}</span> <span class='pill'>{T['pill2']}</span></div>", unsafe_allow_html=True)
            st.link_button(T["enq"], wa_link(f"Hello, I want to know about Shaktivolt {p[0]} {p[1]} stabilizer."), key=f"enq{i}")
            st.write("")
    st.divider()
    st.subheader(T["helper"])
    st.caption(T["helper_cap"])
    load = st.slider(T["load"], 200, 4500, 1000, step=100)
    rec = "1 kVA - Home" if load <= 800 else ("3 kVA - Home / Mainline" if load <= 2400 else "5 kVA - Mainline / Commercial")
    st.success(f"{T['suggest']}: **{rec}**")

# ================= WARRANTY & SUPPORT =================
with tab_warranty:
    w1, w2 = st.tabs(T["w_tabs"])
    model_list = [f"{p[0]} {p[1]}" for p in PRODUCTS] + [T["notsure"]]

    with w1:
        st.write(T["w_intro"])
        with st.form("warranty_form", clear_on_submit=True):
            name = st.text_input(T["name"])
            phone = st.text_input(T["phone"])
            city = st.text_input(T["city"])
            model = st.selectbox(T["model"], model_list)
            serial = st.text_input(T["serial"])
            pdate = st.date_input(T["pdate"], value=date.today(), max_value=date.today())
            dealer = st.text_input(T["dealer_in"])
            issue = st.text_area(T["issue"])
            ok = st.form_submit_button(T["w_submit"])
        if ok:
            digits = "".join(ch for ch in phone if ch.isdigit())
            if not (name.strip() and phone.strip() and issue.strip()):
                st.error(T["err_fill"])
            elif len(digits) < 10:
                st.error(T["err_phone"])
            else:
                ref = "WC" + datetime.now().strftime("%y%m%d%H%M%S")
                row = dict(ref=ref, time=datetime.now().isoformat(timespec="seconds"), name=name, phone=phone,
                           city=city, model=model, serial=serial, purchase_date=pdate, dealer=dealer, issue=issue, status="New")
                save_all("warranty_claims", row, f"[Shaktivolt] New warranty claim {ref}")
                st.success(f"{T['w_ok']} **{ref}**")
                msg = f"Warranty claim {ref}\nName: {name}\nPhone: {phone}\nModel: {model}\nSerial/Invoice: {serial}\nPurchased: {pdate} from {dealer}\nIssue: {issue}"
                st.link_button(T["send_wa_claim"], wa_link(msg))

    with w2:
        st.write(T["q_intro"])
        with st.form("query_form", clear_on_submit=True):
            qn = st.text_input(T["q_name"])
            qp = st.text_input(T["phone"])
            cat = st.selectbox(T["q_type"], T["q_types"])
            qm = st.text_area(T["q_msg"])
            qok = st.form_submit_button(T["q_send"])
        if qok:
            digits = "".join(ch for ch in qp if ch.isdigit())
            if not (qn.strip() and qp.strip() and qm.strip()):
                st.error(T["err_fill"])
            elif len(digits) < 10:
                st.error(T["err_phone"])
            else:
                ref = "Q" + datetime.now().strftime("%y%m%d%H%M%S")
                row = dict(ref=ref, time=datetime.now().isoformat(timespec="seconds"), name=qn, phone=qp, type=cat, message=qm, status="New")
                save_all("queries", row, f"[Shaktivolt] New query {ref}")
                st.success(f"{T['q_ok']} **{ref}**. {T['q_ok2']}")
                st.link_button(T["send_wa_q"], wa_link(f"Query {ref}\nName: {qn}\nPhone: {qp}\nType: {cat}\n{qm}"))
        st.warning(T["safety"])

# ================= CHAT =================
with tab_chat:
    st.subheader(T["chat_h"])
    st.caption(T["chat_cap"])
    if "chat" not in st.session_state:
        st.session_state.chat = [{"role": "assistant", "content": T["chat_hi"]}]
    for m in st.session_state.chat:
        with st.chat_message(m["role"]):
            st.write(m["content"])
    q = st.chat_input(T["chat_in"])
    if q:
        st.session_state.chat.append({"role": "user", "content": q})
        with st.chat_message("user"):
            st.write(q)
        with st.chat_message("assistant"):
            with st.spinner(T["typing"]):
                ans = ai_reply(st.session_state.chat)
            st.write(ans)
        st.session_state.chat.append({"role": "assistant", "content": ans})

# ================= CONTACT =================
with tab_contact:
    st.subheader(T["contact_h"])
    st.markdown(f"""<div class="contact"><b>{COMPANY}</b><br>👤 {CONTACT_NAME}<br>
📞 <a href="tel:{PHONE}">{PHONE}</a><br>📍 {ADDRESS}</div>""", unsafe_allow_html=True)
    st.write("")
    st.map({"lat": [27.8815], "lon": [79.9120]}, zoom=12)
    st.caption(T["map_cap"])

# ================= OWNER VIEW =================
with st.sidebar:
    st.markdown(f"### {T['owner']}")
    pw = st.text_input(T["pw"], type="password")
    admin_pw = secret("ADMIN_PASSWORD")
    if pw and admin_pw and pw == admin_pw:
        import pandas as pd
        status = st.session_state.get("last_status")
        st.caption(f"Google Sheet configured: {'yes' if secret('GSHEET_ID') else 'no'} | Email configured: {'yes' if secret('SMTP_USER') else 'no'}")
        if status:
            st.caption(f"Last save -> Sheet: {status['google_sheet']}, Email: {status['email']}")
        for sheet, title in [("warranty_claims", "Warranty claims"), ("queries", "Queries")]:
            st.markdown(f"**{title}**")
            df = None
            if secret("GSHEET_ID"):
                try:
                    df = pd.DataFrame(get_spreadsheet().worksheet(sheet).get_all_records())
                except Exception:
                    df = None
            if df is None:
                p = os.path.join(DATA_DIR, f"{sheet}.csv")
                df = pd.read_csv(p) if os.path.exists(p) else None
            if df is not None and len(df):
                st.dataframe(df)
                st.download_button(f"Download {sheet}.csv", df.to_csv(index=False), file_name=f"{sheet}.csv", key=f"dl{sheet}")
            else:
                st.caption("None yet")

st.markdown(f"<hr><center><small>© {datetime.now().year} {BRAND} - A Product by {COMPANY}</small></center>", unsafe_allow_html=True)
