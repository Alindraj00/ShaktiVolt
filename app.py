import os
import csv
import urllib.parse
from datetime import datetime, date

import streamlit as st

# ---------------- CONFIG ----------------
BRAND = "SHAKTIVOLT"
TAGLINE = "Voltage ka Vaccine"
COMPANY = "Pranusha Industry & Trading Company"
CONTACT_NAME = "Anshdeep Singh"
PHONE = "7052955275"
ADDRESS = "Near Ghantaghar, Tareen, Bahadurganj, Shahjahanpur, Uttar Pradesh 242001"
WHATSAPP = "91" + PHONE  # India country code

NAVY = "#14284b"
ORANGE = "#f08a3c"

st.set_page_config(page_title=f"{BRAND} - {TAGLINE}", page_icon="⚡", layout="wide")

st.markdown(
    f"""
<style>
#MainMenu, footer {{visibility: hidden;}}
.hero {{background: linear-gradient(135deg,{NAVY},#27487f); color:white; padding:32px 28px;
        border-radius:16px; margin-bottom:18px;}}
.hero h1 {{margin:0; font-size:2.4rem; letter-spacing:1px;}}
.hero h3 {{margin:6px 0 0 0; color:{ORANGE}; font-weight:600;}}
.hero p {{margin-top:12px; opacity:.92;}}
.badge {{display:inline-block; background:{ORANGE}; color:white; padding:4px 12px;
        border-radius:20px; font-size:.8rem; font-weight:700; margin-bottom:10px;}}
.card {{border:1px solid #e3e6ec; border-radius:14px; padding:16px; height:100%;
        background:#fff; color:#1b1b1b;}}
.card h4 {{margin:0 0 6px 0; color:{NAVY};}}
.pill {{display:inline-block; background:#eef2fa; color:{NAVY}; border-radius:12px;
        padding:2px 10px; font-size:.75rem; margin-top:6px;}}
.contact {{background:{NAVY}; color:white; padding:16px 20px; border-radius:14px;}}
.contact a {{color:{ORANGE}; font-weight:700; text-decoration:none;}}
</style>
""",
    unsafe_allow_html=True,
)

# ---------------- DATA ----------------
PRODUCTS = [
    {"name": "1 kVA", "type": "Home", "use": "Small domestic appliances - TV, fridge, fans, lights."},
    {"name": "3 kVA", "type": "Home", "use": "Whole-home protection for everyday domestic appliances."},
    {"name": "3 kVA", "type": "Mainline", "use": "Mainline installation to protect the full connected load."},
    {"name": "5 kVA", "type": "Mainline", "use": "Higher-capacity mainline protection for larger homes and shops."},
    {"name": "5 kVA", "type": "Commercial", "use": "Commercial setups, shops and light-duty installations."},
    {"name": "5 kVA (Digital)", "type": "Commercial", "use": "Commercial use with clear digital voltage display."},
]

FEATURES = [
    ("Steady Voltage Output", "Smoothly regulates fluctuating input voltage to keep connected appliances safe and running reliably."),
    ("Built for Everyday & Heavy Demands", "Practical engineering, dependable switching and durable internal components."),
    ("Clear Voltage Visibility", "Easy-to-read digital display so you can check performance at a glance."),
    ("Versatile Application", "Ideal for domestic appliances as well as commercial setups, shops and light-duty installations."),
]

DEALER = [
    ("Consistent Product Quality", "Standardized assembly and quality checks build repeat customer confidence."),
    ("Clear Range & Easy Selection", "Structured capacity and model options make recommending the right unit simple and fast."),
    ("Strong Brand Recall", "Distinct identity, bold branding and memorable positioning."),
    ("Dependable Supply & Support", "Steady availability and responsive post-sale support for long-term partnerships."),
]

SIZE_GUIDE = {
    "1 kVA": "up to ~800 W load (TV, fridge, a few fans & lights)",
    "3 kVA": "up to ~2400 W load (small home / 1 AC + basics)",
    "5 kVA": "up to ~4000 W load (large home, shop, commercial)",
}

# ---------------- STORAGE ----------------
DATA_DIR = "submissions"
os.makedirs(DATA_DIR, exist_ok=True)


def save_row(filename, row):
    path = os.path.join(DATA_DIR, filename)
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(row.keys()))
        if new:
            w.writeheader()
        w.writerow(row)


def wa_link(text):
    return f"https://wa.me/{WHATSAPP}?text={urllib.parse.quote(text)}"


