"""Streamlit screens for the AI Interviewer app."""

import html
import time

import streamlit as st
import streamlit.components.v1 as components

from ai_helpers import make_questions, score_interview
from avatar import create_interviewer, get_conversation_text, get_minutes_left
from auth import render_login, render_signup
from utils import clean_one_line, read_resume
from landing import render_landing
from details_ui import render_details_page

st.set_page_config(
    page_title="AI Interviewer",
    layout="centered",
)


view = st.query_params.get("view")
if view == "login":
    render_login()
    st.stop()
if view == "signup":
    render_signup()
    st.stop()
if view != "interview":
    render_landing()
    st.stop()
if (
    st.query_params.get("demo") != "1"
    and not st.session_state.get("authenticated_email")
):
    render_login()
    st.stop()

USER_AVATAR = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96">
<circle cx="48" cy="48" r="48" fill="#eff6ff"/>
<circle cx="48" cy="34" r="14" fill="none" stroke="#2563eb" stroke-width="5"/>
<path d="M20 82c2-16 13-25 28-25s26 9 28 25" fill="none"
      stroke="#2563eb" stroke-width="5" stroke-linecap="round"/>
</svg>"""


def apply_dashboard_styles():
    # One product, one look: the landing page's white, blue and Manrope,
    # with the interview framed as a single centred chat card.
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
        :root { --blue: #2563eb; --blue-dark: #1d4ed8; --navy: #0f172a; --slate: #64748b;
                --line: #e2e8f0; --soft: #f8fbff; --card-w: 600px; --gutter: 28px; }
        html, body, [class*="st-"], button, input, textarea { font-family: "Manrope", Arial, sans-serif; }
        [data-testid="stIconMaterial"], span[class*="material-symbols"], .material-symbols-rounded { font-family: "Material Symbols Rounded" !important; }
        [data-testid="stAppViewContainer"] {
            color: var(--navy);
            background: #eef3fc;
        }
        [data-testid="stSidebar"] { display: none; }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stToolbar"], [data-testid="stStatusWidget"], [data-testid="stDecoration"], [data-testid="stAppDeployButton"] { display: none !important; }
        [data-testid="stMainBlockContainer"] {
            position: relative; max-width: var(--card-w); margin: var(--gutter) auto 0;
            min-height: calc(100vh - var(--gutter) - 112px); padding: 0 22px 1.2rem;
            border-radius: 20px 20px 0 0; background: #fff;
            border: 1px solid #dbe3ef; border-bottom: 0;
            box-shadow: 0 -2px 0 rgba(15,23,42,0), 0 4px 12px rgba(15, 23, 42, .04);
        }
        [data-testid="stMainBlockContainer"] > div > [data-testid="stVerticalBlock"] { gap: .6rem; }
        .st-key-cardhead { position: sticky; top: 0; z-index: 5; margin: 0 -22px 14px !important; padding: 22px 22px 22px !important; min-height: 88px !important; box-sizing: border-box; }
        .st-key-cardhead > div { padding: 0 !important; margin: 0 !important; }
        .st-key-cardhead::before { content: ""; position: absolute; z-index: -1; top: 0; bottom: 0; left: 0; width: calc(100% + 44px);
                                   background: rgba(255,255,255,.96); border-bottom: 1px solid var(--line); border-radius: 20px 20px 0 0; }
        .st-key-cardhead [data-testid="stMarkdownContainer"] > div, .st-key-cardhead .card-head { margin: 0; }
        .st-key-cardhead [data-testid="stMarkdownContainer"] p { margin: 0; }
        .st-key-cardhead [data-testid="stVerticalBlock"] { gap: .45rem; }
        .st-key-cardhead button { min-height: 32px; font-size: 12.5px; border-radius: 9px; }
        .card-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
        .msg { display: flex; align-items: flex-end; gap: 10px; margin: 2px 0; }
        .msg.me { flex-direction: row-reverse; }
        .av { display: grid; flex: 0 0 34px; width: 34px; height: 34px; place-items: center; border-radius: 50%;
              color: #fff; font-size: 15px; font-weight: 800; background: linear-gradient(180deg, #3b82f6, #1d4ed8);
              box-shadow: 0 6px 14px rgba(37,99,235,.28); }
        .av.user { background: #eff6ff; border: 1px solid #dbeafe; box-shadow: none; }
        .av.user svg { width: 18px; height: 18px; }
        .bubble { max-width: 82%; padding: 10px 14px 11px; border-radius: 16px; border-bottom-left-radius: 5px;
                  background: #f1f5f9; border: 1px solid #e8eef6; color: var(--navy); font-size: 14.5px; line-height: 1.55; }
        .msg.me .bubble { border-radius: 16px; border-bottom-right-radius: 5px; color: #fff; font-weight: 600; border: 0;
                  background: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%);
                  box-shadow: 0 8px 16px -4px rgba(37,99,235,.45), inset 0 1px 1px rgba(255,255,255,.3); }
        .bubble .who { margin-bottom: 4px; }
        .bubble.wait { padding: 12px 14px; }
        .brand { display: flex; align-items: center; gap: 11px; }
        .brand-mark { display: grid; width: 36px; height: 36px; place-items: center; border-radius: 10px;
                      background: var(--blue); box-shadow: 0 8px 20px rgba(37,99,235,.18); }
        .brand-mark svg { width: 20px; height: 20px; }
        .brand strong { display: block; color: var(--navy); font-size: 15px; font-weight: 800; letter-spacing: -.01em; line-height: 1.15; }
        .brand small { display: flex; align-items: center; gap: 6px; margin-top: 3px; color: var(--slate);
                       font-size: 10px; font-weight: 800; letter-spacing: .08em; }
        .brand small i { width: 7px; height: 7px; border-radius: 50%; background: #22c55e; box-shadow: 0 0 0 3px #dcfce7; }
        .chip { display: inline-flex; align-items: center; gap: 8px; height: 34px; padding: 0 12px 0 7px;
                border: 1px solid #dbeafe; border-radius: 999px; background: var(--soft);
                color: #1e3a8a; font-size: 12px; font-weight: 700; white-space: nowrap; max-width: 240px; overflow: hidden; text-overflow: ellipsis; }
        .chip span { display: grid; width: 22px; height: 22px; place-items: center; border-radius: 50%; background: #dbeafe; flex: 0 0 22px; }
        .chip svg { width: 12px; height: 12px; }
        .intro { margin: 6px 0 2px; color: var(--slate); font-size: 14px; line-height: 1.6; }
        .minutes { display: inline-flex; align-items: center; gap: 7px; margin: 2px 0 10px; padding: 6px 11px;
                   border: 1px solid #dbeafe; border-radius: 999px; background: var(--soft);
                   color: #3b628e; font-size: 11.5px; font-weight: 700; }
        .minutes b { color: var(--navy); font-weight: 800; } .minutes svg { width: 13px; height: 13px; }
        [data-testid="stMain"] p, [data-testid="stMain"] li, [data-testid="stMain"] label, [data-testid="stMain"] h1,
        [data-testid="stMain"] h2, [data-testid="stMain"] h3, [data-testid="stMain"] [data-testid="stWidgetLabel"],
        [data-testid="stMain"] [data-testid="stMarkdownContainer"] { color: var(--navy); }
        [data-testid="stMain"] h1 { font-size: 24px; font-weight: 800; letter-spacing: -.5px; padding: 0; }
        [data-testid="stCaptionContainer"], [data-testid="stMain"] [data-testid="stCaptionContainer"] p { color: var(--slate); }
        [data-testid="stHorizontalBlock"] { align-items: center; }

        [data-testid="stChatMessage"] { margin: 0; padding: 0; gap: 10px; background: transparent; border: 0; box-shadow: none; }
        [data-testid="stChatMessage"] img { width: 2.15rem; height: 2.15rem; border-radius: 50%; object-fit: cover;
                                             border: 2px solid #fff; box-shadow: 0 0 0 1px var(--line), 0 6px 14px rgba(15,23,42,.08); }
        [data-testid="stChatMessageContent"] { padding: 11px 15px; max-width: 86%; border-radius: 16px; border-top-left-radius: 5px;
            background: #f1f5f9; border: 1px solid #e8eef6; }
        [data-testid="stChatMessage"] p { color: var(--navy); font-size: 14.5px; line-height: 1.55; margin: 0; }
        .who { display: block; margin: 0 0 3px; color: var(--blue); font-size: 10px; font-weight: 800; letter-spacing: .09em; }
        [class*="st-key-umsg"] [data-testid="stChatMessage"] { flex-direction: row-reverse; }
        [class*="st-key-umsg"] [data-testid="stChatMessageContent"] { border-radius: 16px; border-bottom-right-radius: 5px;
            background: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%); border: 0;
            box-shadow: 0 8px 16px -4px rgba(37,99,235,.45), inset 0 1px 1px rgba(255,255,255,.3); }
        [class*="st-key-umsg"] [data-testid="stChatMessage"] p { color: #fff; font-weight: 600; }
        .typing { display: inline-flex; align-items: center; gap: 4px; height: 20px; }
        .typing i { width: 6px; height: 6px; border-radius: 50%; background: #94a3b8; animation: pulse 1.4s ease-in-out infinite; }
        .typing i:nth-child(2) { animation-delay: .2s; } .typing i:nth-child(3) { animation-delay: .4s; }
        @keyframes pulse { 0%, 100% { opacity: .3; transform: scale(.85); } 50% { opacity: 1; transform: scale(1); } }

        [data-testid="stBottom"], [data-testid="stBottom"] > div { background: transparent; }
        [data-testid="stBottom"] { padding-bottom: var(--gutter); }
        [data-testid="stBottomBlockContainer"] { max-width: var(--card-w); margin: 0 auto; padding: 6px 18px 18px;
            background: #fff; border: 1px solid #dbe3ef; border-top: 0; border-radius: 0 0 20px 20px;
            box-shadow: 0 30px 60px -24px rgba(15,23,42,.22); }
        [data-testid="stChatInput"] { border: 1px solid #cbd5e1; border-radius: 14px; background: var(--soft); box-shadow: none; }
        [data-testid="stChatInput"]:focus-within { border-color: #93c5fd; background: #fff; box-shadow: 0 0 0 3px rgba(37,99,235,.12); }
        [data-testid="stChatInput"] textarea { color: var(--navy); background: transparent; }
        [data-testid="stChatInput"] textarea::placeholder { color: #94a3b8; }
        [data-testid="stChatInput"] button { color: #fff; background: var(--blue); border-radius: 10px; }
        [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea { color: var(--navy); background: #fff; border-color: #cbd5e1; }

        [data-testid="stMain"] button { min-height: 38px; border-radius: 10px; border: 1px solid var(--line);
            color: #1e293b; background: #fff; font-weight: 700; font-size: 13px;
            transition: border-color .18s ease, box-shadow .18s ease, transform .18s ease, color .18s ease; }
        [data-testid="stMain"] button:hover { border-color: #bfdbfe; box-shadow: 0 8px 18px rgba(15,23,42,.06); color: var(--blue-dark); transform: translateY(-1px); }
        [data-testid="stMain"] button[kind="primary"] { border-color: var(--blue); color: #fff; background: var(--blue);
            box-shadow: 0 8px 20px rgba(37,99,235,.18); }
        [data-testid="stMain"] button[kind="primary"]:hover { border-color: var(--blue-dark); background: var(--blue-dark); color: #fff; }
        [data-testid="stFileUploader"] section { border: 1px dashed #bfdbfe; border-radius: 12px; background: #fafdff; }
        [data-testid="stMetric"], [data-testid="stExpander"] { border: 1px solid var(--line); border-radius: 12px; background: #fff; }
        [data-testid="stFileUploader"] section { border: 1px dashed #bfdbfe; border-radius: 14px; background: var(--soft); padding: 1rem; }
        [data-testid="stFileUploader"] { margin-top: 18px; }
        .st-key-resume_continue { margin-top: 6px; }
        .st-key-choose { margin-top: 18px; }
        .st-key-choose [data-testid="stHorizontalBlock"] { gap: 16px; }
        [data-testid="stFileUploader"] section * { color: var(--navy); }
        [data-testid="stFileUploader"] section small, [data-testid="stFileUploader"] section span { color: var(--slate); }
        [data-testid="stFileUploader"] section button { background: #fff; }
        [data-testid="stMain"] [data-testid="stWidgetLabel"] p { font-weight: 700; font-size: 13px; }
        [data-testid="stAlert"] { border: 1px solid #dbeafe; border-radius: 12px; background: var(--soft); color: var(--navy); }
        [data-testid="stAlert"] * { color: var(--navy); }
        [data-testid="stMetric"] { padding: 14px 16px; border: 1px solid var(--line); border-radius: 14px; background: var(--soft); }
        [data-testid="stMetricLabel"] p { color: var(--slate); font-size: 12px; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; }
        [data-testid="stMetricValue"] { color: var(--blue-dark); font-weight: 800; letter-spacing: -.5px; }
        [data-testid="stExpander"], [data-testid="stExpander"] details { border: 1px solid var(--line) !important; border-radius: 14px; background: #fff; }
        [data-testid="stExpander"] summary { padding: .7rem 1rem; font-weight: 700; }
        [data-testid="stExpander"] summary:hover { color: var(--blue-dark); }
        [data-testid="stMain"] h2, [data-testid="stMain"] h3 { font-size: 16px; font-weight: 800; letter-spacing: -.2px; margin-top: .4rem; padding: 0; }
        [data-testid="stMain"] [data-testid="stTextArea"] textarea { border-radius: 12px; font-size: 14px; }
        [data-testid="stMain"] [data-testid="stSpinner"] { color: var(--slate); }
        [data-testid="stLinkButton"] a { border-radius: 10px; border: 1px solid var(--line); color: #1e293b; font-weight: 700; background: #fff; }
        .stHorizontalBlock [data-testid="stCaptionContainer"] { line-height: 1.45; }
        [data-testid="stHeader"] { display: none; }
        [data-testid="stAppViewContainer"]:has(.st-key-message-shell) [data-testid="stMainBlockContainer"] {
            width: min(1200px, calc(100% - 48px));
            max-width: 1200px;
            height: min(760px, calc(100vh - 56px));
            min-height: min(620px, calc(100vh - 56px));
            margin: 28px auto;
            padding: 0;
            border: 1px solid #dbe4f3;
            border-radius: 20px;
            overflow: hidden;
            background: #fff;
            box-shadow: 0 12px 40px rgba(30,64,175,.08);
        }
        [data-testid="stAppViewContainer"]:has(.st-key-message-shell) [data-testid="stMainBlockContainer"] > div > [data-testid="stVerticalBlock"] {
            height: 100%;
            min-height: 0;
            gap: 0;
            overflow: hidden;
        }
        .st-key-message-shell {
            position: absolute;
            inset: 0;
            min-height: 0;
            overflow: hidden;
        }
        .st-key-message-shell > [data-testid="stLayoutWrapper"] {
            height: 100% !important;
            min-height: 0;
            flex: 1 1 0%;
            overflow: hidden;
        }
        .st-key-message-shell [data-testid="stLayoutWrapper"]:has(> .st-key-message-right) {
            height: 100% !important;
            min-height: 0;
            flex: 1 1 0%;
        }
        .st-key-message-shell [data-testid="stHorizontalBlock"] {
            height: 100% !important;
            min-height: 0;
            align-items: stretch;
            gap: 0;
        }
        .st-key-message-shell [data-testid="stColumn"] {
            display: flex;
            flex-direction: column;
            height: 100% !important;
            align-self: stretch !important;
            min-height: 0;
        }
        .st-key-message-shell [data-testid="stColumn"]:has(.st-key-message-left) {
            background: linear-gradient(145deg, #f4f7fd 0%, #edf4ff 100%);
            border-right: 1px solid #dbe4f3;
            overflow: hidden;
        }
        .st-key-message-shell [data-testid="stColumn"]:has(.st-key-message-right) {
            background: #fff;
            overflow: hidden;
        }
        .st-key-message-left {
            flex: 1 1 auto;
            width: 100%;
            height: 100%;
            min-height: 0;
            box-sizing: border-box;
            padding: 32px;
            background: transparent;
            overflow-y: auto;
        }
        .st-key-message-right {
            display: flex;
            flex: 1 1 auto;
            flex-direction: column;
            width: 100%;
            height: 100%;
            min-height: 0;
            box-sizing: border-box;
            padding: 40px clamp(24px, 7.4%, 54px) 18px;
            background: #fff;
            overflow: hidden;
        }
        .st-key-message-right hr {
            margin: 0;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stHorizontalBlock"] {
            gap: 14px;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stWidgetLabel"] {
            min-height: 16px;
            margin-bottom: 2px;
            line-height: 16px;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stWidgetLabel"] * {
            font-size: 13px;
            line-height: 16px;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stTextInputRootElement"] {
            border-radius: 10px;
            overflow: hidden;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stTextInput"] input {
            font-size: 14px;
            padding-top: 6px;
            padding-bottom: 6px;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stFileUploader"] {
            margin-top: 0;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stFileUploader"] section {
            padding: .35rem;
            border: 1px dashed #cbd5e1;
            border-radius: 10px;
            background: #f8fbff;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stFormSubmitButton"] button {
            min-height: 38px;
            border-radius: 10px;
            border-color: #2563eb;
            color: #fff;
            background: #2563eb;
            box-shadow: none;
            font-size: 13px;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stFormSubmitButton"] button p {
            color: #fff;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stFormSubmitButton"] button[kind="secondaryFormSubmit"] {
            border-color: #2563eb;
            color: #2563eb;
            background: #fff;
        }
        .st-key-message-right [data-testid="stForm"] [data-testid="stFormSubmitButton"] button[kind="secondaryFormSubmit"] p {
            color: #2563eb;
        }
        .st-key-message-right .message-questions-ready {
            margin: 0;
            color: #0f172a;
            font-size: 14px;
            font-weight: 700;
        }
        .st-key-message-right .st-key-choose {
            margin-top: 8px;
        }
        .st-key-message-right .st-key-choose [data-testid="stHorizontalBlock"] {
            gap: 14px;
        }
        .st-key-message-right .st-key-choose button:not([kind="primary"]) {
            border-color: #2563eb;
            color: #2563eb;
            background: #fff;
        }
        .st-key-message-right .st-key-choose button:not([kind="primary"]) p {
            color: #2563eb;
        }
        .st-key-message-right .st-key-choose button[kind="primary"] p {
            color: #fff;
        }
        .st-key-message-right > [data-testid="stLayoutWrapper"]:has(.st-key-chat-history) {
            height: 0;
            min-height: 0;
            flex: 1 1 0%;
            overflow: hidden;
        }
        .st-key-message-right > [data-testid="stElementContainer"]:has([data-testid="stChatInput"]) {
            flex: 0 0 auto;
            margin-top: auto;
        }
        .st-key-message-right .st-key-chat-history {
            height: 100%;
            max-height: none;
            min-height: 0;
            padding: 4px 4px 16px 0;
            overflow-y: auto;
            scrollbar-width: thin;
            scrollbar-color: #cbd5e1 transparent;
        }
        .message-brand-heading {
            margin: 0 0 8px;
            color: #0f172a;
            font-size: 30px;
            font-weight: 800;
            letter-spacing: -.8px;
        }
        .message-brand-lead {
            margin: 0 0 4px;
            color: #1d4ed8;
            font-size: 17px;
            font-weight: 800;
        }
        .message-brand-copy {
            margin: 0 0 22px;
            color: #475569;
            font-size: 15px;
            line-height: 1.55;
        }
        .message-art {
            width: 100%;
            max-height: 160px;
            margin-bottom: 16px;
            border-radius: 16px;
            display: block;
        }
        .message-feature-list {
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        .message-feature {
            display: flex;
            align-items: center;
            gap: 12px;
            color: #0f172a;
            font-size: 14px;
            font-weight: 700;
        }
        .message-feature-icon {
            display: grid;
            flex: 0 0 36px;
            width: 36px;
            height: 36px;
            place-items: center;
            border-radius: 10px;
            background: #dbeafe;
            color: #2563eb;
        }
        .message-feature-icon svg {
            width: 18px;
            height: 18px;
        }
        .st-key-chat-history [data-testid="stVerticalBlock"] { gap: .55rem; }
        [data-testid="stAppViewContainer"]:has(.st-key-message-shell) [data-testid="stChatInput"] {
            position: relative;
            width: 100%;
            max-width: none;
            min-height: 54px;
            border: 1px solid #cbd5e1;
            border-radius: 12px;
            background: #fff;
            box-shadow: 0 8px 24px rgba(15,23,42,.06);
        }
        [data-testid="stAppViewContainer"]:has(.st-key-message-shell) [data-testid="stChatInput"]:focus-within {
            border-color: #93c5fd;
            box-shadow: 0 0 0 3px rgba(37,99,235,.10);
        }
        @media (max-width: 900px) {
            [data-testid="stAppViewContainer"]:has(.st-key-message-shell) [data-testid="stMainBlockContainer"] {
                width: calc(100% - 24px);
                height: calc(100vh - 24px);
                min-height: min(560px, calc(100vh - 24px));
                margin: 12px auto;
            }
            .st-key-message-shell [data-testid="stHorizontalBlock"] {
                height: 100% !important;
                flex-direction: column;
            }
            .st-key-message-shell [data-testid="stColumn"]:has(.st-key-message-left) {
                flex: 0 0 42% !important;
                height: auto !important;
                width: 100% !important;
                max-width: 100% !important;
                min-height: 0;
            }
            .st-key-message-shell [data-testid="stColumn"]:has(.st-key-message-right) {
                flex: 1 1 0 !important;
                height: auto !important;
                width: 100% !important;
                max-width: 100% !important;
                min-height: 0;
            }
            .st-key-message-left {
                height: 100%;
                min-height: 0;
                max-height: 100%;
                padding: 22px 20px;
                border-right: 0;
                border-bottom: 1px solid #dbe4f3;
                overflow-y: auto;
            }
            .message-brand-heading {
                font-size: 24px;
            }
            .message-brand-copy {
                margin-bottom: 12px;
            }
            .message-art {
                max-height: 120px;
                margin-bottom: 12px;
            }
            .message-feature-list {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 8px 10px;
            }
            .message-feature {
                font-size: 12px;
            }
            .message-feature-icon {
                flex-basis: 34px;
                width: 34px;
                height: 34px;
            }
            .st-key-message-right {
                height: 100%;
                min-height: 0;
                padding: 18px clamp(20px, 7.4%, 54px) 10px;
            }
        }
        @media (max-width: 640px) {
            :root { --gutter: 0px; }
            [data-testid="stMainBlockContainer"] { max-width: 100%; height: 100vh; border-radius: 0; border: 0; }
            [data-testid="stBottomBlockContainer"] { padding-bottom: 14px; }
            [data-testid="stAppViewContainer"]:has(.st-key-message-shell) [data-testid="stMainBlockContainer"] {
                width: 100%;
                height: 100vh;
                min-height: 0;
                margin: 0;
                border: 0;
                border-radius: 0;
            }
            .st-key-message-shell [data-testid="stColumn"]:has(.st-key-message-left) {
                flex-basis: 42% !important;
            }
            .st-key-message-shell [data-testid="stColumn"]:has(.st-key-message-right) {
                flex-basis: 58% !important;
            }
            .st-key-message-shell [data-testid="stHorizontalBlock"] {
                height: 100% !important;
            }
            .st-key-message-left {
                min-height: 0;
                padding: 18px 16px;
                overflow-y: auto;
            }
            .message-brand-heading {
                font-size: 22px;
            }
            .message-brand-lead {
                margin-bottom: 2px;
                font-size: 14px;
            }
            .message-brand-copy {
                margin-bottom: 6px;
                font-size: 12px;
            }
            .message-art {
                max-height: 100px;
                margin: 6px 0 10px;
            }
            .message-feature-list {
                grid-template-columns: 1fr 1fr;
                gap: 7px;
            }
            .message-feature {
                gap: 7px;
                font-size: 11px;
                line-height: 1.25;
            }
            .message-feature-icon {
                flex-basis: 30px;
                width: 30px;
                height: 30px;
            }
            .st-key-message-right {
                padding: 12px clamp(18px, 7.4%, 28px) 8px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    if st.session_state.get("step") in ("video", "text", "scorecard"):
        st.markdown("<style>:root { --card-w: 960px; }</style>", unsafe_allow_html=True)


def clear_session():
    # Return every saved value to a fresh Screen 1 state.
    account_email = st.session_state.get("authenticated_email")
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    if account_email:
        st.session_state.authenticated_email = account_email
    st.session_state.step = "name"
    st.session_state.chat = [
        {
            "who": "assistant",
            "text": "Hi! What's your name?",
            "typing_pending": True,
        }
    ]
    st.session_state.minutes_left = None
    st.session_state.minutes_checked = False


def initialise_session():
    # Fill session defaults only when this browser tab is first opened.
    if "step" not in st.session_state:
        clear_session()


def show_topbar():
    # Card header: brand on the left, account chip on the right, actions in the same strip.
    account_email = st.session_state.get("authenticated_email")
    with st.container(key="cardhead"):
        st.markdown(
            f"""
            <div class="card-head">
                <div class="brand">
                    <span class="brand-mark">
                        <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                            <path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/>
                            <path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/>
                            <circle cx="12" cy="12" r="2" fill="white"/>
                        </svg>
                    </span>
                    <span><strong>AI Interviewer</strong><small><i></i>RAHUL IS ONLINE</small></span>
                </div>
                <div class="chip"><span>
                    <svg viewBox="0 0 24 24" fill="none" stroke="#2563eb" stroke-width="2" stroke-linecap="round">
                        <circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/></svg></span>{account_email or "Guest demo"}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if account_email:
            _, logout = st.columns([3.9, 1])
            with logout:
                if st.button("Log out", use_container_width=True, key="topbar_logout"):
                    clear_session()
                    st.session_state.pop("authenticated_email", None)
                    st.query_params.clear()
                    st.query_params["view"] = "login"
                    st.rerun()


