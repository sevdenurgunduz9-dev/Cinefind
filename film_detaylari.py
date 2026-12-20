import streamlit as st
import re

def film_detaylarini_goster(filmler, puanlar):

    st.header("🎬 Film Detayları")
    st.write("İncelemek istediğiniz filmi seçin.")

    if filmler.empty:
        st.warning("Film listesi boş.")
        return

    film_adi = st.selectbox(
        "Film seçiniz:",
        filmler["title"].dropna().unique()
    )

    film = filmler[filmler["title"] == film_adi].iloc[0]

    st.subheader(film["title"])

    # Film yılını bulma
    yil = re.search(r"\((\d{4})\)", str(film["title"]))

    if yil:
        st.write("📅 Çıkış Yılı:", yil.group(1))
    else:
        st.write("📅 Çıkış Yılı: Bilinmiyor")

    # Film türlerini gösterme
    turler = str(film["genres"]).split("|")

    st.write("🎭 Film Türleri:")
    for tur in turler:
        st.write("- ", tur)

    # Film puanlarını bulma
    film_puanlari = puanlar[
        puanlar["movieId"] == film["movieId"]
    ]

    st.divider()
    st.subheader("⭐ Film İstatistikleri")

    if not film_puanlari.empty:

        ortalama = film_puanlari["rating"].mean()
        toplam = len(film_puanlari)

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Ortalama Puan",
                round(ortalama, 2)
            )

        with col2:
            st.metric(
                "Toplam Oy",
                toplam
            )

    else:
        st.info("Bu film henüz puanlanmamış.")

    st.divider()

    st.subheader("📌 Film Özeti")

    st.write("Film:", film["title"])
    st.write("Tür:", ", ".join(turler))
    st.write("Film ID:", film["movieId"])

    st.success("Film detayları başarıyla gösterildi.")