# ---------------- CHATBOT ----------------
SYSTEM_PROMPT = f"""You are the friendly virtual assistant of {BRAND} ({TAGLINE}), automatic voltage
stabilizers made by {COMPANY}. Reply in the language the customer uses (English, Hindi or Hinglish), briefly.
Facts you may use:
- Products: 1kVA Home, 3kVA Home, 3kVA Mainline, 5kVA Mainline, 5kVA Commercial (digital display).
- Features: steady voltage output, digital voltage display, built for everyday and heavy demands,
  domestic and commercial use, every unit tested for performance and safety before dispatch.
- Contact: {CONTACT_NAME}, phone/WhatsApp {PHONE}. Address: {ADDRESS}.
- Warranty/guarantee claims and defect complaints can be submitted in the 'Warranty & Support' tab of this website.
Rules: do NOT invent prices, warranty duration, or technical specs you were not given - say you are not sure and
ask the customer to call {PHONE}. For defects, ask for model, purchase date and the problem, and point them to the
Warranty & Support tab. Safety: tell customers to switch off and unplug the unit if there is smoke, burning smell or sparks."""


def fallback_bot(msg):
    m = msg.lower()
    if any(k in m for k in ["warranty", "guarantee", "claim", "waranty", "gaurantee"]):
        return "You can claim warranty/guarantee in the **Warranty & Support** tab - fill in your model, purchase date and issue. You can also call/WhatsApp " + PHONE + "."
    if any(k in m for k in ["not working", "defect", "problem", "issue", "complaint", "fault", "kharab", "burn", "smoke", "spark"]):
        return "Sorry about that! For your safety, switch off and unplug the unit if there is smoke, a burning smell or sparks. Then please submit a complaint in the **Warranty & Support** tab, or call " + PHONE + "."
    if any(k in m for k in ["price", "cost", "rate", "kitne", "quote"]):
        return f"For the latest price and quote, please call or WhatsApp {CONTACT_NAME} at {PHONE}."
    if any(k in m for k in ["which", "size", "capacity", "kva", "choose", "recommend", "konsa"]):
        return "Quick guide: " + "; ".join(f"**{k}** - {v}" for k, v in SIZE_GUIDE.items()) + ". Try the **Size Helper** in the Products tab."
    if any(k in m for k in ["address", "location", "where", "shop", "kahan", "visit"]):
        return f"We are at: {ADDRESS}."
    if any(k in m for k in ["phone", "call", "number", "contact", "whatsapp"]):
        return f"Call or WhatsApp {CONTACT_NAME}: **{PHONE}**."
    if any(k in m for k in ["dealer", "partner", "business", "distribut"]):
        return f"We welcome dealers and business partners! Please contact {CONTACT_NAME} on {PHONE}."
    if any(k in m for k in ["product", "stabilizer", "stabiliser", "range", "model"]):
        return "Our range: 1kVA Home, 3kVA Home, 3kVA Mainline, 5kVA Mainline and 5kVA Commercial stabilizers. See the **Products** tab for details."
    if any(k in m for k in ["hello", "hi", "namaste", "hey"]):
        return f"Namaste! 👋 I'm the {BRAND} assistant. Ask me about products, warranty or support."
    return f"I'm not fully sure about that. Please call or WhatsApp {CONTACT_NAME} at {PHONE} and the team will help you."


def ai_reply(history):
    key = None
    try:
        key = st.secrets.get("ANTHROPIC_API_KEY")
    except Exception:
        pass
    key = key or os.getenv("ANTHROPIC_API_KEY")
    if not key:
        return fallback_bot(history[-1]["content"])
    try:
        import anthropic

        client = anthropic.Anthropic(api_key=key)
        resp = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=400,
            system=SYSTEM_PROMPT,
            messages=[{"role": h["role"], "content": h["content"]} for h in history[-10:]],
        )
        return resp.content[0].text
    except Exception:
        return fallback_bot(history[-1]["content"])


# ---------------- HEADER ----------------
st.markdown(
    f"""
<div class="hero">
  <span class="badge">POWERING TRUST</span>
  <h1>⚡ {BRAND}</h1>
  <h3>{TAGLINE}</h3>
  <p>Automatic voltage stabilizers engineered to protect valuable electrical appliances and equipment
  from voltage fluctuations - shielding everyday homes and growing businesses against sudden low- and
  high-voltage surges.<br><small>A product by {COMPANY}</small></p>
</div>
""",
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)
c1.link_button("📞 Call Now", f"tel:{PHONE}", use_container_width=True)
c2.link_button("💬 WhatsApp", wa_link("Hello Shaktivolt, I need information."), use_container_width=True)
c3.link_button("📍 View on Map", "https://www.google.com/maps/search/" + urllib.parse.quote(ADDRESS), use_container_width=True)

