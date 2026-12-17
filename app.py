import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Customer Insight", page_icon="📊", layout="wide")

# State
for key, default in {"page":"Overview","theme":"Light","language":"EN","dataset":None,"dataset_name":"Wholesale Customers"}.items():
    if key not in st.session_state: st.session_state[key] = default

EN = {
"Overview":"Overview","Customer Data":"Customer Data","Segmentation":"Segmentation","Segment Analysis":"Segment Analysis","Marketing Insights":"Marketing Insights","Settings":"Settings",
"workspace":"WORKSPACE","overview_title":"Good morning. Here's your customer overview.","overview_desc":"A clear view of your customer data and purchasing patterns.",
"sample_title":"Sample workspace","sample_body":"This is the initial interface. Live metrics will appear after the dataset processing stage is connected.",
"total_customers":"Total customers","total_spending":"Total spending","average_spending":"Average spending","customer_segments":"Customer segments",
"spending_category":"Spending by category","spending_sub":"Customer expenditure across product categories","segment_distribution":"Segment distribution","segment_sub":"Customer count by cluster",
"no_segments":"No segments yet","no_segments_desc":"Run K-Means to explore your customer groups.","recent":"Recent activity","recent_sub":"Updates from your workspace",
"activity_empty":"Your recent activity will appear here.","quick":"Quick actions","quick_sub":"Continue setting up your workspace","upload":"Upload a dataset","upload_sub":"Add your own customer data",
"create":"Create customer segments","create_sub":"Configure a K-Means experiment","import":"Import data","customer_desc":"Manage, validate, and explore your customer datasets.",
"phase":"Foundation stage","customer_placeholder":"Dataset upload, validation, multi-dataset storage, and customer records will be implemented in the next stage.",
"records":"Total records","columns":"Columns","datasets":"Datasets","library":"Dataset library","library_sub":"Your available data sources","active":"Active",
"seg_desc":"Configure a clustering experiment to discover customer groups.","coming":"Coming in the next stage",
"seg_placeholder":"Feature selection, preprocessing, K-Means configuration, Elbow Method, Silhouette Score, and experiment history will be connected next.",
"dataset_selection":"Dataset selection","choose":"Choose a data source for your experiment.","active_dataset":"Active dataset","features":"Features",
"model":"Model configuration","params":"Initial recommended parameters","run":"Run segmentation",
"analysis_desc":"Explore cluster profiles, compare customer groups, and evaluate results.","analysis_wait":"Your segment analysis will appear here",
"analysis_wait_sub":"Run a segmentation experiment first. Cluster charts, customer profiles, model metrics, and experiment comparisons will be available here.",
"marketing_desc":"Turn customer segment patterns into practical marketing actions.","insights_wait":"Insights are waiting for your analysis",
"insights_wait_sub":"Once segmentation is complete, this page will generate transparent, rule-based recommendations and an editable action plan.",
"settings_desc":"Manage your workspace preferences and application experience.","appearance":"Appearance","language":"Language",
"dataset_mgmt":"Dataset management","analysis_prefs":"Analysis preferences","theme":"Color theme","theme_sub":"Choose light, dark, or follow your system.",
"language_sub":"Set your preferred application language.","display_language":"Display language","display_sub":"Navigation, labels, and interface text."
}
ID = {
"Overview":"Ringkasan","Customer Data":"Data Pelanggan","Segmentation":"Segmentasi","Segment Analysis":"Analisis Segmen","Marketing Insights":"Wawasan Pemasaran","Settings":"Pengaturan",
"workspace":"RUANG KERJA","overview_title":"Selamat datang. Berikut ringkasan pelanggan Anda.","overview_desc":"Tampilan ringkas data pelanggan dan pola pembelian.",
"sample_title":"Workspace contoh","sample_body":"Ini adalah tampilan awal. Metrik akan aktif setelah pemrosesan dataset dihubungkan.",
"total_customers":"Total pelanggan","total_spending":"Total belanja","average_spending":"Rata-rata belanja","customer_segments":"Segmen pelanggan",
"spending_category":"Belanja per kategori","spending_sub":"Pengeluaran pelanggan pada setiap kategori produk","segment_distribution":"Distribusi segmen","segment_sub":"Jumlah pelanggan per cluster",
"no_segments":"Belum ada segmen","no_segments_desc":"Jalankan K-Means untuk menemukan kelompok pelanggan.","recent":"Aktivitas terbaru","recent_sub":"Pembaruan dari workspace",
"activity_empty":"Aktivitas terbaru akan muncul di sini.","quick":"Aksi cepat","quick_sub":"Lanjutkan pengaturan workspace","upload":"Unggah dataset","upload_sub":"Tambahkan data pelanggan sendiri",
"create":"Buat segmen pelanggan","create_sub":"Atur eksperimen K-Means","import":"Impor data","customer_desc":"Kelola, validasi, dan eksplorasi dataset pelanggan.",
"phase":"Tahap fondasi","customer_placeholder":"Unggah dataset, validasi, penyimpanan beberapa dataset, dan data pelanggan akan dikembangkan pada tahap berikutnya.",
"records":"Total record","columns":"Kolom","datasets":"Dataset","library":"Pustaka dataset","library_sub":"Sumber data yang tersedia","active":"Aktif",
"seg_desc":"Atur eksperimen clustering untuk menemukan kelompok pelanggan.","coming":"Akan hadir pada tahap berikutnya",
"seg_placeholder":"Pemilihan fitur, preprocessing, konfigurasi K-Means, Elbow Method, Silhouette Score, dan riwayat eksperimen akan dihubungkan berikutnya.",
"dataset_selection":"Pemilihan dataset","choose":"Pilih sumber data untuk eksperimen.","active_dataset":"Dataset aktif","features":"Fitur",
"model":"Konfigurasi model","params":"Parameter rekomendasi awal","run":"Jalankan segmentasi",
"analysis_desc":"Jelajahi profil cluster, bandingkan kelompok pelanggan, dan evaluasi hasil.","analysis_wait":"Analisis segmen akan muncul di sini",
"analysis_wait_sub":"Jalankan eksperimen segmentasi terlebih dahulu. Grafik cluster, profil pelanggan, metrik model, dan perbandingan eksperimen akan tersedia di sini.",
"marketing_desc":"Ubah pola segmen pelanggan menjadi tindakan pemasaran.","insights_wait":"Wawasan menunggu hasil analisis Anda",
"insights_wait_sub":"Setelah segmentasi selesai, halaman ini akan menghasilkan rekomendasi berbasis aturan yang transparan dan rencana aksi yang dapat diedit.",
"settings_desc":"Kelola preferensi workspace dan pengalaman aplikasi.","appearance":"Tampilan","language":"Bahasa",
"dataset_mgmt":"Pengelolaan dataset","analysis_prefs":"Preferensi analisis","theme":"Tema warna","theme_sub":"Pilih terang, gelap, atau ikuti sistem.",
"language_sub":"Atur bahasa aplikasi.","display_language":"Bahasa tampilan","display_sub":"Navigasi, label, dan teks antarmuka."
}
t = ID if st.session_state.language=="ID" else EN
dark = True
st.session_state.theme = "Dark"
bg,surface,txt,muted,line,green,soft = ("#101b17","#17251f","#edf5f0","#a2b5aa","#2a3d34","#4bd3a0","#203d31") if dark else ("#f6f8f7","#ffffff","#172b26","#53665e","#d7e2dc","#087f5b","#e2f3ea")
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root{{--bg:{bg};--surface:{surface};--text:{txt};--muted:{muted};--line:{line};--green:{green};--soft:{soft};}}
.stApp{{background:var(--bg);color:var(--text);font-family:'DM Sans',sans-serif}}
[data-testid="stSidebar"]{{background:var(--surface);border-right:1px solid var(--line)}}
[data-testid="stSidebar"] > div:first-child{{padding-top:1.3rem}}
.brand{{display:flex;align-items:center;gap:11px;padding:0 8px 30px}}
.brand-mark{{width:38px;height:38px;border-radius:12px;background:var(--green);display:grid;place-items:center;color:white;font-size:20px}}
.brand-copy strong{{font-family:Manrope,sans-serif;font-size:14px;color:var(--text)}}
.brand-copy small{{display:block;font-size:11px;color:var(--muted);margin-top:3px}}
.nav-label,.eyebrow{{font-size:10px;font-weight:700;letter-spacing:1.1px;color:var(--muted)}}
.nav-label{{padding:0 11px 9px}}
div.stButton>button{{width:100%;height:43px;text-align:left;border:0;border-radius:9px;background:transparent;color:var(--muted);font-weight:600;padding:0 12px}}
div.stButton>button:hover{{background:var(--soft);color:var(--green);border:0}}
div.stButton>button[kind="primary"]{{background:var(--soft);color:var(--green);border:0}}
.sidebar-bottom-gap{{height:16px}}
.profile{{display:flex;align-items:center;gap:10px;padding:14px 7px 10px;border-top:1px solid var(--line);margin-top:12px}}
.avatar{{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--soft);color:var(--green);font-size:11px;font-weight:700}}
.profile strong{{font-size:12px;color:var(--text)}} .profile small{{display:block;font-size:10px;color:var(--muted);margin-top:2px}}
.group-identity{{margin:8px 5px 0;padding:13px 10px;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:4px}}
.group-identity strong{{font-size:12px;color:var(--text)}} .group-identity small{{font-size:10px;color:var(--muted);line-height:1.4}}
h1,h2,h3{{font-family:Manrope,sans-serif!important;color:var(--text)!important}}
h1{{font-size:26px!important;letter-spacing:-.7px}} h2{{font-size:17px!important}}
.eyebrow{{margin-bottom:6px}} .desc{{color:var(--muted);font-size:13px;margin-top:-8px;margin-bottom:23px}}
.metric-card,.panel{{background:var(--surface);border:1px solid var(--line);border-radius:11px;padding:17px 18px;box-shadow:0 2px 10px rgba(20,50,38,.035)}}
.metric-label{{font-size:11px;color:var(--muted);font-weight:600}} .metric-value{{font-family:Manrope,sans-serif;font-size:27px;font-weight:800;color:var(--text);margin-top:8px}}
.metric-note{{font-size:10px;color:var(--muted);margin-top:3px}}
.panel-sub{{font-size:11px;color:var(--muted);margin-top:-8px;margin-bottom:14px}}
.notice{{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:13px 15px;margin:12px 0 20px;color:var(--muted);font-size:12px}}
.empty{{min-height:230px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}}
.empty p{{color:var(--muted);max-width:540px;font-size:12px}}
[data-testid="stDataFrame"]{{border:1px solid var(--line);border-radius:10px;overflow:hidden}}