def show_hero():
    # Short intro line inside the card.
    st.markdown(
        '<p class="intro">Practise a real interview with an AI video interviewer. It takes about 5 minutes.</p>',
        unsafe_allow_html=True,
    )


USER_ICON = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="#2563eb" stroke-width="2" stroke-linecap="round">'
    '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/></svg>'
)


def rahul_html(body):
    # One Rahul bubble: monogram avatar, name line, then the message body.
    return (
        '<div class="msg ai"><div class="av">P</div><div class="bubble">'
        '<span class="who">RAHUL · AI INTERVIEWER</span>' + body + "</div></div>"
    )


def user_html(text):
    # One user bubble on the right with the user icon.
    return (
        '<div class="msg me"><div class="av user">' + USER_ICON + "</div>"
        '<div class="bubble">' + html.escape(text) + "</div></div>"
    )


def show_rahul_message(text, animate=True):
    # Show typing dots for a moment before a newly sent message.
    slot = st.empty()
    if animate:
        slot.markdown(
            rahul_html('<span class="typing"><i></i><i></i><i></i></span>'),
            unsafe_allow_html=True,
        )
        time.sleep(1.4)
    slot.markdown(rahul_html(html.escape(text)), unsafe_allow_html=True)


def check_free_minutes():
    # Check Beyond Presence once and keep the result for this session.
    if not st.session_state.get("minutes_checked", False):
        with st.spinner("Checking free avatar minutes..."):
            st.session_state.minutes_left = get_minutes_left()
        st.session_state.minutes_checked = True


