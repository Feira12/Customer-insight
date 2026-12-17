const root = document.documentElement;
const themeButton = document.getElementById("themeToggle");
const languageButton = document.getElementById("languageToggle");
const themeSelect = document.getElementById("themeSelect");
const languageSelect = document.getElementById("languageSelect");

const translations = {
  en: {
    workspace:"WORKSPACE", overview:"Overview", customerData:"Customer Data", segmentation:"Segmentation",
    segmentAnalysis:"Segment Analysis", marketingInsights:"Marketing Insights", settings:"Settings",
    workspaceUser:"Workspace User", businessAnalyst:"Business Analyst", sampleDataset:"Sample dataset",
    workspaceOverview:"WORKSPACE OVERVIEW", overviewTitle:"Good morning. Here's your customer overview.",
    overviewDescription:"A clear view of your customer data and purchasing patterns.", importData:"Import data",
    sampleNoticeTitle:"Sample workspace", sampleNoticeBody:"This is the initial interface. Live metrics will appear after the dataset processing stage is connected.",
    totalCustomers:"Total customers", totalSpending:"Total spending", averageSpending:"Average spending",
    customerSegments:"Customer segments", sampleDatasetRecords:"Records in sample dataset",
    calculatedAfterImport:"Calculated from active data", perCustomer:"Per customer", runSegmentationFirst:"Run segmentation first",
    spendingByCategory:"Spending by category", spendingByCategorySub:"Customer expenditure across product categories",
    chartPreviewNote:"Visual preview only · Values will be connected to the active dataset",
    segmentDistribution:"Segment distribution", segmentDistributionSub:"Customer count by cluster",
    noSegmentsYet:"No segments yet", noSegmentsDescription:"Run K-Means to explore your customer groups.",
    goToSegmentation:"Go to segmentation", recentActivity:"Recent activity", recentActivitySub:"Updates from your workspace",
    activityEmpty:"Your recent activity will appear here.", quickActions:"Quick actions",
    quickActionsSub:"Continue setting up your workspace", uploadDataset:"Upload a dataset",
    uploadDatasetSub:"Add your own customer data", createSegments:"Create customer segments",
    createSegmentsSub:"Configure a K-Means experiment", footerNote:"Customer analytics workspace · Local version",
    customerDataDescription:"Manage, validate, and explore your customer datasets.", phaseOne:"Foundation stage",
    customerDataPlaceholder:"Dataset upload, validation, multi-dataset storage, and customer records will be implemented in the next stage.",
    totalRecords:"Total records", columns:"Columns", datasets:"Datasets", sourceDatasetStructure:"Source dataset structure",
    sampleLoaded:"Sample dataset loaded", datasetLibrary:"Dataset library", datasetLibrarySub:"Your available data sources", active:"Active",
    analysisWorkspace:"ANALYSIS WORKSPACE", sampleReady:"Sample data ready", segmentationDescription:"Configure a clustering experiment to discover customer groups.",
    comingNext:"Coming in the next stage", segmentationPlaceholder:"Feature selection, preprocessing, K-Means configuration, Elbow Method, Silhouette Score, and experiment history will be connected next.",
    datasetSelection:"Dataset selection", chooseDataSource:"Choose a data source for your experiment.", activeDataset:"Active dataset",
    features:"Features", modelConfiguration:"Model configuration", initialParameters:"Initial recommended parameters", runSegmentation:"Run segmentation",
    segmentAnalysisDescription:"Explore cluster profiles, compare customer groups, and evaluate results.",
    analysisWaiting:"Your segment analysis will appear here", analysisWaitingSub:"Run a segmentation experiment first. Cluster charts, customer profiles, model metrics, and experiment comparisons will be available here.",
    businessWorkspace:"BUSINESS WORKSPACE", marketingDescription:"Turn customer segment patterns into practical marketing actions.",
    insightsWaiting:"Insights are waiting for your analysis", insightsWaitingSub:"Once segmentation is complete, this page will generate transparent, rule-based recommendations and an editable action plan.",
    settingsDescription:"Manage your workspace preferences and application experience.", appearance:"Appearance", language:"Language",
    datasetManagement:"Dataset management", analysisPreferences:"Analysis preferences", appearanceSub:"Choose how Customer Insight looks on this device.",
    colorTheme:"Color theme", colorThemeSub:"Choose light, dark, or follow your system.", languageSub:"Set your preferred application language.",
    displayLanguage:"Display language", displayLanguageSub:"Navigation, labels, and interface text.",
    datasetManagementSub:"Manage data sources connected to this workspace.", analysisPreferencesSub:"Default values for new clustering experiments."
  },
  id: {
    workspace:"RUANG KERJA", overview:"Ringkasan", customerData:"Data Pelanggan", segmentation:"Segmentasi",
    segmentAnalysis:"Analisis Segmen", marketingInsights:"Wawasan Pemasaran", settings:"Pengaturan",
    workspaceUser:"Pengguna Workspace", businessAnalyst:"Analis Bisnis", sampleDataset:"Dataset contoh",
    workspaceOverview:"RINGKASAN WORKSPACE", overviewTitle:"Selamat datang. Berikut ringkasan pelanggan Anda.",
    overviewDescription:"Pantau data pelanggan dan pola pembelian dalam satu tempat.", importData:"Impor data",
    sampleNoticeTitle:"Workspace contoh", sampleNoticeBody:"Ini adalah antarmuka awal. Metrik aktual akan tersedia setelah tahap pengolahan dataset terhubung.",
    totalCustomers:"Total pelanggan", totalSpending:"Total pengeluaran", averageSpending:"Rata-rata pengeluaran",
    customerSegments:"Segmen pelanggan", sampleDatasetRecords:"Data pada dataset contoh",
    calculatedAfterImport:"Dihitung dari data aktif", perCustomer:"Per pelanggan", runSegmentationFirst:"Jalankan segmentasi terlebih dahulu",
    spendingByCategory:"Pengeluaran per kategori", spendingByCategorySub:"Pengeluaran pelanggan pada setiap kategori produk",
    chartPreviewNote:"Pratinjau visual · Nilai akan terhubung ke dataset aktif",
    segmentDistribution:"Distribusi segmen", segmentDistributionSub:"Jumlah pelanggan per cluster",
    noSegmentsYet:"Belum ada segmen", noSegmentsDescription:"Jalankan K-Means untuk melihat kelompok pelanggan.",
    goToSegmentation:"Buka segmentasi", recentActivity:"Aktivitas terbaru", recentActivitySub:"Pembaruan dari workspace Anda",
    activityEmpty:"Aktivitas terbaru akan ditampilkan di sini.", quickActions:"Aksi cepat",
    quickActionsSub:"Lanjutkan pengaturan workspace", uploadDataset:"Unggah dataset",
    uploadDatasetSub:"Tambahkan data pelanggan Anda", createSegments:"Buat segmen pelanggan",
    createSegmentsSub:"Atur eksperimen K-Means", footerNote:"Workspace analitik pelanggan · Versi lokal",
    customerDataDescription:"Kelola, validasi, dan jelajahi dataset pelanggan.", phaseOne:"Tahap fondasi",
    customerDataPlaceholder:"Fitur upload dataset, validasi, penyimpanan beberapa dataset, dan tabel pelanggan akan dibuat pada tahap berikutnya.",
    totalRecords:"Total data", columns:"Kolom", datasets:"Dataset", sourceDatasetStructure:"Struktur dataset sumber",
    sampleLoaded:"Dataset contoh tersedia", datasetLibrary:"Pustaka dataset", datasetLibrarySub:"Sumber data yang tersedia", active:"Aktif",
    analysisWorkspace:"RUANG KERJA ANALISIS", sampleReady:"Data contoh tersedia", segmentationDescription:"Atur eksperimen clustering untuk menemukan kelompok pelanggan.",
    comingNext:"Akan dibuat pada tahap berikutnya", segmentationPlaceholder:"Pemilihan fitur, preprocessing, konfigurasi K-Means, Elbow Method, Silhouette Score, dan riwayat eksperimen akan dihubungkan pada tahap berikutnya.",
    datasetSelection:"Pemilihan dataset", chooseDataSource:"Pilih sumber data untuk eksperimen.", activeDataset:"Dataset aktif",
    features:"Fitur", modelConfiguration:"Konfigurasi model", initialParameters:"Parameter rekomendasi awal", runSegmentation:"Jalankan segmentasi",
    segmentAnalysisDescription:"Jelajahi profil cluster, bandingkan kelompok pelanggan, dan evaluasi hasil.",
    analysisWaiting:"Analisis segmen akan muncul di sini", analysisWaitingSub:"Jalankan eksperimen segmentasi terlebih dahulu. Grafik cluster, profil pelanggan, metrik model, dan perbandingan eksperimen akan tersedia di sini.",
    businessWorkspace:"RUANG KERJA BISNIS", marketingDescription:"Ubah pola segmen pelanggan menjadi tindakan pemasaran yang praktis.",
    insightsWaiting:"Wawasan menunggu hasil analisis Anda", insightsWaitingSub:"Setelah segmentasi selesai, halaman ini akan membuat rekomendasi berbasis aturan yang transparan dan rencana tindakan yang dapat diedit.",
    settingsDescription:"Kelola preferensi workspace dan pengalaman aplikasi.", appearance:"Tampilan", language:"Bahasa",
    datasetManagement:"Pengelolaan dataset", analysisPreferences:"Preferensi analisis", appearanceSub:"Atur tampilan Customer Insight pada perangkat ini.",
    colorTheme:"Tema warna", colorThemeSub:"Pilih terang, gelap, atau mengikuti sistem.", languageSub:"Atur bahasa yang ingin digunakan.",
    displayLanguage:"Bahasa tampilan", displayLanguageSub:"Navigasi, label, dan teks antarmuka.",
    datasetManagementSub:"Kelola sumber data yang terhubung ke workspace.", analysisPreferencesSub:"Nilai default untuk eksperimen clustering baru."
  }
};

