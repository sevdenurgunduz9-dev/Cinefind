import streamlit as st
import pandas as pd


def tur_benzerligi(tur1, tur2):
    tur1 = set(str(tur1).split("|"))
    tur2 = set(str(tur2).split("|"))

    ortak = tur1.intersection(tur2)
    toplam = tur1.union(tur2)

    if not toplam:
        return 0

    return len(ortak) / len(toplam)


def gelismis_oneri_goster(filmler, puanlar):

    st.header("🎬 Gelişmiş Film Önerisi")

    if filmler.empty or puanlar.empty:
        st.warning("Film veya puan verisi bulunamadı.")
        return

    film_listesi = filmler["title"].dropna().unique()

    secilen_film = st.selectbox(
        "Sevdiğiniz filmi seçin:",
        film_listesi
    )

    film = filmler[
        filmler["title"] == secilen_film
    ].iloc[0]

    st.write("Seçilen Film:", secilen_film)
    st.write("Film Türleri:", film["genres"])

    oneriler = []

    for _, aday in filmler.iterrows():

        if aday["movieId"] == film["movieId"]:
            continue

        benzerlik = tur_benzerligi(
            film["genres"],
            aday["genres"]
        )

        if benzerlik == 0:
            continue

        aday_puanlari = puanlar[
            puanlar["movieId"] == aday["movieId"]
        ]

        if aday_puanlari.empty:
            continue

        ortalama = aday_puanlari["rating"].mean()
        oy_sayisi = len(aday_puanlari)

        if ortalama < 3:
            continue

        puan = (
            benzerlik * 0.6 +
            (ortalama / 5) * 0.4
        )

        oneriler.append({
            "Film": aday["title"],
            "Tür": aday["genres"],
            "Ortalama Puan": round(ortalama, 2),
            "Benzerlik": round(benzerlik * 100, 2),
            "Oy Sayısı": oy_sayisi,
            "Öneri Puanı": round(puan, 3)
        })

    if not oneriler:
        st.info("Uygun film önerisi bulunamadı.")
        return

    sonuc = pd.DataFrame(oneriler)

    sonuc = sonuc.sort_values(
        by="Öneri Puanı",
        ascending=False
    )

    st.subheader("⭐ Size Özel 5 Film")

    for sira, (_, satir) in enumerate(
        sonuc.head(5).iterrows(), start=1
    ):

        st.write(f"### {sira}. {satir['Film']}")
        st.write("Tür:", satir["Tür"])
        st.write("Ortalama Puan:", satir["Ortalama Puan"])
        st.write("Benzerlik:", f"%{satir['Benzerlik']}")
        st.write("Oy Sayısı:", satir["Oy Sayısı"])
        st.divider()