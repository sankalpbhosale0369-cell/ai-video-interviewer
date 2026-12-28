TASK: Use the tested code below for the "Details" setup page. Follow it exactly. Do not redesign, "improve", rename or reformat anything in it.

STEP 1. Create a new file details_ui.py next to app.py with exactly this content:

```python
import streamlit as st

LOGO = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round">'
        '<path d="M7.5 7.5h9v9h-9zM12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21"/><circle cx="12" cy="12" r="1.5" fill="#fff"/></svg>')

ICONS = {
    "Questions based on your resume": '<path d="M6 2h9l5 5v15H6zM14 2v6h6"/>',
    "Feedback on every answer": '<path d="M4 4h16v12H9l-5 4zM8 10l3 3 5-6"/>',
    "Skill gaps and a project idea": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5M8 11h6"/>',
}

CSS = """<style>
[data-testid="stAppViewContainer"]:has(.st-key-dt_page) { background:#f8fafc !important; }
[data-testid="stMainBlockContainer"]:has(.st-key-dt_page) { max-width:100% !important; width:100% !important; min-height:100vh !important;
  margin:0 !important; padding:0 !important; border:0 !important; border-radius:0 !important; box-shadow:none !important; background:#f8fafc !important; }
.st-key-dt_page, .st-key-dt_page [data-testid="stVerticalBlock"] { gap:0; }
[data-testid="stMainBlockContainer"]:has(.st-key-dt_page) [data-testid="stElementContainer"]:has(style) { display:none; }
.dt-bar { height:72px; box-sizing:border-box; background:#fff; border-bottom:1px solid #e2e8f0; padding:0 80px; display:flex; align-items:center; justify-content:space-between; position:relative; }
.dt-brand { display:flex; align-items:center; gap:10px; font-size:18px; font-weight:800; letter-spacing:-.3px; color:#0f172a; }
.dt-mark { width:36px; height:36px; border-radius:9px; background:#2563eb; display:grid; place-items:center; box-shadow:0 8px 20px rgba(37,99,235,.2); }
.dt-steps { position:absolute; left:50%; transform:translateX(-50%); display:flex; gap:32px; }
.dt-step { display:flex; align-items:center; gap:8px; font-size:14px; font-weight:700; color:#64748b; }
.dt-step i { width:24px; height:24px; border-radius:12px; display:grid; place-items:center; font-style:normal; background:#e2e8f0; color:#475569; }
.dt-step.on { color:#0f172a; } .dt-step.on i { background:#2563eb; color:#fff; }
.dt-nav { display:flex; gap:8px; }
.dt-nav a { height:46px; box-sizing:border-box; display:flex; align-items:center; padding:0 20px; border-radius:10px; font-size:14px; font-weight:800; text-decoration:none !important; border:1px solid #e2e8f0; background:#fff; color:#0f172a !important; }
.dt-nav a.blue { background:#2563eb; border-color:#2563eb; color:#fff !important; box-shadow:0 8px 20px rgba(37,99,235,.22); }
.st-key-dt_logout { position:absolute; right:80px; top:13px; width:auto !important; z-index:5; }
.st-key-dt_body { padding:92px 80px 74px; }
.st-key-dt_body [data-testid="stHorizontalBlock"] { gap:120px; align-items:stretch; }
.st-key-dt_body [data-testid="stColumn"]:nth-child(2) { flex:0 0 560px !important; width:560px !important; }
.st-key-dt_body [data-testid="stColumn"]:nth-child(1) { flex:1 1 0 !important; min-width:0; }
.dt-left h1 { margin:0 0 32px; padding:0; font-size:56px !important; line-height:1.1; letter-spacing:-1px; color:#0f172a; }
.dt-point { display:flex; align-items:center; gap:12px; font-size:18px; font-weight:600; margin-bottom:20px; color:#0f172a; }
.dt-report { margin-top:32px; background:#fff; border:1px solid #e2e8f0; border-radius:12px; padding:36px 20px; display:flex; flex-direction:column; gap:24px; }
.dt-row { display:flex; align-items:center; gap:12px; font-size:13px; }
.dt-track { flex:1; height:8px; border-radius:4px; background:#e2e8f0; }
.dt-track span { display:block; height:8px; border-radius:4px; background:#2563eb; }
.st-key-dt_body h2 { font-size:24px !important; margin:0 0 4px !important; padding:0 !important; }
.st-key-dt_body [data-testid="stForm"] [data-testid="stVerticalBlock"] { gap:20px; }
.st-key-dt_body [data-testid="stWidgetLabel"] p { font-size:14px !important; font-weight:700 !important; }
.st-key-dt_body [data-testid="stTextInputRootElement"] { height:56px; border-radius:12px; border:1px solid #cbd5e1; background:#fff; overflow:hidden; }
.st-key-dt_body [data-testid="stTextInput"] input { height:54px; background:#fff !important; font-size:16px; padding:0 16px; }
.st-key-dt_body [data-testid="stTextInput"] div[data-baseweb] { background:#fff; border:0; }
.st-key-dt_body [data-testid="InputInstructions"] { display:none; }
.st-key-dt_body [data-testid="stFileUploader"] { margin:0 !important; }
.st-key-dt_body [data-testid="stFileUploader"] section { min-height:184px; box-sizing:border-box; flex-direction:column; justify-content:center; align-items:center; background:#fff !important; border:1px dashed #94a3b8 !important; border-radius:12px; padding:16px !important; gap:8px; }
.st-key-dt_body [data-testid="stFileUploader"] section > * { flex:0 0 auto !important; height:auto !important; }
.st-key-dt_body [data-testid="stFormSubmitButton"] button { width:100%; height:60px; border:0 !important; border-radius:12px !important; background:#2563eb !important; }
.st-key-dt_body [data-testid="stFormSubmitButton"] button p { color:#fff !important; font-size:16px !important; font-weight:700 !important; }
.dt-note { font-size:13px; color:#475569; }
@media (max-width:900px) {
  .dt-bar { padding:0 16px; } .dt-steps { position:static; transform:none; gap:8px; }
  .dt-step b, .dt-brand span.name, .dt-report { display:none; }
  .dt-nav a { padding:0 10px; font-size:12px; }
  .st-key-dt_logout { right:16px; }
  .st-key-dt_body { padding:24px 20px; }
  .st-key-dt_body [data-testid="stHorizontalBlock"] { flex-direction:column; gap:32px; }
  .st-key-dt_body [data-testid="stColumn"] { flex:1 1 auto !important; width:100% !important; }
  .dt-left h1 { font-size:36px !important; }
}
</style>"""


def topbar(active):
    signed_in = bool(st.session_state.get("authenticated_email"))
    steps = "".join(
        f'<div class="dt-step{" on" if n == active else ""}"><i>{n}</i><b>{label}</b></div>'
        for n, label in enumerate(("Details", "Interview", "Report"), 1)
    )
    links = "" if signed_in else (
        '<a class="blue" href="?view=signup" target="_self">Create account →</a>'
        '<a href="?view=login" target="_self">Log in</a>'
    )
    st.markdown(
        f'<div class="dt-bar"><div class="dt-brand"><div class="dt-mark">{LOGO}</div><span class="name">AI Interviewer</span></div>'
        f'<div class="dt-steps">{steps}</div><div class="dt-nav">{links}</div></div>',
        unsafe_allow_html=True,
    )


def left_panel():
    points = "".join(
        '<div class="dt-point"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#2563eb" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon}</svg>{text}</div>'
        for text, icon in ICONS.items()
    )
    rows = "".join(
        f'<div class="dt-row">Q{i}<div class="dt-track"><span style="width:{v * 10}%"></span></div><b>{v}/10</b></div>'
        for i, v in enumerate((8, 6, 8), 1)
    )
    st.markdown(
        f'<div class="dt-left"><h1>Practise your next interview</h1>{points}'
        '<div class="dt-report"><div style="display:flex;justify-content:space-between;align-items:center"><b>Sample report</b>'
        '<b style="font-size:24px;color:#1d4ed8">73 <small style="font-size:13px;color:#475569">/ 100</small></b></div>'
        f'{rows}<div class="dt-note">Missing skills: evaluation, monitoring</div></div></div>',
        unsafe_allow_html=True,
    )


def render_details_page(on_submit, on_logout):
    st.session_state.setdefault("setup_name", st.session_state.get("name", ""))
    st.session_state.setdefault("setup_role", st.session_state.get("role", ""))
    with st.container(key="dt_page"):
        st.markdown(CSS, unsafe_allow_html=True)
        topbar(1)
        if st.session_state.get("authenticated_email"):
            if st.button("Log out", key="dt_logout"):
                on_logout()
        with st.container(key="dt_body"):
            left, right = st.columns(2)
            with left:
                left_panel()
            with right:
                with st.form("details_form", border=False):
                    st.markdown("## Set up your interview")
                    name = st.text_input("Name", key="setup_name")
                    role = st.text_input("Role", key="setup_role")
                    uploaded = st.file_uploader("Resume (PDF, up to 5 MB)", type=["pdf"], key="setup_resume")
                    submitted = st.form_submit_button("Create my questions", use_container_width=True)
                    st.markdown('<div class="dt-note">Your resume text is sent to an AI service to write questions and feedback.</div>', unsafe_allow_html=True)
                if submitted:
                    on_submit(name, role, uploaded)
```

STEP 2. In app.py, add this import at the top:

```python
from details_ui import render_details_page
```

STEP 3. In app.py, change only the body of show_name_screen() so that it draws the page with:

```python
render_details_page(submit_message_setup_form, logout_from_setup)
```

and add this function above it:

```python
def logout_from_setup():
    clear_session()
    st.session_state.pop("authenticated_email", None)
    st.query_params.clear()
    st.query_params["view"] = "login"
    st.rerun()
```

Before editing, read show_name_screen(). Keep any non-UI logic it has (for example checking free minutes or handling errors). Remove only the old calls that draw the old layout.

RULES
- submit_message_setup_form(name, role, uploaded) must keep working as it does now. If its signature is different, tell me and stop.
- Do not edit show_choose_screen, routing, CSS in apply_dashboard_styles, landing.py, auth.py, ai_helpers.py, avatar.py or utils.py.
- Do not delete old functions.
- After editing, show me the diff.
