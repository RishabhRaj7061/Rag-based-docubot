
import os
import html
from typing import Any

import requests
import streamlit as st

# ----------------------------- Configuration -----------------------------

_DEFAULT_API_URL = "https://rag-based-docubot-7krr.onrender.com"


def _get_api_url():
    env_url = os.getenv("DOCUBOT_API_URL")
    if env_url:
        return env_url.rstrip("/")

    try:
        secret_url = st.secrets.get("DOCUBOT_API_URL")
        if secret_url:
            return str(secret_url).rstrip("/")
    except Exception:
        pass

    return _DEFAULT_API_URL


_URL = _get_api_url()
REQUEST_TIMEOUT = 180

st.set_page_config(
    page_title="DocuBot | Document AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------- Styling ------------------------------------

st.markdown(
    """
    <style>
      @import url(
        'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap'
      );

      html, body, [class*="css"] {
          font-family: 'DM Sans', sans-serif;
      }

      .stApp {
          background: #0b1020;
          color: #edf2ff;
      }

      [data-testid="stSidebar"] {
          background: #10172a;
          border-right: 1px solid #26314b;
      }

      [data-testid="stSidebar"] > div {
          padding-top: 1.4rem;
      }

      .brand {
          display: flex;
          align-items: center;
          gap: 12px;
          margin-bottom: 6px;
      }

      .brand-icon {
          width: 44px;
          height: 44px;
          display: flex;
          align-items: center;
          justify-content: center;
          border-radius: 14px;
          background: linear-gradient(135deg, #7c5cff, #24c8a5);
          font-size: 24px;
      }

      .brand-title {
          font-family: 'Manrope', sans-serif;
          font-size: 28px;
          font-weight: 800;
          letter-spacing: -1px;
      }

      .muted {
          color: #9aa8c5;
      }

      .hero {
          padding: 28px 30px;
          border: 1px solid #26314b;
          border-radius: 22px;
          background:
              linear-gradient(
                  120deg,
                  rgba(124, 92, 255, .18),
                  rgba(36, 200, 165, .08)
              ),
              #111a2e;
          margin-bottom: 22px;
      }

      .hero h1 {
          font-family: 'Manrope', sans-serif;
          font-size: 32px;
          margin: 0 0 8px 0;
          color: #f6f8ff;
      }

      .hero p {
          color: #aebbd5;
          margin: 0;
          font-size: 15px;
      }

      .section-label {
          color: #9eadd0;
          font-size: 12px;
          font-weight: 700;
          letter-spacing: 1.4px;
          text-transform: uppercase;
          margin: 12px 0 10px;
      }

      .metric {
          background: #121c31;
          border: 1px solid #283653;
          padding: 15px 16px;
          border-radius: 15px;
      }

      .metric-label {
          color: #9eacc8;
          font-size: 12px;
      }

      .metric-value {
          color: #f5f7ff;
          font-size: 22px;
          font-weight: 800;
          margin-top: 4px;
      }

      .doc-card {
          background: #121c31;
          border: 1px solid #283653;
          padding: 13px 14px;
          border-radius: 13px;
          margin: 8px 0;
      }

      .stButton > button {
          border-radius: 11px;
          font-weight: 600;
          min-height: 38px;
      }

      .stTextInput input,
      .stTextArea textarea,
      [data-baseweb="select"] > div {
          background-color: #121c31 !important;
          border-color: #2a3856 !important;
          border-radius: 12px !important;
      }

      [data-testid="stChatMessage"] {
          border: 1px solid #263550;
          border-radius: 16px;
          background: #111a2c;
      }

      .stAlert {
          border-radius: 12px;
      }


      /* --- Contrast fixes: readable text everywhere on dark theme --- */
      .stApp, .stApp p, .stApp li, .stApp span, .stApp label,
      [data-testid="stSidebar"], [data-testid="stSidebar"] p,
      [data-testid="stSidebar"] span, [data-testid="stSidebar"] label,
      [data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] p,
      [data-testid="stChatMessage"], [data-testid="stChatMessage"] p,
      [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
      .brand-title, .doc-card, .metric {
          color: #edf2ff !important;
      }
      [data-testid="stHeader"] { background: #0b1020 !important; }
      [data-testid="stBottom"], [data-testid="stBottom"] > div {
          background: #0b1020 !important;
      }
      [data-testid="stChatInput"] {
          background: #121c31 !important;
          border: 1px solid #2a3856 !important;
          border-radius: 14px !important;
      }
      [data-testid="stChatInput"] textarea {
          color: #f5f7ff !important;
          caret-color: #24c8a5 !important;
          background: transparent !important;
      }
      [data-testid="stChatInput"] textarea::placeholder { color: #9aa8c5 !important; }
      .stButton > button, .stButton > button p {
          background: #1a2742 !important;
          color: #edf2ff !important;
          border: 1px solid #2a3856 !important;
      }
      .stButton > button:hover { background: #22345c !important; }
      .stButton > button:disabled, .stButton > button:disabled p {
          background: #141d33 !important;
          color: #7e8db0 !important;
      }
      .stTextInput input, .stTextArea textarea {
          color: #f5f7ff !important;
          caret-color: #24c8a5 !important;
      }
      [data-baseweb="select"] > div, [data-baseweb="select"] span,
      [data-baseweb="popover"], [data-baseweb="menu"], [data-baseweb="menu"] li {
          background-color: #121c31 !important;
          color: #edf2ff !important;
      }
      div[data-testid="stFileUploader"] section,
      div[data-testid="stFileUploader"] small,
      div[data-testid="stFileUploader"] span {
          color: #c6d2ea !important;
          white-space: normal !important;
          overflow-wrap: anywhere;
      }
      [data-testid="stExpander"] summary,
      [data-testid="stExpander"] p { color: #edf2ff !important; }
      [data-testid="stSidebar"] { display: none !important; }
        .stApp { background: linear-gradient(135deg,#ffffff,#f5f5f7 55%,#e8e8ed) !important; color:#3b2314 !important; animation: beigeShift 12s ease-in-out infinite alternate; }
        @keyframes beigeShift { from { background-position:0% 50%; } to { background-position:100% 50%; } }
        .stApp h1, .stApp h2, .stApp h3 { color:#3b2314 !important; background: linear-gradient(90deg,transparent,rgba(210,164,105,.55),transparent); background-size:200% 45%; background-repeat:no-repeat; background-position:0 88%; animation: textSweep 3.5s ease-in-out infinite, fadeUp .8s ease both; }
        @keyframes textSweep { 0% { background-position:120% 88%; } 100% { background-position:-120% 88%; } }
        @keyframes fadeUp { from { opacity:0; transform:translateY(14px); } to { opacity:1; transform:none; } }
        .stApp h1::after { content:' ✋'; display:inline-block; transform-origin:70% 70%; animation: handWave 1.8s ease-in-out infinite; }
        @keyframes handWave { 0%,100% { transform:rotate(0deg); } 20% { transform:rotate(18deg); } 40% { transform:rotate(-10deg); } 60% { transform:rotate(14deg); } 80% { transform:rotate(-6deg); } }
        .stButton > button { background:linear-gradient(135deg,#0071e3,#0066cc) !important; color:#f7ecd9 !important; border:1px solid #8a5a2b !important; border-radius:999px !important; transition:transform .25s ease, box-shadow .25s ease !important; }
        .stButton > button:hover { transform:translateY(-2px) scale(1.01); box-shadow:0 10px 24px rgba(59,35,20,.35) !important; }
        [data-testid="stFileUploaderDropzone"] { background:#fff8ec !important; border:2px dashed #8a5a2b !important; border-radius:18px !important; }
        [data-testid="stVerticalBlockBorderWrapper"] { background:rgba(255,248,236,.72) !important; border:1px solid #d8bd93 !important; border-radius:20px !important; animation:fadeUp .9s ease both; }
        @media (prefers-reduced-motion: reduce) { .stApp, .stApp h1, .stApp h1::after { animation:none !important; } }
        [data-testid="stSidebarCollapseButton"], [data-testid="stSidebarCollapsedControl"], [data-testid="stSidebarResizeHandle"] { display: none !important; }
        [data-testid="stSidebar"] { transform: none !important; transition: none !important; }
      [data-testid="stSidebar"] * { overflow-wrap: anywhere; }


      /* --- Animated + clean polish --- */
      @keyframes fadeUp { from {opacity:0; transform:translateY(14px)} to {opacity:1; transform:none} }
      @keyframes gradientShift { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }
      @keyframes floaty { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-4px)} }
      @keyframes pulseDot { 0%{box-shadow:0 0 0 0 rgba(36,200,165,.55)} 70%{box-shadow:0 0 0 8px rgba(36,200,165,0)} 100%{box-shadow:0 0 0 0 rgba(36,200,165,0)} }
      .hero, .metric, .doc-card, [data-testid="stChatMessage"] { animation: fadeUp .55s ease both; }
      .metric { transition: transform .25s ease, border-color .25s ease, box-shadow .25s ease; }
      .metric:hover { transform: translateY(-4px); border-color:#24c8a5; box-shadow:0 12px 28px rgba(0,0,0,.35); }
      .doc-card { transition: border-color .25s ease, transform .25s ease; }
      .doc-card:hover { border-color:#7c5cff; transform: translateY(-2px); }
      .hero {
          background: linear-gradient(120deg, rgba(124,92,255,.28), rgba(36,200,165,.16), rgba(124,92,255,.10), #111a2e);
          background-size: 220% 220%;
          animation: fadeUp .55s ease both, gradientShift 9s ease infinite;
          box-shadow: 0 18px 40px rgba(0,0,0,.30);
      }
      .brand-icon { animation: floaty 3.2s ease-in-out infinite; box-shadow:0 10px 24px rgba(124,92,255,.35); }
      .stButton > button { transition: transform .18s ease, background .18s ease, box-shadow .18s ease !important; }
      .stButton > button:hover { transform: translateY(-2px); box-shadow:0 8px 20px rgba(0,0,0,.30); }
      .stButton > button:active { transform: translateY(0) scale(.98); }
      div[data-testid="stFileUploader"] { transition: border-color .25s ease, background .25s ease; }
      div[data-testid="stFileUploader"]:hover { border-color:#24c8a5; background:#14213c; }
      [data-testid="stChatInput"] { transition: border-color .25s ease, box-shadow .25s ease; }
      [data-testid="stChatInput"]:focus-within { border-color:#24c8a5 !important; box-shadow:0 0 0 3px rgba(36,200,165,.18); }
      [data-testid="stSidebar"] { box-shadow: 8px 0 28px rgba(0,0,0,.22); }
      ::-webkit-scrollbar { width:9px; height:9px; }
      ::-webkit-scrollbar-thumb { background:#2a3856; border-radius:99px; }
      ::-webkit-scrollbar-thumb:hover { background:#3c4b6c; }
      @media (prefers-reduced-motion: reduce) { * { animation:none !important; transition:none !important; } }


      /* --- Cinematic multi-colour redesign --- */
      @keyframes aurora { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }
      @keyframes glowPulse { 0%,100%{box-shadow:0 0 24px rgba(124,92,255,.35)} 50%{box-shadow:0 0 44px rgba(36,200,165,.45)} }
      .stApp {
          background:
            radial-gradient(900px 500px at 8% -10%, rgba(124,92,255,.35), transparent 60%),
            radial-gradient(800px 480px at 95% 0%, rgba(255,92,168,.22), transparent 60%),
            radial-gradient(900px 600px at 50% 115%, rgba(36,200,165,.20), transparent 60%),
            linear-gradient(160deg,#070a18 0%,#0b1026 45%,#0a1428 100%) !important;
          background-size:180% 180%;
          animation: aurora 16s ease infinite;
      }
      [data-testid="stSidebar"] {
          background: linear-gradient(180deg,#141033 0%,#0d1b33 55%,#06231f 130%) !important;
          border-right:1px solid rgba(124,92,255,.45) !important;
      }
      .brand-title {
          background:linear-gradient(90deg,#a78bfa,#22d3ee,#34d399,#f472b6);
          -webkit-background-clip:text; background-clip:text; color:transparent !important;
      }
      .hero {
          border:1px solid rgba(167,139,250,.55) !important;
          background:linear-gradient(120deg,rgba(124,92,255,.38),rgba(34,211,238,.18),rgba(244,114,182,.22),rgba(52,211,153,.16)) !important;
          background-size:240% 240% !important;
          animation: fadeUp .55s ease both, aurora 8s ease infinite, glowPulse 5s ease-in-out infinite !important;
          backdrop-filter: blur(10px);
      }
      .hero h1 {
          background:linear-gradient(90deg,#ffffff,#a5f3fc,#fbcfe8);
          -webkit-background-clip:text; background-clip:text; color:transparent !important;
          text-shadow:none; letter-spacing:-.5px;
      }
      /* Each metric card its own colour */
      div[data-testid="column"]:nth-of-type(1) .metric { border-top:4px solid #a78bfa !important; background:linear-gradient(160deg,rgba(124,92,255,.28),#121c31 65%) !important; }
      div[data-testid="column"]:nth-of-type(2) .metric { border-top:4px solid #34d399 !important; background:linear-gradient(160deg,rgba(52,211,153,.26),#121c31 65%) !important; }
      div[data-testid="column"]:nth-of-type(3) .metric { border-top:4px solid #f472b6 !important; background:linear-gradient(160deg,rgba(244,114,182,.26),#121c31 65%) !important; }
      .metric-value { text-shadow:0 2px 18px rgba(255,255,255,.18); }
      .doc-card { background:linear-gradient(150deg,rgba(34,211,238,.16),rgba(124,92,255,.14),#121c31 70%) !important; border-color:rgba(34,211,238,.45) !important; }
      .section-label { color:#67e8f9 !important; }
      .muted { color:#b8c4de !important; }
      .stButton > button {
          background:linear-gradient(120deg,#7c5cff,#2563eb) !important;
          border:none !important; color:#fff !important;
      }
      .stButton > button:hover { background:linear-gradient(120deg,#9333ea,#0891b2) !important; }
      .stButton > button:disabled { background:#1e293b !important; color:#94a3b8 !important; }
      div[data-testid="stFileUploader"] {
          background:linear-gradient(150deg,rgba(52,211,153,.14),rgba(34,211,238,.10),#101a30) !important;
          border:1.5px dashed #34d399 !important;
      }
      [data-testid="stChatMessage"] { backdrop-filter:blur(8px); }
      [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
          background:linear-gradient(140deg,rgba(37,99,235,.34),rgba(124,92,255,.22)) !important;
          border-color:rgba(96,165,250,.6) !important;
      }
      [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
          background:linear-gradient(140deg,rgba(52,211,153,.24),rgba(244,114,182,.14)) !important;
          border-color:rgba(52,211,153,.55) !important;
      }
      [data-testid="stChatInput"] {
          background:linear-gradient(120deg,#151038,#0b2233) !important;
          border:1px solid rgba(167,139,250,.65) !important;
          box-shadow:0 10px 34px rgba(0,0,0,.45), 0 0 22px rgba(124,92,255,.22) !important;
      }
      [data-baseweb="select"] > div { border-color:rgba(244,114,182,.5) !important; }
      ::-webkit-scrollbar-thumb { background:linear-gradient(180deg,#7c5cff,#0891b2,#34d399) !important; }


      .metric-purple { border-top:4px solid #a78bfa !important; background:linear-gradient(160deg,rgba(124,92,255,.38),#121c31 65%) !important; }
      .metric-green { border-top:4px solid #34d399 !important; background:linear-gradient(160deg,rgba(52,211,153,.36),#121c31 65%) !important; }
      .metric-pink { border-top:4px solid #f472b6 !important; background:linear-gradient(160deg,rgba(244,114,182,.36),#121c31 65%) !important; }


      /* --- Light + dark combination --- */
      .stApp {
          background:
            radial-gradient(800px 420px at 90% -10%, rgba(244,114,182,.28), transparent 60%),
            radial-gradient(760px 420px at 0% 0%, rgba(124,92,255,.24), transparent 60%),
            radial-gradient(820px 520px at 50% 115%, rgba(52,211,153,.22), transparent 60%),
            linear-gradient(160deg,#fdfbf7 0%,#f3f0ff 48%,#e8fbf4 100%) !important;
          color:#17203a !important;
      }
      .stApp p, .stApp li, .stApp span, .stApp label,
      [data-testid="stMarkdownContainer"], [data-testid="stMarkdownContainer"] p,
      [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
          color:#26314d !important;
      }
      [data-testid="stHeader"] { background:rgba(253,251,247,.85) !important; backdrop-filter:blur(8px); }
      [data-testid="stBottom"], [data-testid="stBottom"] > div { background:rgba(253,251,247,.92) !important; }
      /* Dark sidebar stays cinematic */
      [data-testid="stSidebar"] {
          background:linear-gradient(180deg,#17113a 0%,#0d1b33 58%,#06302a 130%) !important;
      }
      [data-testid="stSidebar"] p, [data-testid="stSidebar"] span,
      [data-testid="stSidebar"] label, [data-testid="stSidebar"] li { color:#edf2ff !important; }
      /* Hero: dark cinematic banner on light page */
      .hero { color:#fff !important; }
      .hero p { color:#dbe7ff !important; }
      .hero .section-label { color:#67e8f9 !important; }
      /* Pastel light cards with dark text */
      .metric { color:#17203a !important; box-shadow:0 14px 32px rgba(80,70,160,.14); }
      .metric-label { color:#5b6b8c !important; }
      .metric-value { color:#17203a !important; text-shadow:none; }
      .metric-purple { background:linear-gradient(160deg,#ede9fe,#ffffff 72%) !important; }
      .metric-green { background:linear-gradient(160deg,#d1fae5,#ffffff 72%) !important; }
      .metric-pink { background:linear-gradient(160deg,#fce7f3,#ffffff 72%) !important; }
      .doc-card { background:linear-gradient(150deg,#ffffff,#eef6ff) !important; color:#17203a !important; border-color:#c7d7f5 !important; box-shadow:0 10px 26px rgba(80,70,160,.10); }
      .doc-card .muted, .muted { color:#64748f !important; }
      [data-testid="stSidebar"] .doc-card { background:linear-gradient(150deg,rgba(34,211,238,.20),rgba(124,92,255,.18),#141d33) !important; color:#edf2ff !important; }
      [data-testid="stSidebar"] .muted { color:#b8c4de !important; }
      .section-label { color:#7c5cff !important; }
      /* Chat: light bubbles, dark text; user tinted blue, assistant tinted green */
      [data-testid="stChatMessage"] { color:#17203a !important; box-shadow:0 10px 26px rgba(80,70,160,.10); }
      [data-testid="stChatMessage"] p { color:#26314d !important; }
      [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
          background:linear-gradient(140deg,#dbeafe,#ede9fe) !important; border-color:#93c5fd !important;
      }
      [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
          background:linear-gradient(140deg,#ffffff,#d1fae5) !important; border-color:#6ee7b7 !important;
      }
      /* Chat input: white with dark text */
      [data-testid="stChatInput"] {
          background:#ffffff !important; border:1.5px solid #c4b5fd !important;
          box-shadow:0 14px 34px rgba(80,70,160,.16) !important;
      }
      [data-testid="stChatInput"] textarea { color:#17203a !important; caret-color:#7c5cff !important; }
      [data-testid="stChatInput"] textarea::placeholder { color:#8a97b5 !important; }
      [data-testid="stExpander"] summary, [data-testid="stExpander"] p { color:#26314d !important; }
      .stAlert { color:#17203a !important; }


      /* --- Bubble button effects --- */
      @keyframes bubbleRise { 0%{transform:translateY(0) scale(.6); opacity:0} 25%{opacity:.9} 100%{transform:translateY(-46px) scale(1.15); opacity:0} }
      @keyframes bubbleFloat { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-6px)} }
      @keyframes jelly { 0%{transform:scale(1,1)} 30%{transform:scale(1.06,.92)} 50%{transform:scale(.96,1.05)} 70%{transform:scale(1.02,.98)} 100%{transform:scale(1,1)} }
      .stButton > button {
          position:relative !important; overflow:hidden !important;
          border-radius:999px !important;
          box-shadow:0 10px 24px rgba(124,92,255,.35), inset 0 2px 6px rgba(255,255,255,.45), inset 0 -6px 12px rgba(0,0,0,.18) !important;
          animation:bubbleFloat 3.4s ease-in-out infinite;
      }
      .stButton > button::before, .stButton > button::after {
          content:""; position:absolute; border-radius:50%;
          background:radial-gradient(circle at 32% 30%, rgba(255,255,255,.95), rgba(255,255,255,.18) 55%, transparent 72%);
          pointer-events:none; opacity:0;
      }
      .stButton > button::before { width:22px; height:22px; left:16%; bottom:4px; }
      .stButton > button::after { width:14px; height:14px; right:18%; bottom:2px; }
      .stButton > button:hover { animation:jelly .55s ease both; }
      .stButton > button:hover::before { animation:bubbleRise 1.1s ease-out infinite; }
      .stButton > button:hover::after { animation:bubbleRise 1.1s ease-out .35s infinite; }
      .stButton > button:active { transform:scale(.94) !important; }
      /* Bubble chat messages */
      [data-testid="stChatMessage"] { border-radius:22px !important; position:relative; }
      [data-testid="stChatMessage"]:hover { transform:translateY(-2px); transition:transform .25s ease; }
      /* Floating background bubbles */
      .stApp::before, .stApp::after {
          content:""; position:fixed; border-radius:50%; pointer-events:none; z-index:0;
          background:radial-gradient(circle at 32% 30%, rgba(255,255,255,.85), rgba(167,139,250,.22) 55%, transparent 72%);
      }
      .stApp::before { width:130px; height:130px; right:5%; top:12%; animation:bubbleFloat 6s ease-in-out infinite; opacity:.55; }
      .stApp::after { width:84px; height:84px; left:26%; bottom:9%; animation:bubbleFloat 7.5s ease-in-out infinite reverse; opacity:.45; }
      div[data-testid="stFileUploader"] { border-radius:22px !important; }
      [data-testid="stChatInput"] { border-radius:999px !important; }


      /* --- 3D bubble press effect --- */
      .stButton > button {
          transform-style:preserve-3d;
          box-shadow:0 7px 0 #4c1d95, 0 14px 28px rgba(76,29,149,.38), inset 0 3px 7px rgba(255,255,255,.55), inset 0 -8px 14px rgba(0,0,0,.22) !important;
          transition:transform .12s ease, box-shadow .12s ease !important;
      }
      .stButton > button:hover {
          transform:translateY(-3px) scale(1.03) !important;
          box-shadow:0 10px 0 #4c1d95, 0 20px 36px rgba(76,29,149,.42), inset 0 3px 7px rgba(255,255,255,.6), inset 0 -8px 14px rgba(0,0,0,.22) !important;
      }
      .stButton > button:active {
          transform:translateY(6px) scale(.97) !important;
          box-shadow:0 1px 0 #4c1d95, 0 6px 14px rgba(76,29,149,.35), inset 0 4px 12px rgba(0,0,0,.28) !important;
      }
      .metric, .doc-card { transform-style:preserve-3d; }
      .metric:hover { transform:translateY(-6px) rotateX(4deg) rotateY(-3deg) !important; }
      .doc-card:hover { transform:translateY(-3px) rotateX(2deg) !important; }
      [data-testid="stChatInput"] { box-shadow:0 6px 0 rgba(167,139,250,.55), 0 18px 36px rgba(80,70,160,.20) !important; }
      [data-testid="stChatInput"]:focus-within { transform:translateY(2px); box-shadow:0 3px 0 rgba(167,139,250,.55), 0 12px 28px rgba(80,70,160,.20) !important; }


      /* --- Readability fixes: hero + info boxes --- */
      .hero {
          background:linear-gradient(120deg,#2e1065 0%,#1e3a8a 45%,#831843 80%,#064e3b 115%) !important;
          background-size:220% 220% !important;
      }
      .hero h1 { color:#ffffff !important; -webkit-text-fill-color:#ffffff; background:none !important; }
      .hero p { color:#e0e7ff !important; }
      .hero .section-label { color:#67e8f9 !important; }
      [data-testid="stAlert"] {
          background:linear-gradient(140deg,#ede9fe,#dbeafe) !important;
          border:1px solid #a78bfa !important; border-radius:16px !important;
      }
      [data-testid="stAlert"] p, [data-testid="stAlert"] span,
      [data-testid="stAlert"] div { color:#26314d !important; }


      /* Button text blends into button, no dark box behind label */
      .stButton > button p, .stButton > button span, .stButton > button div {
          background:transparent !important;
          color:#ffffff !important;
          margin:0 !important; padding:0 !important;
          box-shadow:none !important;
      }
      .stButton > button:disabled p { color:#cbd5e1 !important; background:transparent !important; }


      /* --- All text easily visible: dark on light, bright on dark --- */
      .stApp h1, .stApp h2, .stApp h3, .stApp h4,
      .stApp p, .stApp li, .stApp label, .stApp span,
      [data-testid="stMarkdownContainer"] *, [data-testid="stCaptionContainer"] * {
          color:#1c2745 !important;
      }
      .hero h1 { color:#ffffff !important; -webkit-text-fill-color:#ffffff; }
      .hero p { color:#eef2ff !important; }
      .hero .section-label { color:#a5f3fc !important; }
      .stButton > button, .stButton > button p, .stButton > button span { color:#ffffff !important; }
      [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3,
      [data-testid="stSidebar"] p, [data-testid="stSidebar"] li,
      [data-testid="stSidebar"] label, [data-testid="stSidebar"] span,
      [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] *,
      [data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {
          color:#f1f5ff !important;
      }
      [data-testid="stSidebar"] .section-label { color:#a5f3fc !important; }
      [data-testid="stSidebar"] .muted { color:#cbd5f5 !important; }
      .brand-title { color:transparent !important; -webkit-text-fill-color:transparent; }
      .metric-label { color:#475569 !important; font-weight:700; }
      .metric-value { color:#111827 !important; }
      .muted { color:#475569 !important; }
      [data-testid="stChatMessage"] p, [data-testid="stChatMessage"] span { color:#1c2745 !important; }
      [data-testid="stAlert"] * { color:#1c2745 !important; }
      div[data-testid="stFileUploader"] small, div[data-testid="stFileUploader"] span { color:#e2e8f0 !important; }


      /* Final: alert/info box + button label outline */
      [data-testid="stAlert"], [data-testid="stAlert"] > div,
      [data-testid="stNotification"], [data-testid="stNotification"] > div,
      div[data-baseweb="notification"], div[data-baseweb="notification"] > div {
          background:linear-gradient(140deg,#ede9fe,#dbeafe) !important;
          background-color:#e6e2ff !important;
          border:1px solid #a78bfa !important; border-radius:16px !important;
          color:#1c2745 !important;
      }
      [data-testid="stAlert"] *, [data-testid="stNotification"] *,
      div[data-baseweb="notification"] * {
          background:transparent !important; color:#1c2745 !important;
      }
      .stButton > button *, .stButton > button p, .stButton > button span, .stButton > button div {
          border:none !important; outline:none !important; box-shadow:none !important;
          background:transparent !important; color:#ffffff !important;
      }


      /* Sidebar status box: dark green, white readable text */
      [data-testid="stSidebar"] [data-testid="stAlert"],
      [data-testid="stSidebar"] [data-testid="stAlert"] > div,
      [data-testid="stSidebar"] div[data-baseweb="notification"],
      [data-testid="stSidebar"] div[data-baseweb="notification"] > div {
          background:linear-gradient(140deg,#064e3b,#065f46) !important;
          background-color:#064e3b !important;
          border:1px solid #34d399 !important;
      }
      [data-testid="stSidebar"] [data-testid="stAlert"] *,
      [data-testid="stSidebar"] div[data-baseweb="notification"] * {
          background:transparent !important; color:#ffffff !important;
      }


      /* Document chat: light background, dark text */
      [data-testid="stChatMessage"] {
          background:#ffffff !important; background-color:#ffffff !important;
          border:1.5px solid #c7d7f5 !important; color:#17203a !important;
      }
      [data-testid="stChatMessage"] *, [data-testid="stChatMessage"] p,
      [data-testid="stChatMessage"] span, [data-testid="stChatMessage"] li,
      [data-testid="stChatMessage"] div {
          background:transparent !important; color:#17203a !important;
      }
      [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
          background:linear-gradient(140deg,#dbeafe,#ede9fe) !important;
      }
      [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
          background:linear-gradient(140deg,#ffffff,#d1fae5) !important;
      }
      [data-testid="stExpander"], [data-testid="stExpander"] > div,
      [data-testid="stExpander"] details, [data-testid="stExpander"] summary {
          background:#ffffff !important; color:#17203a !important;
          border-color:#c7d7f5 !important;
      }
      [data-testid="stExpander"] * { background:transparent !important; color:#26314d !important; }

      footer, #MainMenu {
          visibility: hidden;
      }

      div[data-testid="stFileUploader"] {
          background: #121c31;
          border: 1px dashed #3c4b6c;
          border-radius: 14px;
          padding: 12px;
      }
        /* Chat input: white typed text on dark background (final override) */     [data-testid="stChatInput"],     [data-testid="stChatInput"] > div,     [data-testid="stChatInput"] div[data-baseweb="textarea"],     [data-testid="stChatInput"] div[data-baseweb="base-input"] {         background:#121c31 !important; background-color:#121c31 !important;     }     [data-testid="stChatInput"] textarea {         background:transparent !important;         color:#ffffff !important; -webkit-text-fill-color:#ffffff !important;         caret-color:#ffffff !important;     }     [data-testid="stChatInput"] textarea::placeholder {         color:#cbd5f5 !important; -webkit-text-fill-color:#cbd5f5 !important; opacity:1 !important;     }     [data-testid="stChatInput"] button { color:#ffffff !important; }     </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- API helpers --------------------------------


def api_request(method: str, path: str, **kwargs: Any) -> Any:
    """Send an API request and return its JSON response."""
    kwargs.setdefault("timeout", REQUEST_TIMEOUT)

    response = requests.request(
        method,
        f"{_URL}{path}",
        **kwargs,
    )
    response.raise_for_status()

    if not response.content:
        return {}

    return response.json()


def fetch_documents() -> list[dict]:
    """Load document metadata from the backend."""
    data = api_request("GET", "/documents")

    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        for key in ("documents", "items", "data"):
            if isinstance(data.get(key), list):
                return data[key]

    return []


def display_name(doc: dict) -> str:
    return str(
        doc.get("filename")
        or doc.get("name")
        or doc.get("document_id")
        or "Untitled document"
    )


def document_id(doc: dict) -> str:
    return str(doc.get("document_id") or doc.get("id") or "")


def ensure_state() -> None:
    st.session_state.setdefault("chat_by_document", {})
    st.session_state.setdefault("selected_document_id", "")
    st.session_state.setdefault("selected_for_deletion", set())
    st.session_state.setdefault("api_status", "checking")
    st.session_state.setdefault("delete_confirmation", False)


def toggle_delete_selection(doc_id: str) -> None:
    """Select or deselect a document using its circular control."""
    selected = set(st.session_state["selected_for_deletion"])

    if doc_id in selected:
        selected.remove(doc_id)
    else:
        selected.add(doc_id)

    st.session_state["selected_for_deletion"] = selected
    st.session_state["delete_confirmation"] = False


def clear_current_history() -> None:
    selected_id = st.session_state.get("selected_document_id", "")

    if selected_id:
        st.session_state["chat_by_document"][selected_id] = []


def delete_selected_documents() -> None:
    """Delete selected documents through the backend API."""
    selected_ids = set(st.session_state["selected_for_deletion"])

    if not selected_ids:
        st.warning("Select at least one document first.")
        return

    deleted_ids = []
    failures = []

    for doc_id in selected_ids:
        try:
            api_request("DELETE", f"/documents/{doc_id}")
            deleted_ids.append(doc_id)
        except Exception as exc:
            failures.append(f"{doc_id[:8]}: {exc}")

    # Clear selection only for successfully deleted documents.
    st.session_state["selected_for_deletion"] = (
        selected_ids - set(deleted_ids)
    )

    # Remove chat history for successfully deleted documents.
    for doc_id in deleted_ids:
        st.session_state["chat_by_document"].pop(doc_id, None)

    if st.session_state.get("selected_document_id") in deleted_ids:
        st.session_state["selected_document_id"] = ""

    st.session_state["delete_confirmation"] = False

    if deleted_ids:
        st.success(f"Deleted {len(deleted_ids)} document(s).")

    for failure in failures:
        st.error(f"Could not delete document: {failure}")

    if deleted_ids:
        st.rerun()


ensure_state()

# ----------------------------- Sidebar ------------------------------------

st.markdown('<style>.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:linear-gradient(135deg,#ffffff,#f5f5f7 55%,#e8e8ed)!important;color:#1d1d1f!important}.stApp span,.stApp label{color:#1d1d1f!important}.stButton>button{background:linear-gradient(135deg,#0071e3,#0066cc)!important;color:#f7ecd9!important}.stButton>button *{color:#f7ecd9!important}[data-testid="stFileUploaderDropzone"] *{color:#1d1d1f!important}</style>', unsafe_allow_html=True)
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True
# Dark-mode visibility: no pale text on light cards, alerts or uploader.
if st.session_state.dark_mode:
    st.markdown('<style>body .stApp p,body .stApp li,body .stApp label{color:#f1f5ff!important}body .stApp a{color:#93c5fd!important}body .stApp [data-testid="stAlert"],body .stApp [data-testid="stAlert"]>div{background:#1d2a4d!important;background-color:#1d2a4d!important;border-color:#3b4f7d!important}body .stApp [data-testid="stAlert"] *{color:#f1f5ff!important;background:transparent!important;fill:#f1f5ff!important}body .stApp .metric{background:linear-gradient(150deg,#16213c,#1e2a4a)!important;border-color:#3b4f7d!important}body .stApp .metric .metric-label{color:#c7d2fe!important}body .stApp .metric .metric-value{color:#ffffff!important}body .stApp .doc-row,body .stApp .empty-state{background:#16213c!important;border-color:#3b4f7d!important}body .stApp .doc-row *,body .stApp .empty-state *{color:#e2e8f0!important}body .stApp .doc-row .doc-name{color:#ffffff!important}body .stApp .doc-row .doc-meta,body .stApp .suggested-label{color:#cbd5e1!important}body .stApp [data-testid="stChatMessage"]{background:#16213c!important;background-color:#16213c!important;border-color:#3b4f7d!important;color:#f1f5ff!important}body .stApp [data-testid="stChatMessage"] *{color:#f1f5ff!important;background:transparent!important}body .stApp [data-testid="stExpander"],body .stApp [data-testid="stExpander"] details,body .stApp [data-testid="stExpander"] summary{background:#16213c!important;background-color:#16213c!important;border-color:#3b4f7d!important;color:#f1f5ff!important}body .stApp [data-testid="stExpander"] *{color:#e2e8f0!important;background:transparent!important}body .stApp [data-testid="stFileUploaderDropzone"],body .stApp [data-testid="stFileUploader"] section{background:#0f172a!important;background-color:#0f172a!important;border-color:#3b4f7d!important}body .stApp [data-testid="stFileUploaderDropzone"] *,body .stApp [data-testid="stFileUploader"] small,body .stApp [data-testid="stFileUploader"] span{color:#e2e8f0!important}body .stApp [data-testid="stFileUploader"] button{background:#1e293b!important;color:#ffffff!important;border-color:#475569!important}body .stApp input,body .stApp textarea,body .stApp [data-baseweb="select"]>div{background:#0f172a!important;background-color:#0f172a!important;color:#ffffff!important;border-color:#475569!important}body .stApp input::placeholder,body .stApp textarea::placeholder{color:#a8b6cc!important;opacity:1!important}body .stApp [data-testid="stCaptionContainer"],body .stApp [data-testid="stCaptionContainer"] *{color:#cbd5e1!important}body .stApp [data-testid="stTabs"] button{color:#cbd5e1!important}body .stApp table,body .stApp th,body .stApp td{background:#16213c!important;color:#f1f5ff!important;border-color:#3b4f7d!important}body .stApp code,body .stApp pre{background:#0f172a!important;color:#e2e8f0!important}body .stApp button[kind="secondary"]{background:#1e293b!important;color:#ffffff!important;border-color:#475569!important}body .stApp [data-testid="stToast"],body [role="dialog"],body [data-baseweb="popover"]>div,body [role="listbox"]{background:#16213c!important;background-color:#16213c!important;color:#f1f5ff!important}body [role="dialog"] *,body [data-baseweb="popover"] *,body [role="listbox"] *{color:#f1f5ff!important}body .stApp hr{border-color:#3b4f7d!important}</style>',unsafe_allow_html=True)
_tc1, _tc2 = st.columns([4, 1])
if _tc2.button("🌙 Dark" if not st.session_state.dark_mode else "☀️ Light", key="theme_toggle", use_container_width=True):
    st.session_state.dark_mode = not st.session_state.dark_mode
    st.rerun()
if st.session_state.dark_mode:
    st.markdown('<style>body .stApp [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]){background:#1e2a4a!important;background-color:#1e2a4a!important}body .stApp [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]){background:#12312b!important;background-color:#12312b!important}body .stApp [data-testid="stChatInput"],body .stApp [data-testid="stChatInput"]>div{background:#0f172a!important;background-color:#0f172a!important;border-color:#475569!important}body .stApp [data-testid="stChatInput"] textarea{color:#ffffff!important}body .stApp [data-testid="stVerticalBlockBorderWrapper"]{border-color:#3b4f7d!important}</style>',unsafe_allow_html=True)
st.markdown('<style>.st-key-theme_toggle{position:relative!important;transform:translateY(3.2rem)!important;z-index:999!important;width:auto!important;margin-left:auto!important}.st-key-theme_toggle button{animation:sunMoonBlink 1.2s ease-in-out infinite!important}@keyframes sunMoonBlink{0%,100%{opacity:1;transform:scale(1);box-shadow:0 0 0 rgba(255,183,71,0)}50%{opacity:.55;transform:scale(1.06);box-shadow:0 0 22px rgba(255,183,71,.95)}}</style>', unsafe_allow_html=True)
if st.session_state.dark_mode:
    st.markdown('<style>.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:linear-gradient(135deg,#0d1117,#161b22 55%,#0d1117)!important;color:#f7ecd9!important}.stApp span,.stApp label,.stApp h1,.stApp h2,.stApp h3{color:#f7ecd9!important}[data-testid="stVerticalBlockBorderWrapper"]{background:rgba(59,35,20,.82)!important;border-color:#8a5a2b!important}[data-testid="stFileUploaderDropzone"]{background:#2e1a0c!important}.stButton>button{background:linear-gradient(135deg,#58a6ff,#1f6feb)!important;color:#2e1a0c!important}.stButton>button *{color:#2e1a0c!important}</style>', unsafe_allow_html=True)
st.markdown('<style>[data-testid="stFileUploaderDropzone"]{background:#ffffff!important;border:2px dashed #0071e3!important;border-radius:18px!important}[data-testid="stFileUploaderDropzone"] *{color:#1d1d1f!important;opacity:1!important}[data-testid="stFileUploaderDropzone"] button{background:#0071e3!important;color:#ffffff!important;border:none!important}[data-testid="stFileUploaderDropzone"] button *{color:#ffffff!important}[data-testid="stHeader"] *{color:#1d1d1f!important;fill:#1d1d1f!important}.st-key-theme_toggle button{opacity:1!important}</style>', unsafe_allow_html=True)
st.markdown('<style>.stApp h1{display:inline-block;max-width:100%;white-space:nowrap;overflow:hidden;vertical-align:bottom;border-right:3px solid #58a6ff;animation:heroTyping 3.5s steps(42,end) .3s both,caretBlink .8s step-end infinite}@keyframes heroTyping{from{width:0}to{width:100%}}@keyframes caretBlink{0%,100%{border-color:#58a6ff}50%{border-color:transparent}}@media (max-width:700px){.stApp h1{white-space:normal;animation:none;border-right:none}}</style>', unsafe_allow_html=True)
if st.session_state.dark_mode:
    st.markdown('<style>.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"],[data-testid="stHeader"]{background:#0d1117!important;background-image:none!important}.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp span,.stApp label,.stApp small{color:#e6edf3!important;opacity:1!important}.stButton>button{color:#fff!important}.stButton>button *{color:#fff!important}.stButton>button:disabled{opacity:.85!important}[data-testid="stFileUploaderDropzone"] button{background:#1f6feb!important;color:#fff!important;border-radius:999px!important}[data-testid="stFileUploaderDropzone"] button *{color:#fff!important}[data-testid="stMarkdownContainer"] *{color:#e6edf3!important}[data-testid="stFileUploaderDropzone"] *{color:#1f2328!important;opacity:1!important}[data-testid="stFileUploaderDropzone"] button,[data-testid="stFileUploaderDropzone"] button *{color:#fff!important}</style>', unsafe_allow_html=True)
if not st.session_state.dark_mode:
    st.markdown('<style>.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:linear-gradient(135deg,#faf3e7,#f3e5cf 55%,#ecd9b8)!important;color:#3b2314!important;font-family:Georgia,"Times New Roman",serif!important}.stApp h1,.stApp h2,.stApp h3{font-family:Georgia,"Times New Roman",serif!important;color:#3b2314!important;letter-spacing:-.02em}.stApp span,.stApp label{color:#3b2314!important}.stButton>button{background:linear-gradient(135deg,#5a3418,#3b2314)!important;color:#faf3e7!important;border:1px solid #8a5a2b!important;border-radius:999px!important;box-shadow:0 6px 18px rgba(59,35,20,.25)!important}.stButton>button *{color:#faf3e7!important}[data-testid="stVerticalBlockBorderWrapper"]{background:rgba(255,250,240,.88)!important;border:1px solid #d8bd93!important;border-radius:24px!important;box-shadow:0 18px 40px rgba(59,35,20,.14)!important}[data-testid="stFileUploaderDropzone"]{background:#fffaf0!important;border:2px dashed #b07d45!important;border-radius:20px!important}[data-testid="stFileUploaderDropzone"] button{background:#5a3418!important;color:#fff!important;border-radius:999px!important}[data-testid="stFileUploaderDropzone"] button *{color:#fff!important}[data-testid="stFileUploaderDropzone"] *{color:#5a3418!important;opacity:1!important}[data-testid="stFileUploaderDropzone"] button,[data-testid="stFileUploaderDropzone"] button *{color:#fff!important}.stButton>button:disabled{opacity:.8!important}.stButton>button:disabled *{color:#faf3e7!important}</style>', unsafe_allow_html=True)
with st.container(border=True):
    st.markdown(
        """
        <div class="brand">
          <div class="brand-icon">📚</div>
          <div>
            <div class="brand-title">DocuBot</div>
            <div class="muted" style="font-size:12px">
              DOCUMENT INTELLIGENCE
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.markdown(
        '<div class="section-label">Workspace</div>',
        unsafe_allow_html=True,
    )

    # Backend status
    try:
        api_request("GET", "/health", timeout=8)
        st.session_state["api_status"] = "online"
        pass
    except Exception:
        st.session_state["api_status"] = "offline"
        st.error("Backend unavailable", icon="🔴")
        st.caption(f"Expected API: {_URL}")

    if False:  # Refresh moved below upload
        st.rerun()

    # Upload documents
    st.markdown(
        '<div class="section-label">Add a document</div>',
        unsafe_allow_html=True,
    )

    uploaded_files = st.file_uploader(
        "Choose PDF or Word files",
        type=["pdf", "doc", "docx"],
        accept_multiple_files=True,
        help="PDF, DOC, and DOCX files are supported.",
        label_visibility="visible",
        key="document_uploader",
    )

    if st.button(
        "⬆ Upload selected files",
        use_container_width=True,
        disabled=not uploaded_files,
    ):
        success_count = 0
        failures = []
        progress = st.progress(0)

        for index, uploaded in enumerate(uploaded_files):
            try:
                api_request(
                    "POST",
                    "/documents/upload",
                    files={
                        "file": (
                            uploaded.name,
                            uploaded.getvalue(),
                            uploaded.type or "application/octet-stream",
                        )
                    },
                    timeout=REQUEST_TIMEOUT,
                )
                success_count += 1

            except Exception as exc:
                failures.append(f"{uploaded.name}: {exc}")

            progress.progress((index + 1) / len(uploaded_files))

        if success_count:
            st.success(f"Uploaded and processed {success_count} file(s).")

        for failure in failures:
            st.error(f"Upload failed: {failure}")

        if success_count:
            st.rerun()

    # Load library
    try:
        documents = fetch_documents()
    except Exception as exc:
        documents = []
        st.warning(f"Could not load documents: {exc}")

    # Discard selected IDs that no longer exist in the library.
    available_ids = {
        document_id(doc) for doc in documents if document_id(doc)
    }
    st.session_state["selected_for_deletion"] = (
        set(st.session_state["selected_for_deletion"]) & available_ids
    )

    if st.button("↻ Refresh documents", use_container_width=True):
        load_documents()
    st.markdown(
        '<div class="section-label">Library</div>',
        unsafe_allow_html=True,
    )
    st.caption(f"{len(documents)} documents")

    if documents:
        # Each filename gets a circular select/deselect button.
        st.caption("Select the circles beside files you want to delete.")

        for doc in documents:
            doc_id = document_id(doc)

            if not doc_id:
                continue

            filename = display_name(doc)
            is_selected = (
                doc_id in st.session_state["selected_for_deletion"]
            )

            circle_label = "🔵" if is_selected else "⚪"

            circle_col, name_col = st.columns([1, 5])

            with circle_col:
                st.button(
                    circle_label,
                    key=f"delete_select_{doc_id}",
                    help=(
                        "Deselect this document"
                        if is_selected
                        else "Select this document for deletion"
                    ),
                    on_click=toggle_delete_selection,
                    args=(doc_id,),
                    use_container_width=True,
                )

            with name_col:
                # Escape filename before inserting it into HTML.
                safe_filename = html.escape(filename)
                st.markdown(
                    f"<div style='padding-top:9px; "
                    f"overflow-wrap:anywhere;'>{safe_filename}</div>",
                    unsafe_allow_html=True,
                )

        selected_count = len(st.session_state["selected_for_deletion"])

        st.caption(f"{selected_count} document(s) selected")

        if st.button(
            "🗑️ Delete",
            use_container_width=True,
            disabled=selected_count == 0,
            type="primary",
            key="open_delete_confirmation",
        ):
            st.session_state["delete_confirmation"] = True

        if st.session_state["delete_confirmation"] and selected_count:
            st.warning(
                f"You are about to permanently delete "
                f"{selected_count} selected document(s)."
            )

            confirm_col, cancel_col = st.columns(2)

            with confirm_col:
                st.button(
                    "Confirm delete",
                    key="confirm_delete",
                    type="primary",
                    use_container_width=True,
                    on_click=delete_selected_documents,
                )

            with cancel_col:
                st.button(
                    "Cancel",
                    key="cancel_delete",
                    use_container_width=True,
                    on_click=lambda: st.session_state.update(
                        {"delete_confirmation": False}
                    ),
                )

        # Chat document selector
        options = {
            f"{display_name(doc)} · {document_id(doc)[:8]}": document_id(doc)
            for doc in documents
            if document_id(doc)
        }

        if options:
            labels = list(options.keys())
            current_id = st.session_state.get("selected_document_id", "")

            current_index = next(
                (
                    index
                    for index, label in enumerate(labels)
                    if options[label] == current_id
                ),
                0,
            )

            chosen_label = st.selectbox(
                "Choose a document to chat with",
                labels,
                index=current_index,
                key="document_selector",
                label_visibility="visible",
            )

            chosen_id = options[chosen_label]

            if chosen_id != st.session_state.get("selected_document_id"):
                st.session_state["selected_document_id"] = chosen_id
                st.rerun()

            current_doc = next(
                (
                    doc
                    for doc in documents
                    if document_id(doc) == chosen_id
                ),
                {},
            )

            safe_active_name = html.escape(display_name(current_doc))
            page_count = current_doc.get("page_count", "—")
            chunk_count = current_doc.get("chunk_count", "—")

            st.markdown(
                f"""
                <div class="doc-card">
                  <div style="font-weight:700; overflow-wrap:anywhere">
                    📄 {safe_active_name}
                  </div>
                  <div class="muted" style="font-size:12px; margin-top:5px">
                    {page_count} pages · {chunk_count} chunks
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button(
                "🧹 Clear data",
                use_container_width=True,
                key="clear_history",
            ):
                clear_current_history()
                st.toast(
                    "Chat history cleared. Your documents are unchanged.",
                    icon="🧹",
                )
                st.rerun()

    else:
        st.info("No documents yet.")
        st.session_state["selected_document_id"] = ""

    st.markdown("---")
    pass
    pass

# ----------------------------- Main content -------------------------------

st.markdown(
    """
    <div class="hero">
      <div class="section-label" style="margin-top:0">
        AI DOCUMENT ASSISTANT
      </div>
      <h1>Ask your documents. Get grounded answers.</h1>
      <p>
        Upload a report, resume, or PDF and explore its contents
        with AI-powered search and source context.
      </p>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        f"""
        <div class="metric metric-purple">
          <div class="metric-label">DOCUMENTS IN LIBRARY</div>
          <div class="metric-value">{len(documents)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    status_text = (
        "Connected"
        if st.session_state.get("api_status") == "online"
        else "Offline"
    )
    st.markdown(
        f"""
        <div class="metric metric-green">
          <div class="metric-label">BACKEND STATUS</div>
          <div class="metric-value">{status_text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    active_id = st.session_state.get("selected_document_id", "")
    active_doc = next(
        (doc for doc in documents if document_id(doc) == active_id), {}
    )
    active_text = (
        html.escape(display_name(active_doc))
        if active_id else "None selected"
    )

    st.markdown(
        f"""
        <div class="metric metric-pink">
          <div class="metric-label">ACTIVE DOCUMENT</div>
          <div class="metric-value" style="font-size:17px">
            {active_text}
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------- Document chat ------------------------------

st.markdown("### 💬 Document chat")

selected_id = st.session_state.get("selected_document_id", "")

if not selected_id:
    st.info(
        "Choose a document from the options above or upload one "
        "to start asking questions."
    )
    st.stop()

history = st.session_state["chat_by_document"].setdefault(
    selected_id, []
)

if not history:
    st.markdown(
        """
        <div class="doc-card">
          <div style="font-weight:700; font-size:16px">
            Start with a question
          </div>
          <div class="muted" style="margin-top:6px">
            Try: “Summarize this document”, “What skills are listed?”,
            or “What are the key points?”
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

for message in history:
    avatar = "🧑‍💻" if message["role"] == "user" else "📚"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

        sources = message.get("sources", [])
        if sources:
            with st.expander("View retrieved sources"):
                for source in sources:
                    page = source.get(
                        "page",
                        source.get("page_number", "Unknown"),
                    )
                    filename = source.get("filename") or "Document"

                    st.markdown(f"**{filename} · Page {page}**")

                    snippet = source.get("text", "")
                    if snippet:
                        st.write(snippet)

st.markdown('<style>.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:linear-gradient(135deg,#ffffff,#f5f5f7 55%,#e8e8ed)!important;color:#1d1d1f!important}.stApp span,.stApp label{color:#1d1d1f!important}.stButton>button{background:linear-gradient(135deg,#0071e3,#0066cc)!important;color:#f7ecd9!important}.stButton>button *{color:#f7ecd9!important}[data-testid="stFileUploaderDropzone"] *{color:#1d1d1f!important}</style>', unsafe_allow_html=True)
st.markdown('<style>html body .stApp,html body [data-testid="stAppViewContainer"],html body [data-testid="stMain"],html body [data-testid="stBottom"],html body [data-testid="stHeader"]{background:linear-gradient(160deg,#070a18,#0b1026 45%,#0a1428)!important;color:#edf2ff!important}html body .stApp h1,html body .stApp h2,html body .stApp h3,html body .stApp p,html body .stApp li,html body .stApp label{color:#edf2ff!important}</style>', unsafe_allow_html=True) if st.session_state.dark_mode else None; _quick = st.session_state.pop("quick_question", None)
_qc = st.columns(3)
for _i, _p in enumerate(["✨ Summarize this document", "📌 Key points", "❓ Quiz me"]):
    if _qc[_i].button(_p, use_container_width=True):
        st.session_state["quick_question"] = _p.split(" ", 1)[1]
        st.rerun()
question = _quick or st.chat_input(
    "Ask a question about your selected document…"
)

if question:
    history.append({"role": "user", "content": question})

    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="📚"):
        with st.spinner(
            "Searching your document and preparing an answer…"
        ):
            try:
                result = api_request(
                    "POST",
                    "/ask",
                    json={
                        "question": question,
                        "document_id": selected_id,
                        "top_k": 5,
                    },
                    timeout=REQUEST_TIMEOUT,
                )

                answer = result.get(
                    "answer",
                    "I couldn't generate an answer.",
                )
                sources = result.get("sources", [])

                st.markdown(answer)

                if sources:
                    with st.expander(
                        "View retrieved sources",
                        expanded=False,
                    ):
                        for source in sources:
                            page = source.get(
                                "page",
                                source.get("page_number", "Unknown"),
                            )
                            filename = source.get("filename") or "Document"

                            st.markdown(
                                f"**{filename} · Page {page}**"
                            )

                            if source.get("text"):
                                st.write(source["text"])

                history.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "sources": sources,
                    }
                )

            except requests.HTTPError as exc:
                details = ""

                if exc.response is not None:
                    details = exc.response.text[:1500]

                error_message = f"Request failed: {exc}"

                if details:
                    error_message += (
                        f"\n\nBackend response:\n\n{details}"
                    )

                st.error(error_message)
                history.append(
                    {
                        "role": "assistant",
                        "content": error_message,
                    }
                )

            except Exception as exc:
                error_message = f"Could not reach the backend: {exc}"
                st.error(error_message)

                history.append(
                    {
                        "role": "assistant",
                        "content": error_message,
                    }
                )

    st.rerun()
