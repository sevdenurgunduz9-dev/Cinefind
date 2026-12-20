"""Cinefind uygulamasının grafiksel arayüzünü oluşturur."""

import streamlit as st

from recommendation import FilmOneriSistemi
from favoriler import favorileri_getir, favori_ekle, favori_sil
from film_detaylari import film_detaylarini_goster
from gelismis_oneri import gelismis_oneri_goster


def uygulamayi_goster():
    """Ana uygulama ekranını gösterir."""

    st.set_page_config(
        page_title="Cinefind",
        page_icon="🎬",
        layout="wide"
    )

    sistem = FilmOneriSistemi()

    st.title("🎬 CINEFIND")
    st.subheader("Kişiye Özel Film Öneri Sistemi")

    st.write(
        "Sevdiğin filmleri keşfet, benzer filmleri bul "
        "ve yeni favorilerini seç!"
    )

    st.divider()

    menu = st.sidebar.radio(
        "Menü",
        [
            "Ana Sayfa",
            "Film Ara",
            "Film Öner",
            "İstatistikler",
            "Favorilerim"
        ]
    )

    if menu == "Ana Sayfa":
        ana_sayfa(sistem)

    elif menu == "Film Ara":
        film_arama(sistem)

    elif menu == "Film Öner":
        film_onerisi(sistem)

    elif menu == "İstatistikler":
        istatistikler(sistem)

    elif menu == "Favorilerim":
        favoriler_sayfasi(sistem)


def ana_sayfa(sistem):
    """Ana sayfa bilgilerini gösterir."""

    st.header("Hoş Geldin!")

    filmler = sistem.tum_filmleri_getir()

    col1, col2, col3 = st.columns(3)

    col1.metric("Toplam Film", len(filmler))
    col2.metric("Film Türü", len(sistem.turleri_getir()))
    col3.metric("Ortalama Puan", sistem.ortalama_puan())

    st.subheader("⭐ En Yüksek Puanlı Filmler")

    en_iyiler = sistem.en_yuksek_puanlilar()

    st.dataframe(
        en_iyiler[["ad", "tur", "yil", "puan"]],
        use_container_width=True,
        hide_index=True
    )


def film_arama(sistem):
    """Film arama ve tür filtreleme ekranıdır."""

    st.header("🔎 Film Ara")

    kelime = st.text_input("Film adını yaz:")

    if kelime:
        sonuc = sistem.film_ara(kelime)

        if sonuc.empty:
            st.warning("Film bulunamadı.")

        else:
            st.dataframe(
                sonuc[["ad", "tur", "yil", "puan"]],
                use_container_width=True,
                hide_index=True
            )

            secilen_film = st.selectbox(
                "Favorilerine eklemek istediğin filmi seç:",
                sonuc["ad"].tolist(),
                key="arama_favori_sec"
            )

            if st.button("❤️ Favorilerime Ekle", key="arama_favori_ekle"):

                film_id = sonuc[
                    sonuc["ad"] == secilen_film
                ]["id"].iloc[0]

                favori_ekle(film_id)

                st.success("Film favorilerine eklendi!")

    st.divider()

    st.subheader("Film Türüne Göre Filtrele")

    secim = st.selectbox(
        "Film türü seç:",
        ["Tümü"] + sistem.turleri_getir()
    )

    filmler = sistem.tur_filtrele(secim)

    st.dataframe(
        filmler[["ad", "tur", "yil", "puan"]],
        use_container_width=True,
        hide_index=True
    )


def film_onerisi(sistem):
    """Benzerlik algoritmasıyla film önerir."""

    st.header("🤖 Film Öneri Sistemi")

    st.write(
        "Sevdiğin bir filmi seç. Sistemimiz sana "
        "benzer filmleri önersin."
    )

    filmler = sistem.tum_filmleri_getir()

    secilen_film = st.selectbox(
        "Sevdiğin filmi seç:",
        filmler["ad"].tolist()
    )

    if st.button("Bana Film Öner", use_container_width=True):

        oneriler = sistem.film_oner(secilen_film)

        if oneriler.empty:
            st.warning("Öneri oluşturulamadı.")

        else:
            st.success("Senin için önerilerimiz hazır!")

            st.dataframe(
                oneriler[
                    ["ad", "tur", "yil", "puan", "benzerlik"]
                ],
                use_container_width=True,
                hide_index=True
            )

            secilen_favori = st.selectbox(
                "Favorilerine eklemek istediğin filmi seç:",
                oneriler["ad"].tolist(),
                key="oneri_favori"
            )

            if st.button(
                "❤️ Favorilerime Ekle",
                key="oneri_ekle"
            ):

                film_id = oneriler[
                    oneriler["ad"] == secilen_favori
                ]["id"].iloc[0]

                favori_ekle(film_id)

                st.success("Film favorilerine eklendi!")


def istatistikler(sistem):
    """Film istatistiklerini gösterir."""

    st.header("📊 Film İstatistikleri")

    veriler = sistem.istatistik_getir()

    st.subheader("Film Türlerinin Dağılımı")

    st.bar_chart(veriler)

    st.subheader("En Yüksek Puanlı Filmler")

    en_iyiler = sistem.en_yuksek_puanlilar(10)

    st.bar_chart(
        en_iyiler.set_index("ad")["puan"]
    )

    st.write(
        "Ortalama film puanı:",
        sistem.ortalama_puan()
    )


def favoriler_sayfasi(sistem):
    """Kullanıcının favori filmlerini gösterir."""

    st.header("❤️ Favorilerim")

    favoriler = favorileri_getir()

    filmler = sistem.tum_filmleri_getir()

    if not favoriler:
        st.info("Henüz favori filmin bulunmuyor.")
        return

    favori_filmler = filmler[
        filmler["id"].isin(favoriler)
    ]

    if favori_filmler.empty:
        st.info("Favori listenizde gösterilecek film bulunamadı.")
        return

    st.subheader("⭐ Favori Film Listen")

    st.dataframe(
        favori_filmler[["ad", "tur", "yil", "puan"]],
        use_container_width=True,
        hide_index=True
    )

    secilen = st.selectbox(
        "Favorilerinden çıkarmak istediğin filmi seç:",
        favori_filmler["ad"].tolist(),
        key="favori_sil_sec"
    )

    if st.button("🗑️ Favorilerimden Çıkar"):

        film_id = favori_filmler[
            favori_filmler["ad"] == secilen
        ]["id"].iloc[0]

        favori_sil(film_id)

        st.success("Film favorilerinden çıkarıldı!")

        st.rerun()


if __name__ == "__main__":
    uygulamayi_goster()