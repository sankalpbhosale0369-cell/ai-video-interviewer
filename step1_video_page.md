TASK (Step 1 of 3): Apply the approved video interview page design. Layout only. Use this code exactly.

A) details_ui.py
1. If missing, add below "import streamlit as st":
```python
import streamlit.components.v1 as components
```
2. If topbar is still "def topbar(active):", change it to "def topbar(active, show_links=True):" and change 'links = "" if signed_in else (' to 'links = "" if signed_in or not show_links else ('.
3. Inside the CSS string, just BEFORE the LAST "@media (max-width:900px) {" line, paste:
```css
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
```
4. Replace the whole render_video_page function with the code below. If it does not exist, add it at the end of the file.
```python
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
```

B) app.py
1. Add render_video_page to the existing "from details_ui import ..." line, if missing.
2. show_video_screen() must contain only:
```python
    render_video_page(show_finish_button)
```
3. In the step routing, the line that skips show_topbar() must include "video":
   if st.session_state.step not in ("name", "role", "resume", "choose", "video"):

Do not change show_finish_button, avatar.py or anything else. Show me the diff.
