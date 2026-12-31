import html

import streamlit as st
import streamlit.components.v1 as components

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
.st-key-dt_body [data-testid="stHorizontalBlock"]:has(.dt-left) { gap:120px; align-items:flex-start; }
.st-key-dt_body [data-testid="stHorizontalBlock"]:has(.dt-left) > [data-testid="stColumn"]:nth-child(2) { flex:0 0 560px !important; width:560px !important; }
.st-key-dt_body [data-testid="stHorizontalBlock"]:has(.dt-left) > [data-testid="stColumn"]:nth-child(1) { flex:1 1 0 !important; min-width:0; }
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
.st-key-dt_right { gap:16px !important; }
.st-key-dt_summary { background:#fff; border:1px solid #e2e8f0; border-radius:12px; padding:8px 16px; }
.st-key-dt_summary [data-testid="stHorizontalBlock"] { align-items:center; flex-wrap:nowrap; }
.st-key-dt_summary button { padding:0 !important; white-space:nowrap; min-width:40px; height:44px; border:0 !important; background:transparent !important; box-shadow:none !important; }
.st-key-dt_summary button p { color:#1d4ed8 !important; font-weight:700 !important; }
.st-key-dt_summary [data-testid="stMarkdownContainer"] { margin:0 !important; }
.dt-file { font-size:14px; color:#0f172a; overflow-wrap:anywhere; }
.st-key-dt_right [data-testid="stHorizontalBlock"]:has(.st-key-dt_video) { gap:16px; align-items:stretch; }
.st-key-dt_video, .st-key-dt_text { background:#fff; border:1px solid #cbd5e1; border-radius:12px; padding:20px; min-height:260px; box-sizing:border-box; gap:12px !important; }
.st-key-dt_video { border:2px solid #2563eb; }
.dt-card { min-height:150px; color:#0f172a; }
.dt-card h3 { color:#0f172a !important; margin:12px 0 !important; padding:0 !important; font-size:18px !important; }
.dt-card h3 small { font-size:12px; color:#1d4ed8; }
.dt-card div { font-size:14px; line-height:1.5; color:#475569; }
.st-key-dt_video button, .st-key-dt_text button { width:100%; height:48px; border-radius:12px !important; border:1px solid #2563eb !important; background:#fff !important; }
.st-key-dt_video button p, .st-key-dt_text button p { color:#1d4ed8 !important; font-size:15px !important; font-weight:700 !important; }
.st-key-dt_video button { background:#2563eb !important; }
.st-key-dt_video button p { color:#fff !important; }
.st-key-dt_video button:disabled { opacity:.45; }
/* Selected file: icon, name and Change, stacked and centred */
.st-key-dt_body [data-testid="stFileChips"], .st-key-dt_body [data-testid="stFileChips"] > div:first-child { display:flex; flex-direction:column; align-items:center; justify-content:center; gap:4px; width:100%; max-width:100%; }
.st-key-dt_body [data-testid="stFileChip"] { display:flex; flex-direction:column; align-items:center; gap:12px; background:transparent !important; border:0 !important; padding:0 !important; max-width:100%; width:auto; }
.st-key-dt_body [data-testid="stFileChip"] > div:first-child { width:24px; height:24px; min-width:24px; padding:0; border-radius:0; background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%232563eb' stroke-width='2' stroke-linejoin='round'%3E%3Cpath d='M6 2h9l5 5v15H6zM14 2v6h6'/%3E%3C/svg%3E") center/contain no-repeat !important; }
.st-key-dt_body [data-testid="stFileChip"] > div:first-child svg { display:none; }
.st-key-dt_body [data-testid="stFileChipName"] { font-size:16px !important; font-weight:700; color:#0f172a !important; text-align:center; max-width:100% !important; }
.st-key-dt_body [data-testid="stFileChipName"] + div, .st-key-dt_body [data-testid="stFileChipDeleteBtn"] { display:none !important; }
.st-key-dt_body [data-testid="stFileUploader"] button[aria-label="Add files"] { width:auto !important; height:44px; padding:0 12px; border:0 !important; background:transparent !important; box-shadow:none !important; }
.st-key-dt_body [data-testid="stFileUploader"] button[aria-label="Add files"] > * { display:none !important; }
.st-key-dt_body [data-testid="stFileUploader"] button[aria-label="Add files"]::after { content:"Change"; font-size:14px; font-weight:700; color:#1d4ed8; }
/* Space below the form, so the loading text and errors do not overlap the note */
.st-key-dt_body [data-testid="stForm"] { margin-bottom:16px; }
.st-key-dt_body [data-testid="stMarkdownContainer"]:has(.dt-note) { margin-bottom:0 !important; }
/* The blue highlight follows the cursor (or keyboard focus). Video stays highlighted by default. */
.st-key-dt_video, .st-key-dt_text { border-width:2px !important; transition:border-color .15s ease; }
[data-testid="stHorizontalBlock"]:has(.st-key-dt_text:hover, .st-key-dt_text:focus-within) .st-key-dt_video { border-color:#cbd5e1 !important; }
[data-testid="stHorizontalBlock"]:has(.st-key-dt_text:hover, .st-key-dt_text:focus-within) .st-key-dt_video button { background:#fff !important; }
[data-testid="stHorizontalBlock"]:has(.st-key-dt_text:hover, .st-key-dt_text:focus-within) .st-key-dt_video button p { color:#1d4ed8 !important; }
[data-testid="stHorizontalBlock"] .st-key-dt_text:hover, [data-testid="stHorizontalBlock"] .st-key-dt_text:focus-within { border-color:#2563eb !important; }
[data-testid="stHorizontalBlock"] .st-key-dt_text:hover button, [data-testid="stHorizontalBlock"] .st-key-dt_text:focus-within button { background:#2563eb !important; }
[data-testid="stHorizontalBlock"] .st-key-dt_text:hover button p, [data-testid="stHorizontalBlock"] .st-key-dt_text:focus-within button p { color:#fff !important; }
.st-key-dt_body [data-testid="stTextInput"] input::placeholder { color:#64748b; opacity:1; }
/* Video page: approved design */
.st-key-dt_vbody { padding:40px 80px !important; box-sizing:border-box; }
.st-key-dt_vbody [data-testid="stHorizontalBlock"] { gap:24px; align-items:stretch; }
.st-key-dt_vbody [data-testid="stColumn"]:nth-child(1) { flex:1 1 0 !important; min-width:0; }
.st-key-dt_vbody [data-testid="stColumn"]:nth-child(2) { flex:0 0 320px !important; width:320px !important; }
.st-key-dt_videocard { background:#fff; border:1px solid #e2e8f0; border-radius:12px; overflow:hidden; gap:0 !important; }
.st-key-dt_videocard [data-testid="stMarkdownContainer"], .st-key-dt_side [data-testid="stMarkdownContainer"] { margin:0 !important; }
.dt-vhead { height:64px; box-sizing:border-box; display:flex; align-items:center; justify-content:space-between; padding:0 20px; border-bottom:1px solid #e2e8f0; color:#0f172a; }
.dt-who { display:flex; align-items:center; gap:12px; font-size:18px; font-weight:700; }
.dt-role { font-size:13px; font-weight:700; color:#475569; border:1px solid #475569; border-radius:99px; padding:4px 12px; }
.dt-ready { font-size:13px; font-weight:700; color:#15803d; background:#dcfce7; border-radius:99px; padding:5px 12px; }
.st-key-dt_frame iframe { width:100% !important; height:calc(100vh - 200px) !important; min-height:480px; border:0; border-radius:0; background:#0f172a; }
.st-key-dt_vbody .st-key-dt_side { background:transparent; border:0; padding:0; gap:16px !important; min-height:calc(100vh - 134px); }
.st-key-dt_side > [data-testid="stLayoutWrapper"]:has(> .st-key-dt_actions) { margin-top:auto; }
.st-key-dt_side h2 { font-size:24px !important; margin:8px 0 0 !important; padding:0 !important; color:#0f172a !important; }
.dt-box { background:#fff; border:1px solid #e2e8f0; border-radius:12px; padding:16px 20px; font-size:14px; color:#0f172a; overflow-wrap:anywhere; }
.dt-how { display:flex; flex-direction:column; gap:20px; padding:24px 20px; }
.dt-how div { display:flex; align-items:center; gap:12px; font-weight:600; font-size:14px; }
.dt-how svg { flex:none; }
.st-key-dt_actions .dt-note { text-align:center; }
.st-key-dt_actions [data-testid="stLinkButton"] a { border:0 !important; background:transparent !important; box-shadow:none !important; }
.st-key-dt_actions [data-testid="stLinkButton"] p { color:#1d4ed8 !important; font-weight:700; font-size:14px !important; }
@media (max-width:900px) {
  .st-key-dt_vbody { padding:16px !important; }
  .st-key-dt_vbody [data-testid="stHorizontalBlock"] { flex-direction:column; }
  .st-key-dt_vbody [data-testid="stColumn"]:nth-child(n) { flex:1 1 auto !important; width:100% !important; }
  .st-key-dt_frame iframe { height:60vh !important; min-height:360px; }
  .st-key-dt_vbody .st-key-dt_side { min-height:0; }
}
/* Video page button: grey when disabled, blue when enabled, full width */
.st-key-finish_interview, .st-key-finish_interview [data-testid="stButton"], .st-key-finish_interview button { width:100% !important; }
.st-key-finish_interview button { min-height:52px; border-radius:12px !important; }
.st-key-finish_interview button:disabled { background:#e2e8f0 !important; border-color:#e2e8f0 !important; box-shadow:none !important; }
.st-key-finish_interview button:disabled p { color:#475569 !important; }
.st-key-finish_interview button:not(:disabled) { background:#2563eb !important; border-color:#2563eb !important; }
.st-key-finish_interview button:not(:disabled) p { color:#fff !important; }
.st-key-dt_vbody { padding:24px 80px !important; }
.st-key-dt_vbody [data-testid="stHorizontalBlock"] { align-items:flex-start !important; }
.st-key-dt_videocard { flex:0 0 auto !important; height:auto !important; min-height:0 !important; }
.st-key-dt_videocard > [data-testid="stLayoutWrapper"], .st-key-dt_frame { flex:0 0 auto !important; gap:0 !important; }
.st-key-dt_frame, .st-key-dt_frame [data-testid="stElementContainer"], .st-key-dt_frame iframe { height:calc(100vh - 186px) !important; min-height:420px !important; }
.st-key-dt_frame iframe { display:block; }
.st-key-dt_vbody .st-key-dt_side { display:flex; flex-direction:column; height:calc(100vh - 120px) !important; min-height:486px !important; }
.st-key-dt_side > [data-testid="stLayoutWrapper"]:has(.st-key-dt_actions), .st-key-dt_side > .st-key-dt_actions { margin-top:auto !important; }
.st-key-dt_actions { flex:0 0 auto !important; height:auto !important; }
@media (min-width:901px) {
  .st-key-dt_vbody .st-key-dt_side { position:relative !important; }
  .st-key-dt_actions { position:absolute !important; bottom:0; }
}
@media (max-width:900px) {
  .dt-bar { padding:0 16px; } .dt-steps { position:static; transform:none; gap:8px; }
  .dt-step b, .dt-brand span.name, .dt-report { display:none; }
  .dt-nav a { padding:0 10px; font-size:12px; }
  .st-key-dt_logout { right:16px; }
  .st-key-dt_body { padding:24px 20px; }
  .st-key-dt_body [data-testid="stHorizontalBlock"]:has(.dt-left) { flex-direction:column; gap:32px; }
  .st-key-dt_body [data-testid="stHorizontalBlock"]:has(.dt-left) > [data-testid="stColumn"]:nth-child(n) { flex:1 1 auto !important; width:100% !important; }
  .dt-left h1 { font-size:36px !important; }
  .dt-card { min-height:210px; }
  .st-key-dt_video, .st-key-dt_text { padding:14px; }
  .st-key-dt_summary button p { overflow:visible !important; }
  .st-key-dt_body [data-testid="stColumn"] { min-width:0 !important; }
  .st-key-dt_body { box-sizing:border-box; width:100% !important; }
}
.st-key-dt_page .st-key-dt_frame [data-testid="stElementContainer"] { flex:0 0 auto !important; }
@media (min-width:901px) {
  .st-key-dt_page .st-key-dt_vbody .st-key-dt_side { flex:0 0 auto !important; }
}
</style>"""


def topbar(active, show_links=True):
    signed_in = bool(st.session_state.get("authenticated_email"))
    steps = "".join(
        f'<div class="dt-step{" on" if n == active else ""}"><i>{n}</i><b>{label}</b></div>'
        for n, label in enumerate(("Details", "Interview", "Report"), 1)
    )
    links = "" if signed_in or not show_links else (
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
                    name = st.text_input("Name", key="setup_name", placeholder="Enter your name", autocomplete="name")
                    role = st.text_input("Role", key="setup_role", placeholder="e.g. AI Engineer")
                    uploaded = st.file_uploader("Resume (PDF, up to 5 MB)", type=["pdf"], key="setup_resume")
                    submitted = st.form_submit_button("Create my questions", use_container_width=True)
                    st.markdown('<div class="dt-note">Your resume text is sent to an AI service to write questions and feedback.</div>', unsafe_allow_html=True)
                if submitted:
                    if uploaded is not None:
                        st.session_state.resume_name = uploaded.name
                    on_submit(name, role, uploaded)


def card(title, text, icon):
    st.markdown(
        '<div class="dt-card"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#2563eb" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon}</svg><h3>{title}</h3><div>{text}</div></div>',
        unsafe_allow_html=True,
    )


def render_choose_page(on_logout):
    """Draw the mode selection page. Returns (video_clicked, text_clicked)."""
    minutes = st.session_state.get("minutes_left")
    blocked = isinstance(minutes, (int, float)) and minutes < 2
    role = html.escape(str(st.session_state.get("role", "")))
    name = html.escape(str(st.session_state.get("name", "")))
    resume = html.escape(st.session_state.get("resume_name", "Resume uploaded"))
    count = len(st.session_state.get("questions", []))
    with st.container(key="dt_page"):
        st.markdown(CSS, unsafe_allow_html=True)
        topbar(2)
        if st.session_state.get("authenticated_email"):
            if st.button("Log out", key="dt_logout"):
                on_logout()
        with st.container(key="dt_body"):
            left, right = st.columns(2)
            with left:
                left_panel()
            with right, st.container(key="dt_right"):
                with st.container(key="dt_summary"):
                    info, edit = st.columns([5, 1], vertical_alignment="center")
                    info.markdown(f'<div class="dt-file"><b>{role}</b> · {resume}</div>', unsafe_allow_html=True)
                    if edit.button("Edit", key="dt_edit"):
                        st.session_state.step = "name"
                        st.rerun()
                st.markdown(f"## Your {count} questions are ready, {name}")
                video_col, text_col = st.columns(2)
                with video_col, st.container(key="dt_video"):
                    card("Video <small>Recommended</small>", "Speak with Rahul. Mic needed, up to 3 free minutes.",
                         '<path d="M3 6h12v12H3zM15 10l6-3v10l-6-3"/>')
                    video = st.button("Start video", key="dt_start_video", disabled=blocked, use_container_width=True)
                with text_col, st.container(key="dt_text"):
                    card("Text", "Type your answers.", '<path d="M4 6h16M4 12h16M4 18h10"/>')
                    text = st.button("Start text", key="dt_start_text", use_container_width=True)
                if blocked:
                    st.warning("Free avatar minutes are used up this month. You can still use Text mode.")
    return video, text


def render_video_page(controls):
    agent_id = html.escape(str(st.session_state.agent_id))
    role = html.escape(str(st.session_state.get("role", "")))
    name = html.escape(str(st.session_state.get("name", "")))
    resume = html.escape(str(st.session_state.get("resume_name", "Resume uploaded")))
    steps = "".join(
        '<div><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#2563eb" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round">{icon}</svg>{text}</div>'
        for icon, text in (
            ('<path d="M9 5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0zM5 11a7 7 0 0 0 14 0M12 18v3"/>', "Allow your microphone"),
            ('<path d="M7 4l13 8-13 8z"/>', "Click Start Conversation"),
            ('<path d="M4 4h16v12H9l-5 4zM8 10l3 3 5-6"/>', "Answer one question at a time"),
        )
    )
    with st.container(key="dt_page"):
        st.markdown(CSS, unsafe_allow_html=True)
        topbar(2, show_links=False)
        with st.container(key="dt_vbody"):
            video, side = st.columns(2)
            with video, st.container(key="dt_videocard"):
                st.markdown(
                    '<div class="dt-vhead"><div class="dt-who">Rahul<span class="dt-role">AI Interviewer</span></div>'
                    '<span class="dt-ready">● Ready</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="dt_frame"):
                    components.html(
                        '<style>html,body{margin:0;height:100%;overflow:hidden}iframe{width:100%;height:100%;border:0}</style>'
                        f'<iframe src="https://bey.chat/{agent_id}" allow="camera; microphone; fullscreen" allowfullscreen></iframe>',
                        height=600,
                    )
            with side, st.container(key="dt_side"):
                st.markdown(f'<div class="dt-box"><b>{role}</b> · {resume}</div>', unsafe_allow_html=True)
                st.markdown(f"## Your interview, {name}")
                st.markdown(f'<div class="dt-box dt-how">{steps}</div>', unsafe_allow_html=True)
                with st.container(key="dt_actions"):
                    controls()
                    st.link_button("Video not showing? Open in new tab", f"https://bey.chat/{agent_id}", use_container_width=True)
                    st.markdown('<div class="dt-note">You are speaking with an AI avatar, not a real human.</div>', unsafe_allow_html=True)