def show_minutes():
    # Show a number, unknown, or the low-minutes warning.
    minutes = st.session_state.get("minutes_left")
    shown = int(minutes) if isinstance(minutes, (int, float)) else "unknown"
    st.markdown(
        f"""
        <div class="minutes"><svg viewBox="0 0 24 24" fill="none" stroke="#2563eb" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>
        Free avatar minutes left this month: <b>{shown}</b></div>
        """,
        unsafe_allow_html=True,
    )
    if isinstance(minutes, (int, float)) and int(minutes) < 2:
        st.warning(
            "The free avatar minutes for this month are used up. "
            "You can still practise in Text mode."
        )


def show_chat():
    # Display chat history in the order it was added.
    for message in st.session_state.chat:
        if message["who"] == "assistant":
            animate = message.pop("typing_pending", False)
            show_rahul_message(message["text"], animate=animate)
        elif message["who"] == "user":
            st.markdown(user_html(message["text"]), unsafe_allow_html=True)
        else:
            st.chat_message(message["who"]).write(message["text"])


MESSAGE_FEATURES = (
    ("Questions from your resume", '<path d="M6 2h9l5 5v15H6zM14 2v6h6M9 13h8M9 17h6"/>'),
    ("Focused 5-minute session", '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>'),
    ("Feedback on every answer", '<path d="M4 4h16v12H9l-5 4zM8 10l3 3 5-6"/>'),
    ("Skill gaps spotted", '<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5M8 11h6"/>'),
    ("One project to build next", '<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 13v1h8v-1a7 7 0 0 0-4-13z"/>'),
)