/* Contrast hardening: especially important in Light mode */
html, body, [class*="css"], .stApp, [data-testid="stAppViewContainer"] {{
  color: var(--text) !important;
}}
.stMarkdown, .stMarkdown p, .stMarkdown li, .stMarkdown span,
.stText, label, [data-testid="stCaptionContainer"],
[data-testid="stWidgetLabel"], [data-testid="stMarkdownContainer"] {{
  color: var(--text);
}}
.stCaption, [data-testid="stCaptionContainer"] {{
  color: var(--muted) !important;
}}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] * {{
  color: var(--text);
}}
[data-testid="stSidebar"] .brand-copy small,
[data-testid="stSidebar"] .profile small,
[data-testid="stSidebar"] .group-identity small,
[data-testid="stSidebar"] .nav-label {{
  color: var(--muted) !important;
}}
div.stButton > button {{
  color: var(--text);
}}
div.stButton > button[kind="secondary"] {{
  color: var(--text) !important;
  background: transparent;
}}
div.stButton > button:hover,
div.stButton > button[kind="primary"] {{
  color: var(--green) !important;
  background: var(--soft) !important;
}}
.stTextInput input, .stNumberInput input, .stTextArea textarea,
.stSelectbox div[data-baseweb="select"] > div,
.stMultiSelect div[data-baseweb="select"] > div {{
  color: var(--text) !important;
  background: var(--surface) !important;
  border-color: var(--line) !important;
}}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {{
  color: var(--muted) !important;
  opacity: 1 !important;
}}
[data-baseweb="popover"], [data-baseweb="menu"], [role="listbox"],
[data-testid="stSelectboxVirtualDropdown"] {{
  background: var(--surface) !important;
  color: var(--text) !important;
}}
[role="option"], [role="option"] * {{
  color: var(--text) !important;
}}
[data-testid="stFileUploader"], [data-testid="stFileUploader"] * {{
  color: var(--text) !important;
}}
[data-testid="stDataFrame"], [data-testid="stTable"] {{
  color: var(--text) !important;
}}
[data-testid="stExpander"], [data-testid="stExpander"] * {{
  color: var(--text);
}}
[data-testid="stAlert"], [data-testid="stAlert"] * {{
  color: var(--text) !important;
}}
a, a:visited {{
  color: var(--green) !important;
}}
hr {{
  border-color: var(--line) !important;
}}

