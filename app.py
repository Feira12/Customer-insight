import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Customer Insight",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Session state ----------
if "page" not in st.session_state:
    st.session_state.page = "Overview"
if "theme" not in st.session_state:
    st.session_state.theme = "Light"
if "language" not in st.session_state:
    st.session_state.language = "EN"
if "dataset" not in st.session_state:
    st.session_state.dataset = None
if "dataset_name" not in st.session_state:
    st.session_state.dataset_name = "No dataset uploaded"

EN = {
    "overview": "Overview", "customers": "Customer Data", "segmentation": "Segmentation",
    "analysis": "Segment Analysis", "insights": "Marketing Insights", "settings": "Settings",
    "workspace": "WORKSPACE", "overview_title": "Good to see you. Here's your customer overview.",
    "overview_desc": "A clear view of your customer data and purchasing patterns.",
    "import": "Import data", "total_customers": "Total customers", "total_spending": "Total spending",
    "avg_spending": "Average spending", "segments": "Customer segments",
    "spending_category": "Spending by category", "segment_distribution": "Segment distribution",
    "recent_activity": "Recent activity", "no_data": "Upload a CSV file to start exploring your customers.",
    "upload_title": "Upload customer dataset", "upload_help": "CSV files with customer records are supported.",
    "dataset_preview": "Dataset preview", "rows": "Rows", "columns": "Columns",
    "group_label": "PROJECT TEAM", "group_name": "Group 4", "group_sub": "Customer Insight Project",
    "profile": "Workspace User", "role": "Business Analyst", "placeholder": "This section will be implemented in the next development phase.",
}
ID = {
    "overview": "Ringkasan", "customers": "Data Pelanggan", "segmentation": "Segmentasi",
    "analysis": "Analisis Segmen", "insights": "Wawasan Pemasaran", "settings": "Pengaturan",
    "workspace": "RUANG KERJA", "overview_title": "Selamat datang. Berikut ringkasan pelanggan Anda.",
    "overview_desc": "Pantau data pelanggan dan pola pembelian dalam satu tempat.",
    "import": "Impor data", "total_customers": "Total pelanggan", "total_spending": "Total belanja",
    "avg_spending": "Rata-rata belanja", "segments": "Segmen pelanggan",
    "spending_category": "Belanja per kategori", "segment_distribution": "Distribusi segmen",
    "recent_activity": "Aktivitas terbaru", "no_data": "Unggah file CSV untuk mulai mengeksplorasi pelanggan.",
    "upload_title": "Unggah dataset pelanggan", "upload_help": "Mendukung file CSV berisi data pelanggan.",
    "dataset_preview": "Pratinjau dataset", "rows": "Baris", "columns": "Kolom",
    "group_label": "TIM PROYEK", "group_name": "Kelompok 4", "group_sub": "Proyek Customer Insight",
    "profile": "Pengguna Workspace", "role": "Analis Bisnis", "placeholder": "Bagian ini akan dikembangkan pada tahap berikutnya.",
}
t = ID if st.session_state.language == "ID" else EN

# ---------- Theme ----------
dark = st.session_state.theme == "Dark"
if dark:
    bg, surface, text, muted, line, green, soft = "#101b17", "#17251f", "#edf5f0", "#a2b5aa", "#2a3d34", "#4bd3a0", "#203d31"
else:
    bg, surface, text, muted, line, green, soft = "#f6f8f7", "#ffffff", "#172b26", "#71817b", "#e6ece8", "#087f5b", "#e8f5ee"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root {{ --bg:{bg}; --surface:{surface}; --text:{text}; --muted:{muted}; --line:{line}; --green:{green}; --soft:{soft}; }}