tab_home, tab_prod, tab_warranty, tab_chat, tab_contact = st.tabs(
    ["🏠 About", "🔌 Products", "🛡️ Warranty & Support", "🤖 AI Assistant", "📍 Contact"]
)

# ---------------- ABOUT ----------------
with tab_home:
    st.subheader("About Us & the Shaktivolt Promise")
    st.write(
        f"{COMPANY} manufactures and supplies automatic voltage stabilizers engineered to protect valuable "
        f"electrical appliances and equipment from voltage fluctuations. Built under our flagship brand "
        f"**{BRAND}** - inspired by our promise of *'Voltage ka Vaccine'*."
    )
    st.info("🏅 **Quality & Durability** - Every unit undergoes rigorous performance and safety testing prior to dispatch.")

    cols = st.columns(5)
    for col, (icon, label) in zip(
        cols,
        [("⚡", "Stable voltage"), ("⚙️", "High efficiency"), ("⏳", "Long life"), ("✅", "Reliable performance"), ("🏭", "Domestic & commercial use")],
    ):
        col.markdown(f"<div class='card' style='text-align:center'><div style='font-size:1.8rem'>{icon}</div><b>{label}</b></div>", unsafe_allow_html=True)

    st.subheader("Why choose Shaktivolt?")
    a, b = st.columns(2)
    with a:
        st.markdown("#### For Customers - Protection & Peace of Mind")
        for t, d in FEATURES:
            with st.expander(t):
                st.write(d)
    with b:
        st.markdown("#### For Dealers & Business Partners - Trust & Growth")
        for t, d in DEALER:
            with st.expander(t):
                st.write(d)

# ---------------- PRODUCTS ----------------
with tab_prod:
    st.subheader("Our Range")
    kind = st.radio("Filter", ["All", "Home", "Mainline", "Commercial"], horizontal=True)
    shown = [p for p in PRODUCTS if kind == "All" or p["type"] == kind]
    cols = st.columns(3)
    for i, p in enumerate(shown):
        with cols[i % 3]:
            st.markdown(
                f"<div class='card'><h4>{p['name']} - {p['type']}</h4><p>{p['use']}</p>"
                f"<span class='pill'>Automatic voltage stabilizer</span> <span class='pill'>Digital display</span></div>",
                unsafe_allow_html=True,
            )
            st.link_button("Enquire on WhatsApp", wa_link(f"Hello, I want to know about Shaktivolt {p['name']} {p['type']} stabilizer."), key=f"enq{i}")
            st.write("")

    st.divider()
    st.subheader("🧮 Size Helper")
    st.caption("Tell us your appliances' total load to get a rough capacity suggestion. Final selection: please confirm by calling us.")
    load = st.slider("Approximate total load (Watts)", 200, 4500, 1000, step=100)
    if load <= 800:
        rec = "1 kVA - Home"
    elif load <= 2400:
        rec = "3 kVA - Home / Mainline"
    else:
        rec = "5 kVA - Mainline / Commercial"
    st.success(f"Suggested: **{rec}**")

