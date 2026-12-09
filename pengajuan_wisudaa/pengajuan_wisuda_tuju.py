import streamlit as st
import streamlit.components.v1 as components
import pandas as pd

st.set_page_config(page_title="Dashboard Analisis Wisuda", layout="wide")
st.markdown("<style>[data-testid='stMetricValue']{font-size:1.6rem;}[data-testid='stMetricLabel']{font-size:0.9rem;}</style>", unsafe_allow_html=True)

USERS = {
    "admin": {"pw": "admin123", "nama": "Rina Wijaya (Admin)", "role": "full", "label": "Akses Penuh"},
    "viewer": {"pw": "viewer123", "nama": "Hendra Kusuma (Kaprodi)", "role": "view", "label": "Hanya Melihat"},
    "tamu": {"pw": "tamu123", "nama": "Fajar Nugroho (Tamu)", "role": "deny", "label": "Tidak Ada Akses"}
}

if "user" not in st.session_state:
    st.session_state.user = None
if "nama_login" not in st.session_state:
    st.session_state.nama_login = ""

if st.session_state.user is None:
    st.title("Login Sistem Analisis Wisuda")
    with st.container(border=True):
        nama = st.text_input("Nama")
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")
        if st.button("Masuk"):
            u_clean = u.strip()
            p_clean = p.strip()
            if not nama.strip():
                st.error("Nama tidak boleh kosong.")
            elif u_clean in USERS and USERS[u_clean]["pw"] == p_clean:
                st.session_state.user = u_clean
                st.session_state.nama_login = nama.strip()
                st.rerun()
            else:
                st.error("Username atau password salah.")

    # Auto-fokus ke Nama & pindah kolom otomatis saat tekan Enter tanpa memicu warning
    components.html(
        """
        <script>
        const doc = window.parent.document;
        function bindEnterNavigation() {
            const namaInput = doc.querySelector('input[aria-label="Nama"]');
            const userInput = doc.querySelector('input[aria-label="Username"]');
            const passInput = doc.querySelector('input[aria-label="Password"]');
            const buttons = Array.from(doc.querySelectorAll('button'));
            const loginBtn = buttons.find(b => b.innerText.trim() === 'Masuk');

            const inputs = [namaInput, userInput, passInput].filter(Boolean);
            if (inputs.length < 3 || !loginBtn) return;

            if (doc.activeElement.tagName !== 'INPUT') {
                inputs[0].focus();
            }

            inputs.forEach((input, idx) => {
                if (input.dataset.enterBound) return;
                input.dataset.enterBound = "true";
                input.addEventListener('keydown', function(e) {
                    if (e.key === 'Enter') {
                        e.preventDefault();
                        e.stopImmediatePropagation();
                        if (idx < inputs.length - 1) {
                            inputs[idx + 1].focus();
                        } else {
                            input.blur();
                            setTimeout(() => loginBtn.click(), 80);
                        }
                    }
                }, true);
            });
        }
        setTimeout(bindEnterNavigation, 150);
        setInterval(bindEnterNavigation, 400);
        </script>
        """,
        height=0,
    )
    st.stop()

u_info = USERS[st.session_state.user]
role = u_info["role"]
nama_tampil = st.session_state.nama_login or u_info["nama"]

st.sidebar.header("Informasi Pengguna")
st.sidebar.markdown(f"**Nama:** {nama_tampil}  \n**Role:** `{u_info['label']}`")
if st.sidebar.button("Logout / Ganti Akun", use_container_width=True):
    st.session_state.user = None
    st.session_state.nama_login = ""
    st.rerun()
st.sidebar.divider()

if role == "deny":
    st.title("Akses Ditolak (403 Forbidden)")
    st.error(f"Akun **{nama_tampil}** tidak memiliki izin mengakses dashboard ini.")
    st.stop()