def render_message_left():
    features = "".join(
        '<div class="message-feature"><span class="message-feature-icon">'
        + '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
        + icon_path
        + "</svg>"
        + "</span><span>"
        + label
        + "</span></div>"
        for label, icon_path in MESSAGE_FEATURES
    )
    st.markdown(
        f"""
        <h1 class="message-brand-heading">AI Interviewer</h1>
        <p class="message-brand-lead">Practise your next interview</p>
        <p class="message-brand-copy">A real interview with Rahul, built around your resume.</p>
        <svg class="message-art" viewBox="0 0 352 180" role="img" aria-label="Video interview">
            <rect width="352" height="180" rx="16" fill="#dbeafe"/>
            <circle cx="176" cy="68" r="30" fill="#2563eb"/>
            <path d="M116 156c0-34 27-52 60-52s60 18 60 52z" fill="#2563eb"/>
            <rect x="262" y="118" width="74" height="48" rx="8" fill="#fff"/>
            <circle cx="299" cy="135" r="9" fill="#94a3b8"/>
            <path d="M283 162c0-22 32-22 32 0z" fill="#94a3b8"/>
            <rect x="16" y="16" width="70" height="24" rx="12" fill="#fff"/>
            <circle cx="30" cy="28" r="5" fill="#16a34a"/>
            <text x="42" y="33" font-size="13" fill="#0f172a">Rahul</text>
        </svg>
        <div class="message-feature-list">{features}</div>
        """,
        unsafe_allow_html=True,
    )


