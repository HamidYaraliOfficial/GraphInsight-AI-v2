"""Styling (RTL Persian UI, dark/light), cards and small widgets."""
from __future__ import annotations

import streamlit as st

LIGHT = {"bg": "#F5F7FB", "card": "#FFFFFF", "text": "#1B2433", "muted": "#667085", "accent": "#2E6BE6", "border": "#E4E7EC"}
DARK = {"bg": "#0F1522", "card": "#182133", "text": "#E7ECF5", "muted": "#9AA4B8", "accent": "#5B8CFF", "border": "#2A3550"}


def inject_css(theme: str = "light"):
    c = DARK if theme == "dark" else LIGHT
    st.markdown(f"""
<style>
@import url('https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/Vazirmatn-font-face.css');
html, body, [class*="css"], .stMarkdown, .stText, label, p, h1, h2, h3, h4, li, .stButton button, .stSelectbox, .stTabs {{
  font-family: Vazirmatn, Tahoma, 'Segoe UI', sans-serif !important; }}
.stApp {{ background: {c['bg']}; color: {c['text']}; }}
.main .block-container {{ direction: rtl; text-align: right; padding-top: 1.2rem; max-width: 1400px; }}
section[data-testid="stSidebar"] > div {{ direction: rtl; text-align: right; background: {c['card']}; }}
section[data-testid="stSidebar"] * {{ color: {c['text']}; }}
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp p, .stApp label, .stApp li {{ color: {c['text']}; }}
[data-testid="stDataFrame"], .js-plotly-plot, code, pre, .ltr {{ direction: ltr; text-align: left; }}
.gi-card {{ background: {c['card']}; border: 1px solid {c['border']}; border-radius: 14px; padding: 16px 18px;
  box-shadow: 0 1px 3px rgba(16,24,40,.06); margin-bottom: 10px; }}
.gi-kpi {{ font-size: 1.9rem; font-weight: 800; color: {c['accent']}; direction: ltr; text-align: right; }}
.gi-kpi-label {{ color: {c['muted']}; font-size: .9rem; }}
.gi-hero {{ background: linear-gradient(120deg, #1F3A5F 0%, #2E6BE6 60%, #6E8BFF 100%); color: white; border-radius: 18px;
  padding: 22px 26px; margin-bottom: 16px; }}
.gi-hero h1 {{ color: white !important; margin: 0; font-size: 2rem; }}
.gi-hero p {{ color: #E6EEFF !important; margin: 4px 0 0 0; }}
.gi-badge {{ display:inline-block; padding: 2px 10px; border-radius: 999px; font-size: .78rem; margin-left: 6px;
  background: {c['border']}; color: {c['text']}; }}
.gi-ok {{ background: #D1FADF; color: #05603A; }} .gi-warn {{ background: #FEF0C7; color: #93370D; }}
.gi-bad {{ background: #FEE4E2; color: #912018; }}
.stTabs [data-baseweb="tab-list"] {{ direction: rtl; }}
</style>""", unsafe_allow_html=True)


def hero(title: str, subtitle: str):
    st.markdown(f'<div class="gi-hero"><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)


def kpi(col, label: str, value, icon: str = ""):
    col.markdown(f'<div class="gi-card"><div class="gi-kpi-label">{icon} {label}</div><div class="gi-kpi">{value}</div></div>',
                 unsafe_allow_html=True)


def badge(text: str, level: str = "") -> str:
    cls = {"ok": "gi-ok", "warn": "gi-warn", "bad": "gi-bad"}.get(level, "")
    return f'<span class="gi-badge {cls}">{text}</span>'


def conf_badge(v: float) -> str:
    lvl = "ok" if v >= 0.75 else "warn" if v >= 0.5 else "bad"
    return badge(f"{v * 100:.0f}%", lvl)


def card(html: str):
    st.markdown(f'<div class="gi-card">{html}</div>', unsafe_allow_html=True)