# ---------------- WARRANTY ----------------
with tab_warranty:
    w1, w2 = st.tabs(["🛡️ Claim Warranty / Guarantee", "🛠️ Report a Defect / Query"])

    with w1:
        st.write("Fill this form and our team will contact you.")
        with st.form("warranty_form", clear_on_submit=True):
            name = st.text_input("Full name *")
            phone = st.text_input("Mobile number *")
            city = st.text_input("City / Address")
            model = st.selectbox("Model", [f"{p['name']} {p['type']}" for p in PRODUCTS] + ["Not sure"])
            serial = st.text_input("Serial number / Invoice number")
            pdate = st.date_input("Date of purchase", value=date.today(), max_value=date.today())
            dealer = st.text_input("Purchased from (dealer / shop)")
            issue = st.text_area("What is the problem? *")
            ok = st.form_submit_button("Submit Warranty Claim")
        if ok:
            if not (name.strip() and phone.strip() and issue.strip()):
                st.error("Please fill name, mobile number and the problem.")
            elif not phone.strip().replace("+", "").replace(" ", "").isdigit() or len(phone.strip().replace(" ", "")) < 10:
                st.error("Please enter a valid mobile number.")
            else:
                ref = "WC" + datetime.now().strftime("%y%m%d%H%M%S")
                save_row("warranty_claims.csv", dict(ref=ref, time=datetime.now().isoformat(timespec="seconds"), name=name, phone=phone, city=city, model=model, serial=serial, purchase_date=pdate, dealer=dealer, issue=issue))
                st.success(f"Claim received! Your reference no: **{ref}**")
                msg = f"Warranty claim {ref}\nName: {name}\nPhone: {phone}\nModel: {model}\nSerial/Invoice: {serial}\nPurchased: {pdate} from {dealer}\nIssue: {issue}"
                st.link_button("📲 Send this claim on WhatsApp for faster response", wa_link(msg))

    with w2:
        st.write("Facing a problem or have a question? Tell us.")
        with st.form("query_form", clear_on_submit=True):
            qn = st.text_input("Your name *")
            qp = st.text_input("Mobile number *")
            cat = st.selectbox("Type", ["Defect / Not working", "Output voltage problem", "Display problem", "Installation help", "Dealer enquiry", "Other query"])
            qm = st.text_area("Describe your issue / query *")
            qok = st.form_submit_button("Send")
        if qok:
            if not (qn.strip() and qp.strip() and qm.strip()):
                st.error("Please fill all required fields.")
            else:
                ref = "Q" + datetime.now().strftime("%y%m%d%H%M%S")
                save_row("queries.csv", dict(ref=ref, time=datetime.now().isoformat(timespec="seconds"), name=qn, phone=qp, type=cat, message=qm))
                st.success(f"Thank you! Reference no: **{ref}**. We will call you soon.")
                st.link_button("📲 Also send on WhatsApp", wa_link(f"Query {ref}\nName: {qn}\nPhone: {qp}\nType: {cat}\n{qm}"))
        st.warning("⚠️ Safety: if you see smoke, sparks or a burning smell, switch OFF and unplug the stabilizer immediately.")

# ---------------- CHAT ----------------
with tab_chat:
    st.subheader("🤖 Shaktivolt Assistant")
    st.caption("Ask about products, sizing, warranty or support. Hindi / English both fine.")
    if "chat" not in st.session_state:
        st.session_state.chat = [
            {"role": "assistant", "content": f"Namaste! 👋 I'm the {BRAND} assistant. How can I help you today?"}
        ]
    for m in st.session_state.chat:
        with st.chat_message(m["role"]):
            st.write(m["content"])
    q = st.chat_input("Type your question...")
    if q:
        st.session_state.chat.append({"role": "user", "content": q})
        with st.chat_message("user"):
            st.write(q)
        with st.chat_message("assistant"):
            with st.spinner("Typing..."):
                a = ai_reply(st.session_state.chat)
            st.write(a)
        st.session_state.chat.append({"role": "assistant", "content": a})

# ---------------- CONTACT ----------------
with tab_contact:
    st.subheader("Contact Us")
    st.markdown(
        f"""
<div class="contact">
<b>{COMPANY}</b><br>
👤 {CONTACT_NAME}<br>
📞 <a href="tel:{PHONE}">{PHONE}</a><br>
📍 {ADDRESS}
</div>
""",
        unsafe_allow_html=True,
    )
    st.write("")
    st.map({"lat": [27.8815], "lon": [79.9120]}, zoom=12)
    st.caption("Map is approximate (Shahjahanpur). Tap 'View on Map' above for exact directions.")

# ---------------- OWNER VIEW ----------------
with st.sidebar:
    st.markdown("### Owner login")
    pw = st.text_input("Password", type="password")
    admin_pw = None
    try:
        admin_pw = st.secrets.get("ADMIN_PASSWORD")
    except Exception:
        pass
    if pw and admin_pw and pw == admin_pw:
        import pandas as pd

        for f, title in [("warranty_claims.csv", "Warranty claims"), ("queries.csv", "Queries")]:
            p = os.path.join(DATA_DIR, f)
            st.markdown(f"**{title}**")
            if os.path.exists(p):
                df = pd.read_csv(p)
                st.dataframe(df)
                st.download_button(f"Download {f}", df.to_csv(index=False), file_name=f)
            else:
                st.caption("None yet")

st.markdown(
    f"<hr><center><small>© {datetime.now().year} {BRAND} - A Product by {COMPANY}</small></center>",
    unsafe_allow_html=True,
)