def begin_message_page():
    shell = st.container(key="message-shell")
    with shell:
        left, right = st.columns([0.35, 0.65], gap="small")
    return left, right


def render_message_setup_form(questions_ready=False):
    st.session_state.setdefault("setup_name", st.session_state.get("name", ""))
    st.session_state.setdefault("setup_role", st.session_state.get("role", ""))
    with st.form(key="message-setup-form", border=False):
        name_column, role_column = st.columns(2, gap="small")
        with name_column:
            name = st.text_input("Name", max_chars=40, key="setup_name")
        with role_column:
            role = st.text_input(
                "Role you are applying for",
                max_chars=60,
                key="setup_role",
            )
        uploaded = st.file_uploader(
            "Resume (PDF, up to 5 MB)",
            type=["pdf"],
            max_upload_size=5,
            key="setup_resume",
        )
        submitted = st.form_submit_button(
            "Create my questions",
            type="secondary" if questions_ready else "primary",
            use_container_width=True,
            key="ready_create_questions" if questions_ready else "setup_create_questions",
        )
    return name, role, uploaded, submitted


def submit_message_setup_form(name, role, uploaded):
    if not name.strip():
        st.error("Please type your name so I know what to call you.")
        return
    if not role.strip():
        st.error("Please type the role you are applying for.")
        return
    if uploaded is None:
        st.error("Please upload your resume as a PDF.")
        return
    st.session_state.name = clean_one_line(name, 40)
    st.session_state.role = clean_one_line(role, 60)
    st.session_state.chat = [
        {"who": "user", "text": st.session_state.name},
        {
            "who": "assistant",
            "text": (
                f"Nice to meet you, {st.session_state.name}! "
                "Which role are you applying for?"
            ),
            "typing_pending": True,
        },
        {"who": "user", "text": st.session_state.role},
        {
            "who": "assistant",
            "text": "Great. Please upload your resume as a PDF.",
            "typing_pending": True,
        },
    ]
    process_resume_and_generate_questions(uploaded)


