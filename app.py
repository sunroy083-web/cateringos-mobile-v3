import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CateringOS Pro",
    page_icon="🍽️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    direction: rtl;
    text-align: right;
    font-family: 'Heebo', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(circle at top right, rgba(217,164,65,0.10), transparent 32%),
        radial-gradient(circle at bottom left, rgba(120,78,220,0.12), transparent 34%),
        #070b10;
    color: #f5f5f5;
}

.block-container {
    padding: 18px 14px 160px 14px !important;
    max-width: 430px !important;
}

section[data-testid="stSidebar"],
[data-testid="collapsedControl"],
#MainMenu, footer, header {
    display: none !important;
    visibility: hidden !important;
}

.logo {
    text-align: center;
    font-size: 24px;
    letter-spacing: 3px;
    font-weight: 500;
    white-space: nowrap;
    line-height: 1.1;
    margin-top: 6px;
}
.logo .gold { color: #d9a441; }
.pro {
    text-align: center;
    color: #d9a441;
    letter-spacing: 7px;
    font-size: 12px;
    margin-top: 4px;
    margin-bottom: 18px;
}

.top-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 10px;
}
.icon-btn {
    width: 48px;
    height: 48px;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(14,20,29,0.85);
    font-size: 22px;
}
.ai-pill {
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 999px;
    background: rgba(14,20,29,0.85);
    padding: 10px 14px;
    color: #d8dde6;
    font-size: 14px;
    white-space: nowrap;
}
.dot {
    display:inline-block;
    width:9px;
    height:9px;
    background:#4ed06f;
    border-radius:50%;
    margin-left:6px;
}

.nav-card {
    position: sticky;
    bottom: 82px;
    z-index: 50;
    background: rgba(7,11,16,0.96);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 22px;
    padding: 10px;
    margin-top: 18px;
    box-shadow: 0 14px 35px rgba(0,0,0,0.35);
    backdrop-filter: blur(12px);
}
.nav-title {
    color:#9aa4b2;
    font-size:12px;
    text-align:center;
    margin-bottom:8px;
}
div[data-testid="stHorizontalBlock"] {
    gap: 8px;
}
.stButton > button {
    width: 100%;
    border-radius: 15px;
    height: 46px;
    font-weight: 800;
    background: rgba(14,20,29,0.92);
    color: #f5f5f5;
    border: 1px solid rgba(255,255,255,0.10);
}

.hero {
    margin-top: 12px;
    margin-bottom: 18px;
}
.hero h1 {
    font-size: 42px;
    line-height: 1.05;
    margin: 0;
    font-weight: 900;
    letter-spacing: -1px;
}
.hero p {
    color: #9aa4b2;
    font-size: 16px;
    margin-top: 10px;
}

