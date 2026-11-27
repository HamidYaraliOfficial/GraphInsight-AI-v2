"""Page 1 — Overview."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from config.settings import APP_NAME, AUTHOR_EN, AUTHOR_FA, VERSION
from core.axis_detector import ocr_available
from dashboard.components import state, ui


def render():
    ui.hero(APP_NAME, "تبدیل تصویر نمودار علمی به داده عددی، معادله، تحلیل آماری و گزارش پژوهشی — "
                      f"نسخه {VERSION} | سازنده: {AUTHOR_FA} ({AUTHOR_EN})")
    s = state.manager().db.stats()
    c = st.columns(6)
    ui.kpi(c[0], "پروژه‌ها", s["projects"], "📁")
    ui.kpi(c[1], "تصاویر پردازش‌شده", s["images"], "🖼️")
    ui.kpi(c[2], "نمودارهای شناسایی‌شده", s["charts"], "📈")
    ui.kpi(c[3], "سری‌های داده", s["series"], "〰️")
    ui.kpi(c[4], "نقاط استخراج‌شده", f"{s['points']:,}", "📍")
    ui.kpi(c[5], "معادلات برازش‌شده", s["fits"], "∑")
    left, right = st.columns([2, 1])
    with left:
        st.subheader("پروژه‌های اخیر")
        rows = state.manager().list()[:10]
        if rows:
            df = pd.DataFrame(rows)[["name", "chart_type", "n_series", "n_points", "n_fits", "status", "modified_at"]]
            df.columns = ["نام", "نوع نمودار", "سری‌ها", "نقاط", "مدل‌ها", "وضعیت", "آخرین تغییر"]
            st.dataframe(df, use_container_width=True, hide_index=True)
            pick = st.selectbox("باز کردن پروژه", [r["id"] for r in rows], format_func=lambda i: next(r["name"] for r in rows if r["id"] == i))
            if st.button("📂 باز کردن", key="open_recent"):
                p = state.manager().open(pick)
                state.set_project(p, {})
                state.ensure_images()
                state.flash(f"پروژه «{p.name}» باز شد.")
                st.session_state.page = "processing"
                st.rerun()
        else:
            st.info("هنوز پروژه‌ای وجود ندارد. از منوی «تحلیل جدید» شروع کنید.")
    with right:
        st.subheader("وضعیت سیستم")
        o = ocr_available()
        if o["available"]:
            ui.card(f"✅ OCR (Tesseract) فعال است — نسخه {o.get('version')}")
        else:
            ui.card("⚠️ Tesseract OCR نصب نیست. تشخیص خودکار اعداد محور غیرفعال است؛ "
                    "کالیبراسیون دستی کاملاً پشتیبانی می‌شود.<br><small class='ltr'>" + o.get("help", "") + "</small>")
        try:
            import cv2  # noqa: F401
            ui.card("✅ OpenCV فعال است")
        except Exception:  # noqa: BLE001
            ui.card("ℹ️ OpenCV یافت نشد — الگوریتم‌های داخلی NumPy استفاده می‌شوند.")
        try:
            import fitz  # noqa: F401
            ui.card("✅ پشتیبانی PDF (PyMuPDF) فعال است")
        except Exception:  # noqa: BLE001
            ui.card("⚠️ PyMuPDF نصب نیست — ورود PDF غیرفعال است.")
        p = state.project()
        if p:
            ui.card(f"<b>پروژه فعال:</b> {p.name}<br>سری‌ها: {len(p.series)} — نقاط: {p.total_points()}<br>"
                    f"کیفیت کلی: {ui.conf_badge(p.quality.get('overall', 0)) if p.quality else '—'}")
