from __future__ import annotations

import streamlit as st
from pathlib import Path

from backend.db import init_db


def main():
    st.set_page_config(page_title="VeriTrust – AI + Blockchain Skill Credibility", layout="wide")
    st.markdown(
        """
        <style>
        :root{--brand:#4f46e5;--ok:#16a34a;--warn:#f59e0b;--danger:#dc2626;--muted:#6b7280}
        html, body, .stApp{background:black!important; font-family:ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, "Apple Color Emoji", "Segoe UI Emoji"}
        [data-testid="stSidebar"]{background:black ;border-right:1px solid #e5e7eb}
        .block-container{max-width: 1100px; padding-top: 0.5rem}
        .vt-badge{display:inline-block;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:600;color:white}
        .vt-badge-ok{background:var(--ok)}
        .vt-badge-warn{background:var(--warn)}
        .vt-badge-danger{background:var(--danger)}
        .vt-card{border:1px solid #e5e7eb;border-radius:12px;padding:14px 16px;margin-bottom:12px;background:#ffffff}
        .vt-section{padding:8px 0;margin:8px 0}
        .vt-heading{font-weight:700;color:#111827}
        .vt-sub{color:var(--muted);font-size:14px}
        .css-18ni7ap.e8zbici2{padding-top:1rem}
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.title("VeriTrust – AI + Blockchain Skill Credibility System")
    st.markdown("""Welcome to VeriTrust. Use the sidebar to navigate between roles:
    - Organization: upload blueprints or issue certs and manage requests
    - Employee: verify your certificate and showcase GitHub skills
    - Recruiter: search, review, and download verified reports
    """)
    init_db()
    st.success("Database initialized. Go to pages to get started.")


if __name__ == "__main__":
    main()
