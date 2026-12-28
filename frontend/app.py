import html, os, hashlib, hmac, json, secrets, time, urllib.request
from typing import Any
import requests, streamlit as st
URL=(os.getenv("DOCUBOT_API_URL") or st.secrets.get("DOCUBOT_API_URL","https://rag-based-docubot-7krr.onrender.com")).rstrip("/")
st.set_page_config(page_title="DocuBot",page_icon="📚",layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&display=swap');
html,body,[class*="css"]{font-family:'Source Sans 3',Arial,sans-serif!important}
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"],[data-testid="stHeader"],[data-testid="stBottom"],[data-testid="stBottom"]>div{background:#F3F6F8!important;color:#000!important}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp label,.stApp span,.stApp li{color:#000!important}
[data-testid="stSidebar"]{display:none!important}
.card{background:#fff;border:1px solid #ddd;border-radius:8px;padding:20px;margin:12px 0}
.band{background:#EAE6DF;border-radius:8px;padding:28px;margin:16px 0}
.muted{color:#666!important}.blue{color:#0A66C2!important;font-weight:700}
[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stChatMessage"],[data-testid="stExpander"]{background:#fff!important;border:1px solid #ddd!important;border-radius:8px!important;box-shadow:none!important}
.stButton>button,.stFormSubmitButton>button{background:#0A66C2!important;color:#fff!important;border:1px solid #0A66C2!important;border-radius:24px!important;min-height:40px;font-weight:600!important;box-shadow:none!important}
.stButton>button *,.stFormSubmitButton>button *{color:#fff!important}
.stButton>button:hover{background:#004182!important}
.stButton>button:disabled{background:#e8e8e8!important;border-color:#ccc!important}.stButton>button:disabled *{color:#666!important}
.stTextInput input,.stTextArea textarea,[data-baseweb="select"]>div{background:#fff!important;color:#000!important;border:1px solid #666!important;border-radius:8px!important;min-height:44px}
[data-testid="stFileUploaderDropzone"]{background:#fff!important;border:2px dashed #0A66C2!important;border-radius:8px!important;padding:36px!important;text-align:center}
[data-testid="stFileUploaderDropzone"] *{color:#000!important}
[data-testid="stFileUploaderDropzone"] button{background:#0A66C2!important;border-radius:24px!important}
[data-testid="stFileUploaderDropzone"] button *{color:#fff!important}
a{color:#0A66C2!important;font-weight:600}
.topnav{position:sticky;top:0;z-index:999;background:#fff;border-bottom:1px solid #ddd;padding:12px 18px;border-radius:0 0 8px 8px}
.profile{background:#fff;border:1px solid #ddd;border-radius:8px;overflow:hidden}
.profile-top{background:#EAE6DF;height:64px}.profile-body{padding:16px;text-align:center}
.avatar{width:72px;height:72px;border-radius:50%;background:#0A66C2;color:#fff;font-size:32px;font-weight:700;line-height:72px;margin:-52px auto 8px;border:3px solid #fff}
.doccard{background:#fff;border:1px solid #ddd;border-radius:8px;padding:14px;margin:8px 0}
.doccard.selected{border:2px solid #0A66C2}
.bubble-user{background:#0A66C2;color:#fff!important;border-radius:16px 16px 4px 16px;padding:12px 16px;margin:8px 0 8px 25%}
.bubble-user *{color:#fff!important}
.bubble-bot{background:#fff;border:1px solid #ddd;border-radius:16px 16px 16px 4px;padding:12px 16px;margin:8px 25% 8px 0}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.step{background:#fff;border:1px solid #ddd;border-radius:8px;padding:16px;text-align:center}
.step b{color:#0A66C2;font-size:22px}
.bottomnav{display:none}
@media(max-width:768px){.bottomnav{display:flex;position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #ddd;z-index:1000;justify-content:space-around;padding:10px 0;font-size:13px}.bottomnav b{color:#0A66C2}}
.skeleton{background:#e8e8e8;border-radius:8px;height:18px;margin:10px 0;animation:pulse 1.2s infinite alternate}
@keyframes pulse{from{opacity:.5}to{opacity:1}}
</style>""",unsafe_allow_html=True)

def _secret(k):
    try: return st.secrets.get(k) or os.getenv(k)
    except Exception: return os.getenv(k)
def send_otp(email,code):
    key=_secret("BREVO_API_KEY");sender=_secret("SMTP_USER") or _secret("OTP_SENDER_EMAIL")
    if not key or not sender: raise RuntimeError("OTP email setup pending")
    payload={"sender":{"name":"DocuBot","email":sender},"to":[{"email":email}],"subject":"Your DocuBot login code","textContent":f"Your DocuBot login code is {code}. It expires in 10 minutes."}
    req=urllib.request.Request("https://api.brevo.com/v3/smtp/email",data=json.dumps(payload).encode(),headers={"api-key":key,"Content-Type":"application/json"},method="POST")
    urllib.request.urlopen(req,timeout=20)
def api(method,path,**kw):
    r=requests.request(method,f"{URL}{path}",timeout=kw.pop("timeout",180),**kw);r.raise_for_status()
    return r.json() if r.content else {}
def docs():
    d=api("GET","/documents")
    return d if isinstance(d,list) else next((d[k] for k in ("documents","items","data") if isinstance(d.get(k),list)),[])
def did(d): return str(d.get("document_id") or d.get("id") or "")
def dname(d): return str(d.get("filename") or d.get("name") or did(d) or "Untitled")
st.session_state.setdefault("chat",{});st.session_state.setdefault("selected","")
try:
    if getattr(st.user,"is_logged_in",False): st.session_state["user"]=getattr(st.user,"email",None) or getattr(st.user,"name",None) or "Google user"
except Exception: pass
nav,act=st.columns([4,1],vertical_alignment="center")
nav.markdown('<div class="topnav"><b style="font-size:24px">DocuBot</b> <span class="muted">Workspace&nbsp;&nbsp;Library&nbsp;&nbsp;Chat</span></div>',unsafe_allow_html=True)
if st.session_state.get("user"):
    if act.button("Log out",use_container_width=True):
        st.session_state.pop("user",None)
        try:
            if getattr(st.user,"is_logged_in",False): st.logout()
        except Exception: pass
        st.rerun()
    st.caption(f"Signed in as {st.session_state['user']}")
else:
    st.markdown('<div class="band"><h1 style="font-weight:400">Ask your documents. Get grounded answers.</h1><p class="muted" style="font-size:20px">Sign in to upload PDFs and chat with them.</p></div>',unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown("### Welcome back")
        try: ready="auth" in st.secrets
        except Exception: ready=False
        if ready and st.button("Continue with Google",use_container_width=True): st.login()
        def _send(email):
            code=f"{secrets.randbelow(1000000):06d}"
            send_otp(email.strip(),code)
            st.session_state["otp"]={"email":email.strip().lower(),"hash":hashlib.sha256(f"{email.strip().lower()}:{code}".encode()).hexdigest(),"exp":time.time()+600}
            st.session_state["otp_email"]=email.strip()
        if not st.session_state.get("otp_email"):
            email=st.text_input("Email",placeholder="you@example.com")
            if st.button("Send OTP",key="send_otp",use_container_width=True):
                if "@" in email and "." in email.split("@")[-1]:
                    try: _send(email);st.rerun()
                    except Exception as e: st.error(f"Could not send OTP: {e}")
                else: st.error("Enter a valid email address.")
        else:
            email=st.session_state["otp_email"]
            st.success(f"OTP sent to {email}")
            otp=st.text_input("Enter OTP",placeholder="6-digit code",max_chars=6)
            b1,b2=st.columns(2)
            if b1.button("Sign in",key="login",use_container_width=True):
                rec=st.session_state.get("otp",{})
                ok=rec.get("email")==email.lower() and time.time()<rec.get("exp",0) and hmac.compare_digest(rec.get("hash",""),hashlib.sha256(f"{email.lower()}:{otp.strip()}".encode()).hexdigest())
                if ok: st.session_state["user"]=email;st.session_state.pop("otp_email",None);st.rerun()
                else: st.error("Invalid or expired OTP.")
            if b2.button("Resend OTP",key="resend_otp",use_container_width=True):
                try: _send(email);st.success("OTP resent.")
                except Exception as e: st.error(f"Could not send OTP: {e}")
        if st.button("Continue as Guest",use_container_width=True): st.session_state["user"]="Guest";st.rerun()
        st.caption("Created by Rishabh Raj")
    st.stop()
_sk=st.empty();_sk.markdown('<div class="card"><div class="skeleton" style="width:45%"></div><div class="skeleton"></div><div class="skeleton" style="width:70%"></div></div>',unsafe_allow_html=True)
try: api("GET","/health",timeout=8);status="Connected"
except Exception: status="Offline"
_sk.empty()
st.markdown('<div class="card" style="display:flex;align-items:center;gap:16px;padding:16px 20px"><div style="width:56px;height:56px;border-radius:50%;background:#0A66C2;color:#fff;font-size:26px;font-weight:700;line-height:56px;text-align:center">D</div><div><b style="font-size:22px">DocuBot</b><div class="muted">Document AI Assistant</div></div></div>',unsafe_allow_html=True)
_recent=[m["content"] for v in st.session_state["chat"].values() for m in v if m["role"]=="user"][-5:]
if _recent:
    st.markdown("### Recent questions")
    for i,q in enumerate(reversed(_recent)):
        if st.button(q,key=f"recent_{i}",use_container_width=True): st.session_state["quick"]=q;st.rerun()
with st.container(border=True):
    st.markdown("### Workspace")
    files=st.file_uploader("Choose PDF or Word files",type=["pdf","doc","docx"],accept_multiple_files=True)
    if st.button("Upload selected files",disabled=not files,use_container_width=True):
        ok=0;prog=st.progress(0)
        for i,f in enumerate(files):
            try: api("POST","/documents/upload",files={"file":(f.name,f.getvalue(),f.type or "application/octet-stream")});ok+=1
            except Exception as e: st.error(f"{f.name}: {e}")
            prog.progress((i+1)/len(files))
        if ok: st.success(f"✓ Uploaded {ok} file(s).");st.rerun()
    try: documents=docs()
    except Exception as e: documents=[];st.warning(f"Could not load documents: {e}")
    c1,c2=st.columns(2)
    if c1.button("Clear data",use_container_width=True): api("DELETE","/documents",timeout=120);st.session_state["chat"]={};st.rerun()
    if c2.button("Refresh documents",use_container_width=True): st.rerun()
    st.markdown("### Library");st.caption(f"{len(documents)} documents")
    for d in documents:
        sel_cls=" selected" if did(d)==st.session_state["selected"] else ""
        st.markdown(f'<div class="doccard{sel_cls}"><b>{html.escape(dname(d))}</b><div class="muted">{d.get("page_count","—")} pages · {d.get("chunk_count","—")} chunks</div></div>',unsafe_allow_html=True)
    if documents:
        opts={f"{dname(d)} · {did(d)[:8]}":did(d) for d in documents if did(d)}
        labels=list(opts);cur=labels.index(next((x for x in labels if opts[x]==st.session_state["selected"]),labels[0]))
        chosen=st.selectbox("Choose a document to chat with",labels,index=cur);st.session_state["selected"]=opts[chosen]
        doc=next(d for d in documents if did(d)==opts[chosen])
        st.markdown(f'<div class="card"><div style="background:#EAE6DF;border-radius:8px;padding:28px;text-align:center;font-size:40px">📄</div><b>{html.escape(dname(doc))}</b><div class="muted">{doc.get("page_count","—")} pages · {doc.get("chunk_count","—")} chunks</div></div>',unsafe_allow_html=True)
    else:
        st.markdown('<div class="steps"><div class="step"><b>1</b><br>Upload PDF</div><div class="step"><b>2</b><br>Choose document</div><div class="step"><b>3</b><br>Ask question</div></div>',unsafe_allow_html=True)
        st.session_state["selected"]=""
st.markdown('<div class="card"><span class="blue">AI DOCUMENT ASSISTANT</span><h1 style="font-weight:400">Ask your documents. Get grounded answers.</h1><p class="muted">Upload a report, resume, or PDF and explore its contents with AI search and source context.</p></div>',unsafe_allow_html=True)
a,b,c=st.columns(3)
a.metric("Documents",len(documents));b.metric("Questions",sum(len(v) for v in st.session_state["chat"].values())//2);c.metric("Active document",dname(next((d for d in documents if did(d)==st.session_state["selected"]),{})) if st.session_state["selected"] else "None")
st.markdown("### Document chat")
sel=st.session_state["selected"]
if not sel: st.info("Upload or choose a document to start.");st.stop()
hist=st.session_state["chat"].setdefault(sel,[])
for _idx,m in enumerate(hist):
    with st.chat_message(m["role"]): st.markdown(m["content"])
    if _idx==next((i for i,x in enumerate(hist) if x["role"]=="assistant"),-1):
        import streamlit.components.v1 as components;_h='<button id="cb" style="background:#fff;color:#0A66C2;border:1px solid #0A66C2;border-radius:24px;padding:6px 16px;font-weight:600;cursor:pointer">Copy</button><script>document.getElementById("cb").onclick=async e=>{await navigator.clipboard.writeText('+json.dumps(m['content'])+');e.target.innerText="Copied"}</script>';components.html(_h,height=40)
    if True:
        if m.get("sources"):
            with st.expander("View retrieved sources"):
                for s in m["sources"]: st.markdown(f"**{s.get('filename','Document')} · Page {s.get('page',s.get('page_number','Unknown'))}**");st.write(s.get("text",""))
quick=st.session_state.pop("quick",None);cols=st.columns(3)
for i,p in enumerate(["Summarize this document","Key points","Quiz me"]):
    if cols[i].button(p,use_container_width=True): st.session_state["quick"]=p;st.rerun()
with st.form("ask",clear_on_submit=True):
    typed=st.text_area("Ask a question",placeholder="Ask a question about your selected document…",label_visibility="collapsed",height=110);sent=st.form_submit_button("Send")
q=quick or (typed.strip() if sent and typed.strip() else None)
if q:
    hist.append({"role":"user","content":q})
    try:
        r=api("POST","/ask",json={"question":q,"document_id":sel,"top_k":5});ans=r.get("answer","I couldn't generate an answer.");src=r.get("sources",[])
    except Exception as e: ans=f"Could not reach the backend: {e}";src=[]
    hist.append({"role":"assistant","content":ans,"sources":src});st.rerun()

st.markdown('<div class="bottomnav"><b>Home</b><span>Upload</span><span>Chat</span><span>Profile</span></div>',unsafe_allow_html=True)