.card {
    background: rgba(14,20,29,0.92);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 22px;
    padding: 18px;
    margin-bottom: 14px;
    box-shadow: 0 18px 40px rgba(0,0,0,0.20);
    overflow: hidden;
}
.card h2, .card h3 {
    margin: 0 0 12px 0;
    line-height: 1.2;
}
.task {
    display:flex;
    align-items:center;
    gap:12px;
    padding: 14px 0;
    border-bottom: 1px solid rgba(255,255,255,0.07);
}
.task:last-child { border-bottom: none; }
.task-icon {
    width: 48px;
    height: 48px;
    border-radius: 15px;
    display:flex;
    align-items:center;
    justify-content:center;
    font-size: 22px;
    flex: 0 0 48px;
}
.red-bg { background: rgba(255,93,102,0.16); color:#ff5d66; }
.gold-bg { background: rgba(217,164,65,0.16); color:#d9a441; }
.green-bg { background: rgba(78,208,111,0.16); color:#4ed06f; }
.blue-bg { background: rgba(91,140,255,0.16); color:#5b8cff; }
.purple-bg { background: rgba(165,108,255,0.16); color:#a56cff; }

.task-title { font-size: 17px; font-weight: 800; }
.task-sub { color:#9aa4b2; font-size: 14px; margin-top: 3px; }
.arrow { margin-right:auto; color:#9aa4b2; font-size: 22px; }

.grid2 {
    display:grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
}
.metric {
    background: rgba(14,20,29,0.86);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 16px;
    min-height: 128px;
}
.metric-title { color:#f5f5f5; font-size: 16px; font-weight: 800; }
.metric-num { font-size: 36px; font-weight: 900; margin-top: 8px; }
.metric-note { color:#9aa4b2; font-size: 13px; margin-top: 4px; }

.lead {
    background: rgba(14,20,29,0.92);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 22px;
    padding: 16px;
    margin-bottom: 14px;
}
.lead-head {
    display:flex;
    align-items:center;
    justify-content:space-between;
    gap:10px;
}
.avatar {
    width: 52px;
    height: 52px;
    border-radius: 16px;
    background: rgba(255,255,255,0.05);
    display:flex;
    align-items:center;
    justify-content:center;
    font-size: 24px;
    flex: 0 0 52px;
}
.badge {
    display:inline-block;
    padding: 5px 10px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 800;
    border:1px solid rgba(255,255,255,0.12);
}
.b-green { color:#4ed06f; background:rgba(78,208,111,0.12); }
.b-gold { color:#d9a441; background:rgba(217,164,65,0.12); }
.b-blue { color:#5b8cff; background:rgba(91,140,255,0.12); }
.b-purple { color:#a56cff; background:rgba(165,108,255,0.12); }
.ai-box {
    border:1px solid rgba(78,208,111,0.30);
    background: rgba(78,208,111,0.08);
    border-radius: 16px;
    padding: 13px;
    margin-top: 13px;
    color:#dfffe7;
    font-size: 15px;
}
.actions {
    display:grid;
    grid-template-columns: 1fr 1fr;
    gap:10px;
    margin-top: 12px;
}
.action {
    border:1px solid rgba(255,255,255,0.10);
    border-radius: 15px;
    padding: 12px;
    text-align:center;
    font-weight:800;
    background: rgba(255,255,255,0.03);
}
.chat-client, .chat-ai {
    padding: 13px;
    border-radius: 16px;
    margin: 10px 0;
    font-size: 15px;
    line-height: 1.45;
}
.chat-client { background: rgba(255,255,255,0.07); }
.chat-ai { background: rgba(25,130,65,0.34); }

[data-testid="stDataFrame"] {
    border-radius: 18px;
    overflow: hidden;
}

</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "בית"

def set_page(p):
    st.session_state.page = p

def top():
    st.markdown("""
    <div class="top-row">
        <div class="ai-pill"><span class="dot"></span>AI פעיל</div>
        <div>
            <div class="logo">CATERING<span class="gold">OS</span></div>
            <div class="pro">PRO</div>
        </div>
        <div class="icon-btn">☰</div>
    </div>
    """, unsafe_allow_html=True)

def nav_buttons():
    st.markdown('<div class="nav-card"><div class="nav-title">ניווט מהיר</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.button("בית", on_click=set_page, args=("בית",), key="nav_home")
    with c2:
        st.button("לידים", on_click=set_page, args=("לידים",), key="nav_leads")
    with c3:
        st.button("אירועים", on_click=set_page, args=("אירועים",), key="nav_events")
    c4, c5, c6 = st.columns(3)
    with c4:
        st.button("קניות", on_click=set_page, args=("קניות",), key="nav_shop")
    with c5:
        st.button("AI", on_click=set_page, args=("AI WhatsApp",), key="nav_ai")
    with c6:
        st.button("עוד", on_click=set_page, args=("עוד",), key="nav_more")
    st.markdown('</div>', unsafe_allow_html=True)

def page_home():
    top()
    st.markdown('<div class="hero"><h1>בוקר טוב,<br><span style="color:#d9a441">דני</span></h1><p>יש 3 דברים שדורשים טיפול היום</p></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
        <h2>היום בעסק</h2>
        <div class="task"><div class="task-icon red-bg">💬</div><div><div class="task-title">ליד חדש מחכה לתשובה</div><div class="task-sub">התקבל לפני 18 דקות</div></div><div class="arrow">›</div></div>
        <div class="task"><div class="task-icon gold-bg">₪</div><div><div class="task-title">הצעת מחיר פתוחה</div><div class="task-sub">נשלחה לפני יומיים</div></div><div class="arrow">›</div></div>
        <div class="task"><div class="task-icon green-bg">🛒</div><div><div class="task-title">אירוע קרוב דורש קניות</div><div class="task-sub">חינה משפחתית — 31.05.24</div></div><div class="arrow">›</div></div>
    </div>
    <div class="grid2">
        <div class="metric"><div class="metric-title">לידים</div><div class="metric-num" style="color:#4ed06f">24</div><div class="metric-note">8 חדשים היום</div></div>
        <div class="metric"><div class="metric-title">אירועים</div><div class="metric-num" style="color:#5b8cff">7</div><div class="metric-note">3 השבוע</div></div>
        <div class="metric"><div class="metric-title">הצעות מחיר</div><div class="metric-num" style="color:#d9a441">12</div><div class="metric-note">5 פתוחות</div></div>
        <div class="metric"><div class="metric-title">קניות וספקים</div><div class="metric-num" style="color:#a56cff">6</div><div class="metric-note">3 רשימות פתוחות</div></div>
    </div>
    <div class="card"><h3>AI WhatsApp</h3><p style="color:#9aa4b2">2 שיחות צריכות אישור שלך</p></div>
    """, unsafe_allow_html=True)

def page_leads():
    top()
    st.markdown('<div class="hero"><h1>לידים</h1><p>כל הפניות החדשות, החמות והממתינות לתשובה.</p></div>', unsafe_allow_html=True)
    leads = [
        ("מור ביטון","חדש","חינה","31.05.24","150 אורחים","מומלץ לשלוח הצעה עכשיו","green"),
        ("דניאל כהן","חם","מצווה","22.06.24","220 אורחים","הלקוח שאל על מחיר וקינוחים","gold"),
        ("רועי לוי","ממתין","חתונה","14.07.24","300 אורחים","לחזור ללקוח, לא נענה להודעה","blue"),
    ]
    for l in leads:
        color_class = {"green":"b-green","gold":"b-gold","blue":"b-blue"}[l[6]]
        st.markdown(f"""
        <div class="lead">
            <div class="lead-head">
                <div>
                    <span class="badge {color_class}">{l[1]}</span>
                    <h2 style="margin:8px 0 4px 0">{l[0]}</h2>
                    <div style="color:#9aa4b2">{l[2]} • {l[3]} • {l[4]}</div>
                </div>
                <div class="avatar">👤</div>
            </div>
            <div class="ai-box">✨ AI המלצה: {l[5]}</div>
            <div class="actions"><div class="action">פתח ליד</div><div class="action">WhatsApp</div></div>
        </div>
        """, unsafe_allow_html=True)

def page_events():
    top()
    st.markdown('<div class="hero"><h1>אירועים</h1><p>אירועים קרובים ודורשי טיפול.</p></div>', unsafe_allow_html=True)
    for day, title, status, color in [
        ("12", "משפחת ביטון — חינה", "קניות לא סגורות", "gold"),
        ("12", "משפחת כהן — שבת חתן", "מוכן", "green"),
        ("20", "אירוע חברה", "דורש טיפול", "red"),
    ]:
        cls = {"gold":"gold-bg","green":"green-bg","red":"red-bg"}[color]
        st.markdown(f"""
        <div class="lead">
            <div class="lead-head">
                <div class="task-icon {cls}">{day}</div>
                <div>
                    <h2 style="margin:0">{title}</h2>
                    <div style="color:#9aa4b2">{status}</div>
                </div>
                <div class="arrow">›</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

def page_shopping():
    top()
    st.markdown('<div class="hero"><h1>קניות</h1><p>חישוב לפי כמות, מחיר מוצר ותפריט.</p></div>', unsafe_allow_html=True)
    st.selectbox("בחר אירוע", ["חינה משפחת ביטון — 31.05.2026", "שבת חתן משפחת כהן"])
    st.markdown("""
    <div class="grid2">
        <div class="metric"><div class="metric-title">מחיר ללקוח</div><div class="metric-num" style="color:#d9a441">₪8,400</div></div>
        <div class="metric"><div class="metric-title">עלות קניות</div><div class="metric-num" style="color:#a56cff">₪2,450</div></div>
    </div>
    """, unsafe_allow_html=True)
    df = pd.DataFrame([
        ["אורז פרסי","12 ק״ג","₪8.90","חסר"],
        ["עגבניות","18 ק״ג","₪7.50","הוזמן"],
        ["שתייה","30 יח׳","₪5.90","נקנה"],
        ["בצל יבש","10 ק״ג","₪8.90","לבדיקה"],
    ], columns=["מוצר","כמות","מחיר","סטטוס"])
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.markdown('<div class="card"><h3>תובנות AI</h3><p style="color:#ffe6aa">מחיר העגבניות עלה ב־18%. יש 2 מוצרים חסרים לפני סגירה.</p></div>', unsafe_allow_html=True)

def page_ai():
    top()
    st.markdown('<div class="hero"><h1>AI WhatsApp</h1><p>השיחה מנוהלת לפי שיטת המכירה שלך.</p></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
        <h2>שיחת לקוח</h2>
        <div class="chat-client">שלום, אני מתכננת חינה ל־150 איש. אפשר לקבל הצעה?</div>
        <div class="chat-ai">בשמחה 🙏 כדי להתאים לך הצעה מדויקת, אשאל כמה פרטים: איפה האירוע, באיזו שעה, ומה הכי חשוב לך שיהיה?</div>
        <div class="chat-client">האירוע בגן אירועים בפתח תקווה, מתחיל ב־19:00 בערב.</div>
        <div class="chat-ai">מעולה. חשוב לי להבין אם את מחפשת יותר סגנון מכובד ושפע, או משהו קליל ומדויק?</div>
    </div>
    <div class="card">
        <h3>אבחון מכירה</h3>
        <div class="task"><div class="task-icon green-bg">✓</div><div><div class="task-title">מה חשוב ללקוח</div><div class="task-sub">שפע, סדר, מינימום התעסקות</div></div></div>
        <div class="task"><div class="task-icon red-bg">♡</div><div><div class="task-title">הכאב המרכזי</div><div class="task-sub">פחד מחוסר אוכל והתעסקות ביום האירוע</div></div></div>
    </div>
    """, unsafe_allow_html=True)
    st.text_area("תשובה מוצעת", "תודה מור 🙏 אנחנו דואגים שהכיבוד יגיע מסודר, פרוס בזמן, בשפע, עם כתובת וליווי מלא — כדי שאת תגיעי לאירוע כאורחת.", height=130)
    st.button("שלח ללקוח")
    st.button("העבר אליי")
    st.button("עצור AI לשיחה זו")

def page_more():
    top()
    st.markdown('<div class="hero"><h1>עוד</h1><p>מסכים נוספים לבדיקה.</p></div>', unsafe_allow_html=True)
    st.button("הצעת מחיר", on_click=set_page, args=("הצעת מחיר",), key="more_quote")
    st.button("תפריטים", on_click=set_page, args=("תפריטים",), key="more_menus")
    st.button("הגדרות AI", on_click=set_page, args=("הגדרות AI",), key="more_settings")
    st.button("פרופיל עסק", on_click=set_page, args=("פרופיל עסק",), key="more_profile")

def simple_page(title, subtitle, body):
    top()
    st.markdown(f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="card">{body}</div>', unsafe_allow_html=True)

page = st.session_state.page
if page == "בית":
    page_home()
elif page == "לידים":
    page_leads()
elif page == "אירועים":
    page_events()
elif page == "קניות":
    page_shopping()
elif page == "AI WhatsApp":
    page_ai()
elif page == "עוד":
    page_more()
elif page == "הצעת מחיר":
    simple_page("הצעת מחיר", "טיוטה לאישור לפני שליחה.", "<h3>מחיר ללקוח: ₪8,400</h3><p>ה־AI מכין טיוטה, אתה מאשר לפני שליחה.</p>")
elif page == "תפריטים":
    simple_page("תפריטים", "ניהול תפריטים מאושרים.", "<h3>חינה פרימיום</h3><p>AI רשאי להמליץ. אסור לשנות מחיר או מנות.</p>")
elif page == "הגדרות AI":
    simple_page("הגדרות AI", "מה אוטומטי ומה דורש אישור.", "<h3>אוטומטי: שיחות, לידים, אירועים, קניות</h3><h3>דורש אישור: תפריטים, הצעות מחיר, בקשות מיוחדות</h3>")
elif page == "פרופיל עסק":
    simple_page("פרופיל עסק", "מקור האמת של העסק.", "<h3>לוגו / תמונת פרופיל</h3><p>כאן יוגדרו פרטי העסק, אזורים, טון והבטחות שירות.</p>")
else:
    page_home()

nav_buttons()
