import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# HALAMAN

st.set_page_config(
    page_title="SPK Wisata Jogja",
    page_icon="🏝️",
    layout="wide"
)

def load_css():
    with open("style.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# LOAD DATASET

@st.cache_data
def load_data():

    tour = pd.read_csv("tour.csv")
    rating = pd.read_csv("tour_rating.csv")
    user = pd.read_csv("user.csv")

    return tour, rating, user


tour, rating, user = load_data()

# SIDEBAR MENU

st.sidebar.title("📌 Menu Navigasi")

menu = st.sidebar.radio(
    "",
    [
        "🏠 Home",
        "📊 Lihat Dataset",
        "🧮 Perhitungan AHP",
        "📜 History Perhitungan",
        "👥 Profil Kelompok"
    ]
)

# HOME

if menu == "🏠 Home":

    st.markdown("""
    <div class="hero-home">
        <h1>🏝️ SPK Prioritas Pengembangan Wisata</h1>
        <p><h4>
        Sistem Pendukung Keputusan menggunakan metode AHP
        untuk membantu menentukan destinasi wisata yang
        diprioritaskan pengembangannya di Yogyakarta.</h4>
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.info("""
    📌 Deskripsi Project

    Aplikasi ini merupakan Sistem Pendukung Keputusan (SPK)
    untuk menentukan prioritas pengembangan destinasi wisata
    di Yogyakarta menggunakan metode AHP
    (Analytical Hierarchy Process).

    Sistem membantu pengguna menentukan wisata
    yang paling layak diprioritaskan berdasarkan:

    - Rating Wisata
    - Harga Tiket
    - Durasi Kunjungan
    - Popularitas
    - Jumlah Review
    """)

    st.info("""
    ✅ Fitur Utama Aplikasi

    - Perhitungan AHP (Pairwise Comparison)
    - Input Bobot Langsung
    - Perhitungan Consistency Ratio (CR)
    - Ranking Destinasi Wisata
    - Grafik Ranking
    - History Perhitungan
    """)

    st.info("""
    📂 Dataset yang Digunakan

    1. tour.csv
    2. tour_rating.csv
    3. user.csv

    🌐 Sumber Dataset:
    https://www.kaggle.com/datasets/saufan/dataset-pariwisata-yogyakarta
    """)

# DATASET

elif menu == "📊 Lihat Dataset":

    st.title("📊 Dataset Pariwisata Yogyakarta")

    # =====================
    # METRIC DATASET
    # =====================

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "🏝️ Jumlah Wisata",
            len(tour)
        )

    with col2:
        st.metric(
            "⭐ Jumlah Rating",
            len(rating)
        )

    with col3:
        st.metric(
            "👤 Jumlah User",
            len(user)
        )

    st.markdown("---")

    # =====================
    # TAB DATASET
    # =====================

    tab1, tab2, tab3 = st.tabs([
        "🏝️ Destinasi",
        "⭐ Rating",
        "👤 User"
    ])

    with tab1:

        st.dataframe(
            tour,
            use_container_width=True
        )

    with tab2:

        st.dataframe(
            rating,
            use_container_width=True
        )

    with tab3:

        st.dataframe(
            user,
            use_container_width=True
        )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Jumlah Wisata",
            len(tour)
        )

    with col2:
        st.metric(
            "Kategori",
            tour["Category"].nunique()
        )

    with col3:
        st.metric(
            "Harga Rata-rata",
            round(tour["Price"].mean())
        )

    with col4:
        st.metric(
            "Rating Rata-rata",
            round(
                tour["Rating"].mean(),
                2
            )
        )

    
        # =====================
    # GRAFIK DATASET
    # =====================

    st.subheader("📊 Ringkasan Dataset")

    # BARIS 1

    col1, col2 = st.columns(2)

    with col1:

        category_count = (
            tour["Category"]
            .value_counts()
        )

        fig, ax = plt.subplots()

        ax.bar(
            category_count.index,
            category_count.values
        )

        ax.set_title(
            "Distribusi Kategori Wisata"
        )

        plt.xticks(
            rotation=45,
            ha="right"
        )

        st.pyplot(fig)

    with col2:

        avg_price = (
            tour.groupby("Category")["Price"]
            .mean()
            .sort_values(
                ascending=False
            )
        )

        fig2, ax2 = plt.subplots()

        ax2.bar(
            avg_price.index,
            avg_price.values
        )

        ax2.set_title(
            "Rata-rata Harga per Kategori"
        )

        plt.xticks(
            rotation=45,
            ha="right"
        )

        st.pyplot(fig2)

    # BARIS 2

    col3, col4 = st.columns(2)

    with col3:

        fig3, ax3 = plt.subplots()

        ax3.hist(
            tour["Price"],
            bins=10
        )

        ax3.set_title(
            "Distribusi Harga Wisata"
        )

        ax3.set_xlabel(
            "Harga"
        )

        ax3.set_ylabel(
            "Jumlah Wisata"
        )

        st.pyplot(fig3)

    with col4:

        fig4, ax4 = plt.subplots()

        ax4.hist(
            tour["Rating"],
            bins=10
        )

        ax4.set_title(
            "Distribusi Rating Wisata"
        )

        ax4.set_xlabel(
            "Rating"
        )

        ax4.set_ylabel(
            "Jumlah Wisata"
        )

        st.pyplot(fig4)

    # BARIS 3

    st.subheader("⭐ Top 10 Wisata Berdasarkan Rating")

    top_rating = (
        tour.sort_values(
            by="Rating",
            ascending=False
        )
        .head(10)
    )

    fig5, ax5 = plt.subplots(
        figsize=(10, 5)
    )

    ax5.barh(
        top_rating["Place_Name"],
        top_rating["Rating"]
    )

    ax5.set_title(
        "Top 10 Rating Wisata"
    )

    ax5.invert_yaxis()

    st.pyplot(fig5)

    st.markdown("---")

# PERHITUNGAN AHP

elif menu == "🧮 Perhitungan AHP":

    st.title("🧮 Perhitungan AHP")

    # PILIH MODE

    mode = st.radio(
        "Pilih Metode Input Bobot",
        [
            "AHP (Pairwise Comparison)",
            "Input Bobot Langsung"
        ]
    )

    # KRITERIA

    criteria = [
        "Rating",
        "Harga",
        "Durasi",
        "Popularitas",
        "Review"
    ]

    n = len(criteria)

    # MODE AHP

    if mode == "AHP (Pairwise Comparison)":

        st.subheader("Input Pairwise Comparison")

        st.info("""
        📊 Skala AHP

        ⬅️ Kiri lebih penting : 3, 5, 7, 9

        ⚖️ Sama penting : 1

        ➡️ Kanan lebih penting : 3, 5, 7, 9
        """)

        ahp_value = {
            "9←": 9,
            "7←": 7,
            "5←": 5,
            "3←": 3,
            "1": 1,
            "3→": 1/3,
            "5→": 1/5,
            "7→": 1/7,
            "9→": 1/9
        }

        matrix = np.ones((n, n))

        col1, col2 = st.columns(2)

# KOLOM 1

        with col1:

            # Rating vs Harga

            choice = st.select_slider(
                "Rating vs Harga",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="rvh",
                help="Geser ke kiri jika Rating lebih penting, ke kanan jika Harga lebih penting"
            )

            matrix[0][1] = ahp_value[choice]

            # Rating vs Durasi

            choice = st.select_slider(
                "Rating vs Durasi",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="rvd",
                help="Geser ke kiri jika Rating lebih penting, ke kanan jika Durasi lebih penting"
            )

            matrix[0][2] = ahp_value[choice]

            # Rating vs Popularitas

            choice = st.select_slider(
                "Rating vs Popularitas",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="rvp",
                help="Geser ke kiri jika Rating lebih penting, ke kanan jika Popularitas lebih penting"
            )

            matrix[0][3] = ahp_value[choice]

            # Rating vs Review

            choice = st.select_slider(
                "Rating vs Review",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="rvr",
                help="Geser ke kiri jika Rating lebih penting, ke kanan jika Review lebih penting"
            )

            matrix[0][4] = ahp_value[choice]

            # Harga vs Durasi

            choice = st.select_slider(
                "Harga vs Durasi",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="hvd",
                help="Geser ke kiri jika Harga lebih penting, ke kanan jika Durasi lebih penting"
            )

            matrix[1][2] = ahp_value[choice]

        # KOLOM 2

        with col2:

            # Harga vs Popularitas

            choice = st.select_slider(
                "Harga vs Popularitas",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="hvp",
                help="Geser ke kiri jika Harga lebih penting, ke kanan jika Popularitas lebih penting"
            )

            matrix[1][3] = ahp_value[choice]

            # Harga vs Review

            choice = st.select_slider(
                "Harga vs Review",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="hvr",
                help="Geser ke kiri jika Harga lebih penting, ke kanan jika Review lebih penting"
            )

            matrix[1][4] = ahp_value[choice]

            # Durasi vs Popularitas

            choice = st.select_slider(
                "Durasi vs Popularitas",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="dvp",
                help="Geser ke kiri jika Durasi lebih penting, ke kanan jika Popularitas lebih penting"
            )

            matrix[2][3] = ahp_value[choice]

            # Durasi vs Review

            choice = st.select_slider(
                "Durasi vs Review",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="dvr",
                help="Geser ke kiri jika Durasi lebih penting, ke kanan jika Review lebih penting"
            )

            matrix[2][4] = ahp_value[choice]

            # Popularitas vs Review

            choice = st.select_slider(
                "Popularitas vs Review",
                options=["9←","7←","5←","3←","1","3→","5→","7→","9→"],
                value="1",
                key="pvr",
                help="Geser ke kiri jika Popularitas lebih penting, ke kanan jika Review lebih penting"
            )

            matrix[3][4] = ahp_value[choice]

        # MATRIX

        for i in range(n):
            for j in range(i + 1, n):
                matrix[j][i] = 1 / matrix[i][j]
        
        # NORMALISASI

        col_sum = matrix.sum(axis=0)
        normalized_matrix = matrix / col_sum

        # VECTOR

        priority_vector = normalized_matrix.mean(axis=1)

        # CR

        weighted_sum = np.dot(matrix, priority_vector)
        consistency_vector = weighted_sum / priority_vector
        lambda_max = consistency_vector.mean()

        CI = (lambda_max - n) / (n - 1)
        RI_dict = {
            1:0,
            2:0,
            3:0.58,
            4:0.90,
            5:1.12,
            6:1.24,
            7:1.32,
            8:1.41,
            9:1.45,
            10:1.49
        }

        RI = RI_dict[n]
        CR = CI / RI

        # STATUS KONSISTENSI

        st.subheader("📌 Status Konsistensi")
        st.metric(
            "Consistency Ratio (CR)",
            round(CR, 4)
        )

        if CR < 0.1:
            st.success("Konsisten ✅")
        else:
            st.error("Tidak Konsisten ❌")

        weights = priority_vector

    # MODE BOBOT LANGSUNG

    else:

        st.subheader("Input Bobot Langsung")
        col1, col2 = st.columns(2)

        with col1:

            rating_w = st.slider(
                "Bobot Rating",
                0.0, 1.0, 0.2
            )

            harga_w = st.slider(
                "Bobot Harga",
                0.0, 1.0, 0.2
            )

            durasi_w = st.slider(
                "Bobot Durasi",
                0.0, 1.0, 0.2
            )

        with col2:

            popularitas_w = st.slider(
                "Bobot Popularitas",
                0.0, 1.0, 0.2
            )

            review_w = st.slider(
                "Bobot Review",
                0.0, 1.0, 0.2
            )

        # NORMALISASI BOBOT

        total = (
            rating_w +
            harga_w +
            durasi_w +
            popularitas_w +
            review_w
        )

        st.metric(
        "Total Bobot Input",
        round(total, 2)
        )

        if total == 0:

            weights = np.array([0.2] * 5)

        else:

            weights = np.array([
                rating_w,
                harga_w,
                durasi_w,
                popularitas_w,
                review_w
            ]) / total

        st.subheader("Bobot Normalisasi")

        weight_df = pd.DataFrame({
            "Kriteria": criteria,
            "Bobot": weights
        })

        st.dataframe(weight_df)

        CR = None

    # PILIH ALTERNATIF

    st.subheader("Pilih Alternatif Wisata")

    wisata = st.multiselect(
        "Pilih Destinasi Wisata",
        tour["Place_Name"].unique()
    )

    # BUTTON HITUNG

    if st.button("Hitung AHP"):

        # VALIDASI

        if len(wisata) <2 :
            st.warning("⚠️Pilih minimal 2 wisata")
            st.stop()

        st.success("✅ Perhitungan Berhasil")

        # FILTER DATA

        sample = tour[
            tour["Place_Name"].isin(wisata)
        ].copy()

        if sample.empty:
            st.error("Data wisata tidak ditemukan")
            st.stop()

        # HITUNG POPULARITAS

        popularity = rating.groupby("Place_Id").size() \
            .reset_index(name="Popularity")

        # HITUNG REVIEW

        review_count = rating.groupby("Place_Id")[
            "Place_Ratings"
        ].count().reset_index(name="Review_Count")

        # GABUNGKAN DATA

        sample = pd.merge(sample, popularity, on="Place_Id")
        sample = pd.merge(sample, review_count, on="Place_Id")

        # HITUNG SCORE

        sample["Score"] = (
            sample["Rating"] * weights[0] +
            (1 / sample["Price"].replace(0, 1)) * weights[1] +
            sample["Time_Minutes"].fillna(60) * weights[2] +
            sample["Popularity"] * weights[3] +
            sample["Review_Count"] * weights[4]
        )

        # SORT RANKING

        ranking = sample.sort_values(
            by="Score",
            ascending=False
        )

        st.session_state["ranking"] = ranking
        st.session_state["weights"] = weights

        ranking = ranking.reset_index(drop=True)
        ranking.index = ranking.index + 1
        ranking["Ranking"] = ranking.index
        ranking["Score"] = ranking["Score"].round(4)

        # HISTORY

        history_data = {
            "Tanggal": pd.Timestamp.now(),
            "Metode": mode,
            "CR": "-" if CR is None else round(CR, 4),
            "Ranking 1": ranking.iloc[0]["Place_Name"],
            "Detail Ranking": ranking[
                [
                    "Ranking",
                    "Place_Name",
                    "Score"
                ]
            ].to_dict("records")
        }

        if "history" not in st.session_state:
            st.session_state["history"] = []

        st.session_state["history"].append(history_data)

        # TAMPILKAN PROSES AHP

        if mode == "AHP (Pairwise Comparison)":

            st.subheader("Matriks Perbandingan")

            matrix_df = pd.DataFrame(
                matrix,
                columns=criteria,
                index=criteria
            )

            st.dataframe(matrix_df)

            st.subheader("Matriks Normalisasi")

            norm_df = pd.DataFrame(
                normalized_matrix,
                columns=criteria,
                index=criteria
            )

            st.dataframe(norm_df)

            # DETAIL AHP

            st.subheader("Detail Perhitungan AHP")

            detail_df = pd.DataFrame({
                "Komponen": [
                    "Eigen Value",
                    "RI",
                    "CI",
                    "CR"
                ],
                "Nilai": [
                    round(lambda_max, 6),
                    round(RI, 6),
                    round(CI, 6),
                    round(CR, 6)
                ]
            })

            st.dataframe(detail_df)

            cv_df = pd.DataFrame({
                "Consistency Vector": consistency_vector
            })

            st.dataframe(cv_df)

        # BOBOT PRIORITAS

        st.subheader("Bobot Prioritas")
        weight_df = pd.DataFrame({
            "Kriteria": criteria,
            "Bobot": weights
        })

        st.dataframe(weight_df)

        fig2, ax2 = plt.subplots(figsize=(6,4))

        ax2.bar(
            criteria,
            weights
        )

        ax2.set_title(
            "Grafik Bobot Prioritas Kriteria"
        )

        st.pyplot(fig2)

        # HASIL RANKING
   
        st.subheader("🏆 Hasil Ranking")
        st.dataframe(
            ranking[
                [
                    "Ranking",
                    "Place_Name",
                    "Category",
                    "City",
                    "Price",
                    "Rating",
                    "Score"
                ]
            ]
        )

        st.subheader("📊 Grafik Ranking")

        fig, ax = plt.subplots(figsize=(10,5))

        ax.bar(
            ranking["Place_Name"],
            ranking["Score"]
        )

        ax.set_xlabel("Wisata")
        ax.set_ylabel("Score")
        ax.set_title("Grafik Hasil Ranking")

        plt.xticks(rotation=45)

        st.pyplot(fig)

# HISTORY

elif menu == "📜 History Perhitungan":

    st.title("📜 History Perhitungan")

    if "history" not in st.session_state or len(st.session_state["history"]) == 0:

        st.warning("Belum ada history perhitungan")

    else:

        # =====================
        # DATAFRAME HISTORY
        # =====================

        history_display = []

        for i, item in enumerate(st.session_state["history"]):

            history_display.append({
                "No": i + 1,
                "Tanggal": str(item["Tanggal"])[:19],
                "Metode": item["Metode"],
                "CR": item["CR"],
                "Ranking 1": item["Ranking 1"]
            })

        history_df = pd.DataFrame(history_display)

        # =====================
        # METRIC CARD
        # =====================

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "📊 Total History",
                len(st.session_state["history"])
            )

        with col2:

            metode = history_df.iloc[-1]["Metode"]

            if "AHP" in metode:
                metode = "AHP"

            elif "Bobot Langsung" in metode:
                metode = "Bobot Langsung"

            st.metric(
                "⚙️ Metode",
                metode
            )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================
        # TABEL HISTORY
        # =====================

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        # =====================
        # DETAIL RANKING
        # =====================

        st.subheader("🏆 Detail Ranking")

        selected_history = st.selectbox(
            "Pilih History",
            range(len(st.session_state["history"])),
            format_func=lambda x:
            f"History #{x+1} - "
            f"{st.session_state['history'][x]['Ranking 1']}"
        )

        selected_item = st.session_state[
            "history"
        ][selected_history]

        with st.expander("▼ Lihat Semua Ranking"):

            detail_df = pd.DataFrame(
                selected_item["Detail Ranking"]
            )

            st.dataframe(
                detail_df,
                use_container_width=True,
                hide_index=True
            )

# PROFIL KELOMPOK

elif menu == "👥 Profil Kelompok":

    st.title("👥 Profil Kelompok")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="profile-card">

        ### 👨‍💻 Anggota Kelompok 4

        1. Ilyas Jamil Hidayat (123240180)

        2. Rakha Albany (123240214)

        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="profile-card">

        ### 🎓 Mata Kuliah

        Praktikum Sistem Cerdas dan Pendukung Keputusan IF-E
                    
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("📌 Judul Project")

    st.markdown("""
        <div class="hero-project">

        <h2>SPK Penentuan Prioritas Pengembangan Destinasi Wisata</h2>

        <p><h4>
        Menggunakan Metode AHP untuk membantu
        penentuan prioritas pengembangan destinasi wisata
        di Daerah Istimewa Yogyakarta.</h4>
        </p>

        </div>
        """, unsafe_allow_html=True)