def init_data():
    prodi = pd.DataFrame([
        ("PR01", "Matematika", "Fakultas MIPA"),
        ("PR02", "Manajemen", "Fakultas Ekonomi dan Bisnis"),
        ("PR03", "Teknik Informatika", "Fakultas Teknik"),
        ("PR04", "Pendidikan Bahasa Indonesia", "Fakultas Keguruan dan Ilmu Pendidikan"),
        ("PR05", "Agroteknologi", "Fakultas Pertanian"),
    ], columns=["ID_Prodi", "Nama_Prodi", "Fakultas"])

    mhs = pd.DataFrame([
        ("M001", "Andi Pratama", "PR01", 3.75, 8),
        ("M002", "Budi Santoso", "PR02", 3.60, 9),
        ("M003", "Citra Lestari", "PR03", 3.85, 7),
        ("M004", "Dimas Saputra", "PR04", 3.45, 10),
        ("M005", "Eka Putri", "PR05", 3.90, 8),
    ], columns=["NIM", "Nama", "ID_Prodi", "IPK", "Masa_Studi"])

    petugas = pd.DataFrame([
        ("P001", "Siti Aminah"),
        ("P002", "Rudi Hartono"),
    ], columns=["ID_Petugas", "Nama_Petugas"])

    pengajuan = pd.DataFrame([
        ("A001", "M001", "P001", "November 2026", "Diverifikasi"),
        ("A002", "M002", "P002", "November 2026", "Menunggu"),
        ("A003", "M003", "P001", "November 2026", "Diverifikasi"),
        ("A004", "M004", "P002", "November 2026", "Ditolak"),
        ("A005", "M005", "P001", "November 2026", "Menunggu"),
    ], columns=["ID_Pengajuan", "NIM", "ID_Petugas", "Periode", "Status_Verifikasi"])

    berkas = pd.DataFrame([
        ("A001", "Transkrip Nilai", "berkas/M001/transkrip.pdf", "Valid"),
        ("A001", "Bukti Pembayaran", "berkas/M001/pembayaran.pdf", "Valid"),
        ("A001", "SK Yudisium", "berkas/M001/sk_yudisium.pdf", "Valid"),
        ("A002", "Transkrip Nilai", "berkas/M002/transkrip.pdf", "Valid"),
        ("A002", "Bukti Pembayaran", "berkas/M002/pembayaran.pdf", "Menunggu"),
        ("A002", "SK Yudisium", "berkas/M002/sk_yudisium.pdf", "Valid"),
        ("A003", "Transkrip Nilai", "berkas/M003/transkrip.pdf", "Valid"),
        ("A003", "Bukti Pembayaran", "berkas/M003/pembayaran.pdf", "Valid"),
        ("A003", "SK Yudisium", "berkas/M003/sk_yudisium.pdf", "Valid"),
        ("A004", "Transkrip Nilai", "berkas/M004/transkrip.pdf", "Tidak Valid"),
        ("A004", "Bukti Pembayaran", "berkas/M004/pembayaran.pdf", "Valid"),
        ("A005", "Transkrip Nilai", "berkas/M005/transkrip.pdf", "Valid"),
        ("A005", "Bukti Pembayaran", "berkas/M005/pembayaran.pdf", "Menunggu"),
    ], columns=["ID_Pengajuan", "Jenis_Berkas", "Path_File", "Status_Berkas"])

    return prodi, mhs, petugas, pengajuan, berkas

if "data" not in st.session_state:
    st.session_state.data = init_data()

prodi, mhs, petugas, pengajuan, berkas = st.session_state.data

# Gabungkan data utama
df_utama = (
    pengajuan
    .merge(mhs, on="NIM", how="left")
    .merge(prodi, on="ID_Prodi", how="left")
    .merge(petugas, on="ID_Petugas", how="left")
)

st.title("Dashboard Analisis Pengajuan Wisuda")

# Ringkasan Metrik
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Pengajuan", len(df_utama))
c2.metric("Diverifikasi", len(df_utama[df_utama["Status_Verifikasi"] == "Diverifikasi"]))
c3.metric("Menunggu", len(df_utama[df_utama["Status_Verifikasi"] == "Menunggu"]))
c4.metric("Rata-rata IPK", f"{df_utama['IPK'].mean():.2f}")

st.divider()

# Grafik Ringkasan
col_g1, col_g2 = st.columns(2)
with col_g1:
    st.subheader("Status Verifikasi Pengajuan")
    st.bar_chart(df_utama["Status_Verifikasi"].value_counts())

with col_g2:
    st.subheader("Jumlah Pengajuan per Program Studi")
    st.bar_chart(df_utama["Nama_Prodi"].value_counts())

st.divider()

# Tabel Data Pengajuan
st.subheader("Data Pengajuan Wisuda")
st.dataframe(df_utama, use_container_width=True, hide_index=True)

# Fitur khusus role 'full' (Admin)
if role == "full":
    st.divider()
    st.subheader("Kelola Status & Berkas (Admin)")

    col_e1, col_e2 = st.columns(2)
    with col_e1:
        id_pilih = st.selectbox("Pilih ID Pengajuan", pengajuan["ID_Pengajuan"].tolist())
        status_baru = st.selectbox("Ubah Status Verifikasi", ["Diverifikasi", "Menunggu", "Ditolak"])
        if st.button("Simpan Status"):
            pengajuan.loc[pengajuan["ID_Pengajuan"] == id_pilih, "Status_Verifikasi"] = status_baru
            st.session_state.data = (prodi, mhs, petugas, pengajuan, berkas)
            st.success(f"Status {id_pilih} berhasil diperbarui menjadi {status_baru}.")
            st.rerun()

    with col_e2:
        st.write(f"**Daftar Berkas untuk {id_pilih}:**")
        berkas_filter = berkas[berkas["ID_Pengajuan"] == id_pilih]
        st.dataframe(berkas_filter, use_container_width=True, hide_index=True)