def logout_from_setup():
    clear_session()
    st.session_state.pop("authenticated_email", None)
    st.query_params.clear()
    st.query_params["view"] = "login"
    st.rerun()


def show_name_screen():
    # Collect setup details together before using the existing resume workflow.
    check_free_minutes()
    render_details_page(submit_message_setup_form, logout_from_setup)


def show_role_screen():
    # Collect the role while keeping earlier chat messages visible.
    left, right = begin_message_page()
    with left:
        with st.container(key="message-left"):
            render_message_left()
    with right:
        with st.container(key="message-right"):
            with st.container(key="chat-history"):
                show_hero()
                show_minutes()
                show_chat()
                st.caption("For example: AI Engineer, Software Developer")
            submitted = st.chat_input("Type the role, for example AI Engineer")
    if submitted is not None:
        if not submitted.strip():
            st.error("Please type the role you are applying for.")
            return
        st.session_state.role = clean_one_line(submitted, 60)
        st.session_state.chat.append({"who": "user", "text": st.session_state.role})
        st.session_state.chat.append(
            {
                "who": "assistant",
                "text": "Great. Please upload your resume as a PDF.",
                "typing_pending": True,
            }
        )
        st.session_state.step = "resume"
        st.rerun()


def show_resume_screen():
    # Keep the existing resume step available for sessions already in progress.
    left, right = begin_message_page()
    with left:
        with st.container(key="message-left"):
            render_message_left()
    with right:
        with st.container(key="message-right"):
            with st.container(key="chat-history"):
                show_hero()
                show_minutes()
                show_chat()
                uploaded = st.file_uploader(
                    "Upload your resume (PDF only, up to 5 MB)",
                    type=["pdf"],
                    max_upload_size=5,
                )
                continue_clicked = st.button("Continue", disabled=uploaded is None, key="resume_continue")
    if continue_clicked:
        process_resume_and_generate_questions(uploaded)
    st.caption(
        "Your resume text is sent to an AI service to write your questions. "
        "This app does not store it anywhere."
    )