function applyTheme(choice) {
  const effective = choice === "system"
    ? (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light")
    : choice;
  root.dataset.theme = effective;
  localStorage.setItem("ci-theme-choice", choice);
  if (themeSelect) themeSelect.value = choice;
}
function applyLanguage(lang) {
  const dictionary = translations[lang] || translations.en;
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const key = el.dataset.i18n;
    if (dictionary[key]) el.textContent = dictionary[key];
  });
  localStorage.setItem("ci-language", lang);
  if (languageButton) languageButton.textContent = lang.toUpperCase();
  if (languageSelect) languageSelect.value = lang;
}
applyTheme(localStorage.getItem("ci-theme-choice") || "light");
applyLanguage(localStorage.getItem("ci-language") || "en");

themeButton?.addEventListener("click", () => applyTheme(root.dataset.theme === "dark" ? "light" : "dark"));
languageButton?.addEventListener("click", () => applyLanguage((localStorage.getItem("ci-language") || "en") === "en" ? "id" : "en"));
themeSelect?.addEventListener("change", e => applyTheme(e.target.value));
languageSelect?.addEventListener("change", e => applyLanguage(e.target.value));

const sidebar = document.getElementById("sidebar");
const overlay = document.getElementById("mobileOverlay");
document.getElementById("menuToggle")?.addEventListener("click", () => {
  sidebar.classList.add("open");
  overlay.classList.add("show");
});
overlay?.addEventListener("click", () => {
  sidebar.classList.remove("open");
  overlay.classList.remove("show");
});