.stApp {{ background:var(--bg); color:var(--text); font-family:'DM Sans',sans-serif; }}
[data-testid="stSidebar"] {{ background:var(--surface); border-right:1px solid var(--line); }}
[data-testid="stSidebar"] > div:first-child {{ padding-top:1.3rem; }}
.brand {{ display:flex; gap:11px; align-items:center; padding:4px 5px 28px; }}
.brand-mark {{ width:38px;height:38px;border-radius:12px;background:var(--green);color:white;display:flex;align-items:center;justify-content:center;font-size:20px; }}
.brand-title {{ font-family:Manrope,sans-serif;font-weight:800;font-size:14px;color:var(--text);line-height:1.2; }}
.brand-sub {{ color:var(--muted);font-size:11px;margin-top:4px; }}
.nav-caption {{ color:var(--muted);font-size:10px;font-weight:700;letter-spacing:1.1px;padding:0 8px 8px; }}
div.stButton > button {{ border:1px solid transparent;border-radius:9px;text-align:left;width:100%;background:transparent;color:var(--muted);font-weight:600;padding:9px 12px; }}
div.stButton > button:hover {{ border-color:var(--line);background:var(--soft);color:var(--green); }}
div.stButton > button[kind="primary"] {{ background:var(--soft);color:var(--green);border-color:transparent; }}
.sidebar-spacer {{ height:22px; }}
.group-box {{ border-top:1px solid var(--line);margin-top:12px;padding:14px 8px 4px; }}
.group-label {{ color:var(--muted);font-size:9px;font-weight:700;letter-spacing:1px; }}
.group-name {{ color:var(--text);font-size:12px;font-weight:700;margin-top:5px; }}
.group-sub {{ color:var(--muted);font-size:10px;margin-top:3px; }}
.profile {{ display:flex;align-items:center;gap:9px;padding:12px 7px 0;margin-top:8px;border-top:1px solid var(--line); }}
.avatar {{ background:var(--soft);color:var(--green);width:32px;height:32px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:800; }}
.profile-name {{ color:var(--text);font-size:11px;font-weight:700; }}
.profile-role {{ color:var(--muted);font-size:10px; }}
h1,h2,h3 {{ font-family:Manrope,sans-serif !important;color:var(--text) !important; }}
h1 {{ font-size:26px !important;letter-spacing:-.7px; }}
h2 {{ font-size:17px !important; }}
p, label, .stMarkdown {{ color:var(--text); }}
.eyebrow {{ color:var(--muted);font-size:10px;font-weight:700;letter-spacing:1px;margin-bottom:5px; }}
.description {{ color:var(--muted);font-size:13px;margin-top:-8px;margin-bottom:22px; }}
.metric-card,.panel {{ background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:17px 18px;min-height:112px; }}
.metric-label {{ color:var(--muted);font-size:11px;font-weight:600; }}
.metric-value {{ color:var(--text);font-family:Manrope,sans-serif;font-size:27px;font-weight:800;margin-top:9px; }}
.metric-note {{ color:var(--muted);font-size:10px;margin-top:2px; }}
.panel {{ min-height:220px; }}
.panel-sub {{ color:var(--muted);font-size:11px;margin-top:-8px;margin-bottom:12px; }}
.notice {{ background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:13px 15px;color:var(--muted);font-size:12px;margin:10px 0 18px; }}
hr {{ border-color:var(--line) !important; }}
[data-testid="stFileUploader"] {{ background:var(--surface);border:1px dashed var(--line);border-radius:10px;padding:10px; }}
.stCaption {{ color:var(--muted) !important; }}
footer {{ visibility:hidden; }}
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown(f"""
    <div class="brand">
      <div class="brand-mark">▥</div>
      <div><div class="brand-title">Customer Insight</div><div class="brand-sub">Analytics workspace</div></div>
    </div>
    <div class="nav-caption">{t['workspace']}</div>
    """, unsafe_allow_html=True)

    pages = [
        ("Overview", "▦", t["overview"]),
        ("Customer Data", "♙", t["customers"]),
        ("Segmentation", "⎇", t["segmentation"]),
        ("Segment Analysis", "▤", t["analysis"]),
        ("Marketing Insights", "✧", t["insights"]),
    ]
    for page_key, icon, label in pages:
        if st.button(f"{icon}   {label}", key=f"nav_{page_key}",
                     type="primary" if st.session_state.page == page_key else "secondary",
                     use_container_width=True):
            st.session_state.page = page_key
            st.rerun()

    st.markdown('<div class="sidebar-spacer"></div>', unsafe_allow_html=True)
    if st.button(f"⚙   {t['settings']}", key="nav_settings",
                 type="primary" if st.session_state.page == "Settings" else "secondary",
                 use_container_width=True):
        st.session_state.page = "Settings"
        st.rerun()

    st.markdown(f"""
    <div class="profile">
      <div class="avatar">WA</div>
      <div><div class="profile-name">{t['profile']}</div><div class="profile-role">{t['role']}</div></div>
    </div>
    <div class="group-box">
      <div class="group-label">{t['group_label']}</div>
      <div class="group-name">{t['group_name']}</div>
      <div class="group-sub">{t['group_sub']}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.caption("DISPLAY")
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("☀ Light", use_container_width=True):
            st.session_state.theme = "Light"
            st.rerun()
    with col_b:
        if st.button("☾ Dark", use_container_width=True):
            st.session_state.theme = "Dark"
            st.rerun()
    if st.button("EN / ID  ·  " + st.session_state.language, use_container_width=True):
        st.session_state.language = "ID" if st.session_state.language == "EN" else "EN"
        st.rerun()

# ---------- Header ----------
page = st.session_state.page
st.markdown(f"<div class='eyebrow'>{t['workspace']}</div>", unsafe_allow_html=True)
st.markdown(f"<h1>{page if st.session_state.language == 'EN' else {'Overview':'Ringkasan','Customer Data':'Data Pelanggan','Segmentation':'Segmentasi','Segment Analysis':'Analisis Segmen','Marketing Insights':'Wawasan Pemasaran','Settings':'Pengaturan'}.get(page,page)}</h1>", unsafe_allow_html=True)

# ---------- Pages ----------
if page == "Overview":
    st.markdown(f"<div class='description'>{t['overview_desc']}</div>", unsafe_allow_html=True)
    upload_col, _ = st.columns([1, 4])
    with upload_col:
        with st.popover("＋ " + t["import"], use_container_width=True):
            file = st.file_uploader(t["upload_title"], type=["csv"], help=t["upload_help"], key="overview_upload")
            if file is not None:
                try:
                    st.session_state.dataset = pd.read_csv(file)
                    st.session_state.dataset_name = file.name
                    st.success(f"{file.name} loaded")
                except Exception as exc:
                    st.error(f"Could not read CSV: {exc}")

    df = st.session_state.dataset
    if df is not None:
        numeric_cols = df.select_dtypes(include="number").columns.tolist()
        total_spend = df[numeric_cols].sum().sum() if numeric_cols else 0
        avg_spend = df[numeric_cols].sum(axis=1).mean() if numeric_cols else 0
        m1, m2, m3, m4 = st.columns(4)
        metrics = [
            (t["total_customers"], f"{len(df):,}", st.session_state.dataset_name),
            (t["total_spending"], f"{total_spend:,.0f}", "Sum of numeric columns"),
            (t["avg_spending"], f"{avg_spend:,.0f}", "Average per record"),
            (t["segments"], "—", "Run segmentation to calculate"),
        ]
        for col, (label, value, note) in zip([m1,m2,m3,m4], metrics):
            with col:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div><div class='metric-note'>{note}</div></div>", unsafe_allow_html=True)
        st.write("")
        left, right = st.columns([1.6, 1])
        with left:
            st.markdown(f"<div class='panel'><h2>{t['spending_category']}</h2><div class='panel-sub'>Sum of numeric fields in the active dataset</div>", unsafe_allow_html=True)
            if numeric_cols:
                sums = df[numeric_cols].sum().sort_values(ascending=False).reset_index()
                sums.columns = ["Category", "Spending"]
                fig = px.bar(sums, x="Category", y="Spending", color_discrete_sequence=[green])
                fig.update_layout(height=300, margin=dict(l=10,r=10,t=10,b=10), paper_bgcolor=surface, plot_bgcolor=surface, font_color=text)
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No numeric columns found in this dataset.")
            st.markdown("</div>", unsafe_allow_html=True)
        with right:
            st.markdown(f"<div class='panel'><h2>{t['dataset_preview']}</h2><div class='panel-sub'>{t['rows']}: {len(df):,} · {t['columns']}: {len(df.columns)}</div></div>", unsafe_allow_html=True)
            st.dataframe(df.head(8), use_container_width=True, hide_index=True)
    else:
        st.markdown(f"<div class='notice'>ⓘ {t['no_data']} The initial sample interface is ready; upload a CSV to show live metrics.</div>", unsafe_allow_html=True)
        m1,m2,m3,m4 = st.columns(4)
        for col,label,value,note in zip([m1,m2,m3,m4],
            [t["total_customers"],t["total_spending"],t["avg_spending"],t["segments"]],
            ["—","—","—","—"],["Awaiting dataset"]*4):
            with col:
                st.markdown(f"<div class='metric-card'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div><div class='metric-note'>{note}</div></div>", unsafe_allow_html=True)
        st.write("")
        a,b = st.columns([1.6,1])
        with a:
            st.markdown(f"<div class='panel'><h2>{t['spending_category']}</h2><div class='panel-sub'>Charts will appear when data is loaded.</div></div>", unsafe_allow_html=True)
        with b:
            st.markdown(f"<div class='panel'><h2>{t['segment_distribution']}</h2><div class='panel-sub'>{t['no_data']}</div></div>", unsafe_allow_html=True)

elif page == "Customer Data":
    st.markdown(f"<div class='description'>{t['upload_help']}</div>", unsafe_allow_html=True)
    uploaded = st.file_uploader(t["upload_title"], type=["csv"], key="customer_upload")
    if uploaded is not None:
        try:
            st.session_state.dataset = pd.read_csv(uploaded)
            st.session_state.dataset_name = uploaded.name
            st.success(f"Loaded {uploaded.name}")
        except Exception as exc:
            st.error(f"Could not read CSV: {exc}")
    if st.session_state.dataset is not None:
        df = st.session_state.dataset
        st.write(f"**{len(df):,}** {t['rows'].lower()} · **{len(df.columns)}** {t['columns'].lower()}")
        search = st.text_input("Search records")
        view = df
        if search:
            view = df[df.astype(str).apply(lambda row: row.str.contains(search, case=False, na=False).any(), axis=1)]
        st.dataframe(view, use_container_width=True, hide_index=True)
        st.download_button("Download current data as CSV", df.to_csv(index=False).encode("utf-8"), "customer_data.csv", "text/csv")
    else:
        st.info(t["no_data"])

elif page in ["Segmentation", "Segment Analysis", "Marketing Insights"]:
    st.markdown(f"<div class='description'>{t['placeholder']}</div>", unsafe_allow_html=True)
    if st.session_state.dataset is None:
        st.info(t["no_data"])
    else:
        st.success(f"Active dataset: {st.session_state.dataset_name} · {len(st.session_state.dataset):,} records")
        st.caption("K-Means, detailed segment visualizations, and rule-based marketing recommendations are planned for the next implementation phase.")

elif page == "Settings":
    st.markdown(f"<div class='description'>{t['placeholder']}</div>", unsafe_allow_html=True)
    st.subheader("Workspace settings")
    st.text_input("Project team name", value=t["group_name"], disabled=True)
    st.selectbox("Theme", ["Light", "Dark"], index=0 if st.session_state.theme == "Light" else 1, key="settings_theme")
    st.selectbox("Language", ["EN", "ID"], index=0 if st.session_state.language == "EN" else 1, key="settings_language")
    if st.button("Apply preferences"):
        st.session_state.theme = st.session_state.settings_theme
        st.session_state.language = st.session_state.settings_language
        st.rerun()

st.markdown("---")
st.caption("Customer Insight · Customer analytics workspace")