def process_resume_and_generate_questions(uploaded):
    try:
        with st.spinner("Reading your resume..."):
            resume_text = read_resume(uploaded)
        st.session_state.resume_text = resume_text
    except Exception as error:
        st.error(str(error))
        return
    try:
        with st.spinner("Writing your interview questions..."):
            questions = make_questions(st.session_state.role, resume_text)
    except Exception as error:
        st.error(str(error))
        st.button("Try again", key="try_questions")
        return
    st.session_state.questions = questions
    st.session_state.chat.append(
        {
            "who": "assistant",
            "text": (
                f"Your {len(questions)} questions are ready, "
                f"{st.session_state.name}."
            ),
        }
    )
    st.session_state.chat.append(
        {
            "who": "assistant",
            "text": "How would you like to take the interview?",
            "typing_pending": True,
        }
    )
    st.session_state.step = "choose"
    st.rerun()


def show_choose_screen():
    # Show generated questions as ready and keep the existing mode actions.
    left, right = begin_message_page()
    with left:
        with st.container(key="message-left"):
            render_message_left()
    with right:
        with st.container(key="message-right"):
            name, role, uploaded, submitted = render_message_setup_form(
                questions_ready=True
            )
            if submitted:
                submit_message_setup_form(name, role, uploaded)
            st.divider()
            question_count = len(st.session_state.questions)
            display_name = html.escape(str(st.session_state.name))
            st.markdown(
                f'<p class="message-questions-ready">Your {question_count} '
                f'questions are ready, {display_name}.</p>',
                unsafe_allow_html=True,
            )
            choose = st.container(key="choose")
            with choose:
                mode_left, mode_right = st.columns(2)
            minutes = st.session_state.get("minutes_left")
            blocked = isinstance(minutes, int) and minutes < 2
            with mode_left:
                video_clicked = st.button(
                    "Start video interview",
                    type="primary",
                    disabled=blocked,
                    use_container_width=True,
                )
            with mode_right:
                text_clicked = st.button(
                    "Use text mode",
                    use_container_width=True,
                )
    if video_clicked:
        try:
            with st.spinner("Getting your video interviewer ready..."):
                agent_id = create_interviewer(
                    st.session_state.name,
                    st.session_state.role,
                    st.session_state.questions,
                )
        except Exception as error:
            st.error(str(error))
            return
        st.session_state.agent_id = agent_id
        st.session_state.mode = "video"
        st.session_state.step = "video"
        st.rerun()
    if text_clicked:
        st.session_state.mode = "text"
        st.session_state.step = "text"
        st.rerun()