</style>
""",unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown('<div class="brand"><div class="brand-mark">▥</div><div class="brand-copy"><strong>Customer Insight</strong><small>Analytics workspace</small></div></div>',unsafe_allow_html=True)
    st.markdown(f'<div class="nav-label">{t["workspace"]}</div>',unsafe_allow_html=True)
    nav=[("Overview","▦"),("Customer Data","♙"),("Segmentation","⎇"),("Segment Analysis","▤"),("Marketing Insights","✧")]
    for p,ic in nav:
        if st.button(f"{ic}   {t[p]}",key=f"nav_{p}",type="primary" if st.session_state.page==p else "secondary"):
            st.session_state.page=p; st.rerun()
    st.markdown('<div class="sidebar-bottom-gap"></div>',unsafe_allow_html=True)
    if st.button(f"⚙   {t['Settings']}",key="nav_settings",type="primary" if st.session_state.page=="Settings" else "secondary"):
        st.session_state.page="Settings"; st.rerun()
    st.markdown("""
    <div class="profile"><div class="avatar">WA</div><div><strong>Workspace User</strong><small>Business Analyst</small></div></div>
    <div class="group-identity"><strong>Kelompok 1</strong>
    <small>241011402316 Shultonnul Arifin</small>
    <small>241011401510 Muhammad Arief Setiawan</small></div>
    """,unsafe_allow_html=True)
    st.markdown("---")
    st.caption("Theme: Dark")
    if st.button("EN / ID  ·  "+st.session_state.language):
        st.session_state.language="ID" if st.session_state.language=="EN" else "EN"; st.rerun()

page=st.session_state.page
st.markdown(f'<div class="eyebrow">{t["workspace"]}</div>',unsafe_allow_html=True)
st.title(t[page])

if page=="Overview":
    st.markdown(f'<div class="desc">{t["overview_desc"]}</div>',unsafe_allow_html=True)
    with st.popover("＋ "+t["import"]):
        f=st.file_uploader("Upload CSV",type=["csv"],key="overview_file")
        if f:
            try: st.session_state.dataset=pd.read_csv(f); st.session_state.dataset_name=f.name
            except Exception as e: st.error(str(e))
    df=st.session_state.dataset
    if df is None:
        st.markdown(f'<div class="notice">ⓘ <b>{t["sample_title"]}</b><br>{t["sample_body"]}</div>',unsafe_allow_html=True)
        cols=st.columns(4)
        for c,l in zip(cols,[t["total_customers"],t["total_spending"],t["average_spending"],t["customer_segments"]]):
            with c: st.markdown(f'<div class="metric-card"><div class="metric-label">{l}</div><div class="metric-value">—</div><div class="metric-note">Pending dataset processing</div></div>',unsafe_allow_html=True)
        a,b=st.columns([1.6,1])
        with a: st.markdown(f'<div class="panel"><h2>{t["spending_category"]}</h2><div class="panel-sub">{t["spending_sub"]}</div><div class="empty"><p>Chart preview will be connected to the active dataset.</p></div></div>',unsafe_allow_html=True)
        with b: st.markdown(f'<div class="panel"><h2>{t["segment_distribution"]}</h2><div class="panel-sub">{t["segment_sub"]}</div><div class="empty"><b>{t["no_segments"]}</b><p>{t["no_segments_desc"]}</p></div></div>',unsafe_allow_html=True)
    else:
        numeric=df.select_dtypes(include="number").columns.tolist()
        total=float(df[numeric].sum().sum()) if numeric else 0
        avg=float(df[numeric].sum(axis=1).mean()) if numeric else 0
        vals=[(t["total_customers"],f"{len(df):,}"),(t["total_spending"],f"{total:,.0f}"),(t["average_spending"],f"{avg:,.0f}"),(t["customer_segments"],"—")]
        cols=st.columns(4)
        for c,(l,v) in zip(cols,vals):
            with c: st.markdown(f'<div class="metric-card"><div class="metric-label">{l}</div><div class="metric-value">{v}</div><div class="metric-note">{st.session_state.dataset_name}</div></div>',unsafe_allow_html=True)
        a,b=st.columns([1.6,1])
        with a:
            st.markdown(f'<div class="panel"><h2>{t["spending_category"]}</h2><div class="panel-sub">{t["spending_sub"]}</div>',unsafe_allow_html=True)
            if numeric:
                s=df[numeric].sum().sort_values(ascending=False).rename_axis("Category").reset_index(name="Spending")
                fig=px.bar(s,x="Category",y="Spending",color_discrete_sequence=[green]); fig.update_layout(height=300,margin=dict(l=5,r=5,t=10,b=5),paper_bgcolor=surface,plot_bgcolor=surface,font_color=txt)
                st.plotly_chart(fig,use_container_width=True)
            st.markdown("</div>",unsafe_allow_html=True)
        with b:
            st.markdown(f'<div class="panel"><h2>{t["segment_distribution"]}</h2><div class="panel-sub">{t["segment_sub"]}</div></div>',unsafe_allow_html=True)
            st.dataframe(df.head(7),use_container_width=True,hide_index=True)
    st.write("")
    a,b=st.columns(2)
    with a: st.markdown(f'<div class="panel"><h2>{t["recent"]}</h2><div class="panel-sub">{t["recent_sub"]}</div><p style="color:{muted}">{t["activity_empty"]}</p></div>',unsafe_allow_html=True)
    with b: st.markdown(f'<div class="panel"><h2>{t["quick"]}</h2><div class="panel-sub">{t["quick_sub"]}</div><p>↥ {t["upload"]} · {t["upload_sub"]}</p><p>⎇ {t["create"]} · {t["create_sub"]}</p></div>',unsafe_allow_html=True)

elif page=="Customer Data":
    st.markdown(f'<div class="desc">{t["customer_desc"]}</div>',unsafe_allow_html=True)
    f=st.file_uploader("Upload customer dataset (CSV)",type=["csv"])
    if f:
        try: st.session_state.dataset=pd.read_csv(f); st.session_state.dataset_name=f.name
        except Exception as e: st.error(str(e))
    if st.session_state.dataset is not None:
        df=st.session_state.dataset
        a,b,c=st.columns(3)
        for col,label,value in [(a,t["records"],len(df)),(b,t["columns"],len(df.columns)),(c,t["datasets"],1)]:
            with col: st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>',unsafe_allow_html=True)
        st.subheader(t["library"]); st.caption(st.session_state.dataset_name)
        search=st.text_input("Search records")
        view=df if not search else df[df.astype(str).apply(lambda r:r.str.contains(search,case=False,na=False).any(),axis=1)]
        st.dataframe(view,use_container_width=True,hide_index=True)
        st.download_button("Download CSV",df.to_csv(index=False).encode(), "customer_data.csv","text/csv")
    else:
        st.markdown(f'<div class="notice">{t["phase"]}<br>{t["customer_placeholder"]}</div>',unsafe_allow_html=True)
        st.info("No dataset uploaded yet.")
elif page=="Segmentation":
    st.markdown(f'<div class="desc">{t["seg_desc"]}</div>',unsafe_allow_html=True)
    st.markdown(f'<div class="notice"><b>{t["coming"]}</b><br>{t["seg_placeholder"]}</div>',unsafe_allow_html=True)
    a,b=st.columns(2)
    with a:
        st.markdown(f'<div class="panel"><h2>{t["dataset_selection"]}</h2><div class="panel-sub">{t["choose"]}</div><b>{t["active_dataset"]}</b><p>{st.session_state.dataset_name}</p><b>{t["features"]}</b><p>Fresh · Milk · Grocery · Frozen · Detergents_Paper · Delicassen</p></div>',unsafe_allow_html=True)
    with b:
        st.markdown(f'<div class="panel"><h2>{t["model"]}</h2><div class="panel-sub">{t["params"]}</div><p>Algorithm: <b>K-Means</b></p><p>Clusters (K): <b>3</b></p><p>Scaling: <b>StandardScaler</b></p><p>Initialization: <b>K-Means++</b></p></div>',unsafe_allow_html=True)
        st.button(t["run"],disabled=True)
elif page=="Segment Analysis":
    st.markdown(f'<div class="desc">{t["analysis_desc"]}</div>',unsafe_allow_html=True)
    st.markdown(f'<div class="panel empty"><h2>{t["analysis_wait"]}</h2><p>{t["analysis_wait_sub"]}</p></div>',unsafe_allow_html=True)
elif page=="Marketing Insights":
    st.markdown(f'<div class="desc">{t["marketing_desc"] if "marketing_desc" in t else EN["marketing_desc"]}</div>',unsafe_allow_html=True)
    st.markdown(f'<div class="panel empty"><h2>{t["insights_wait"]}</h2><p>{t["insights_wait_sub"]}</p></div>',unsafe_allow_html=True)
elif page=="Settings":
    st.markdown(f'<div class="desc">{t["settings_desc"]}</div>',unsafe_allow_html=True)
    st.subheader(t["appearance"])
    lang=st.selectbox(t["display_language"],["EN","ID"],index=0 if st.session_state.language=="EN" else 1)
    if st.button("Apply preferences"):
        st.session_state.theme="Dark"; st.session_state.language=lang; st.rerun()
    st.subheader(t["dataset_mgmt"]); st.caption("Wholesale Customers · Sample dataset")
    st.subheader(t["analysis_prefs"]); st.caption("K-Means · StandardScaler · K-Means++ · K=3")

st.markdown("---")
st.caption("Customer Insight · Customer analytics workspace")