def show_video_screen():
    # Embed the selected interviewer and offer a direct link.
    st.title(f"Your interview, {st.session_state.name}")
    st.write(
        "Allow your microphone when your browser asks. "
        "The interviewer will greet you and ask 2 short questions, one at a time. "
        "Speak your answer, then wait for the next question. "
        "The interview lasts about two minutes and ends by itself after at most 3 minutes."
    )
    agent_id = st.session_state.agent_id
    html = (
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>'
    )
    components.html(html, height=620)
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview", type="primary"):
        st.session_state.step = "scoring"
        st.rerun()


def show_text_screen():
    # Collect each answer in a text box.
    st.title(f"Text interview for {st.session_state.role}")
    st.write("Answer each question in a few sentences.")
    answers = []
    for index, question in enumerate(st.session_state.questions):
        st.markdown(f"**Question {index + 1} of 3: {question}**")
        answers.append(
            st.text_area(
                f"Answer {index + 1}",
                height=150,
                placeholder="Type your answer here",
                label_visibility="collapsed",
                key=f"text_answer_{index}",
            )
        )
    if st.button("Submit my answers", type="primary"):
        if not any(answer.strip() for answer in answers):
            st.error("Please answer at least one question before submitting.")
            return
        st.session_state.answers = [answer.strip() for answer in answers]
        st.session_state.step = "scoring"
        st.rerun()


def build_text_conversation():
    # Convert text answers into the format sent to the Groq scorer.
    lines = []
    for index, (question, answer) in enumerate(
        zip(st.session_state.questions, st.session_state.answers)
    ):
        lines.append(f"Question {index + 1}: {question}")
        lines.append(f"Answer {index + 1}: {answer}")
    return "\n".join(lines)


def show_scoring_screen():
    # Fetch a video transcript when needed, then score both modes.
    if st.session_state.mode == "video":
        try:
            with st.spinner("Collecting what was said in your interview..."):
                conversation = get_conversation_text(st.session_state.agent_id)
            st.session_state.conversation_text = conversation
        except Exception as error:
            st.error(str(error))
            left, right = st.columns(2)
            with left:
                if st.button("Try again"):
                    st.rerun()
            with right:
                if "I didn't hear" in str(error):
                    if st.button("Try the video interview again"):
                        st.session_state.step = "choose"
                        st.rerun()
                elif st.button("Use text mode"):
                    st.session_state.mode = "text"
                    st.session_state.answers = ["", "", ""]
                    st.session_state.step = "text"
                    st.rerun()
            if "I didn't hear" not in str(error):
                if st.button("Use text mode", key="score_text_fallback"):
                    st.session_state.mode = "text"
                    st.session_state.answers = ["", "", ""]
                    st.session_state.step = "text"
                    st.rerun()
            return
    else:
        conversation = build_text_conversation()
    try:
        with st.spinner("Scoring your answers..."):
            result = score_interview(
                st.session_state.role,
                st.session_state.resume_text,
                st.session_state.questions,
                conversation,
            )
    except Exception as error:
        st.error(str(error))
        if st.button("Try again", key="try_scoring"):
            st.rerun()
        return
    st.session_state.result = result
    st.session_state.step = "scorecard"
    st.rerun()


def show_scorecard_screen():
    # Display the saved scorecard and offer a fresh interview.
    st.title("Your interview scorecard")
    st.write(f"{st.session_state.name} · {st.session_state.role}")
    result = st.session_state.result
    left, right = st.columns(2)
    with left:
        st.metric("Interview score", f"{result['interview_score']} / 100")
    with right:
        st.metric("Resume fit for this role", f"{result['resume_fit_percent']}%")
    st.subheader("How you did, question by question")
    for index, answer in enumerate(result["answers"]):
        title = f"Q{index + 1}: {answer['question']}  ·  {answer['score']}/10"
        with st.expander(title):
            st.write("What you said:")
            st.write(answer["summary"])
            st.write("What was missing:")
            if answer["missing"]:
                for missing in answer["missing"]:
                    st.write(f"- {missing}")
            else:
                st.write("Nothing important was missing.")
    st.subheader("Skills missing from your resume")
    for skill in result["missing_skills"]:
        st.write(f"- {skill}")
    st.subheader("One project to add to your resume")
    st.info(result["project_idea"])
    if st.button("Start a new interview", type="primary"):
        clear_session()
        st.rerun()


initialise_session()
apply_dashboard_styles()

if st.session_state.step not in ("name", "role", "resume", "choose"):
    show_topbar()

if st.session_state.step == "name":
    show_name_screen()
elif st.session_state.step == "role":
    show_role_screen()
elif st.session_state.step == "resume":
    show_resume_screen()
elif st.session_state.step == "choose":
    show_choose_screen()
elif st.session_state.step == "video":
    show_video_screen()
elif st.session_state.step == "text":
    show_text_screen()
elif st.session_state.step == "scoring":
    show_scoring_screen()
elif st.session_state.step == "scorecard":
    show_scorecard_screen()
