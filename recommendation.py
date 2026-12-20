"""Film verilerini yönetir ve benzerlik tabanlı öneriler üretir."""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


FILMLER = [
    {"id": 1, "ad": "Inception", "tur": "Bilim Kurgu", "yil": 2010, "puan": 8.8, "aciklama": "Rüyalar ve zihin yolculuğu"},
    {"id": 2, "ad": "Interstellar", "tur": "Bilim Kurgu", "yil": 2014, "puan": 8.7, "aciklama": "Uzay ve zaman yolculuğu"},
    {"id": 3, "ad": "The Matrix", "tur": "Bilim Kurgu", "yil": 1999, "puan": 8.7, "aciklama": "Sanal dünya ve teknoloji"},
    {"id": 4, "ad": "Avatar", "tur": "Bilim Kurgu", "yil": 2009, "puan": 7.9, "aciklama": "Uzay ve macera"},
    {"id": 5, "ad": "Titanic", "tur": "Romantik", "yil": 1997, "puan": 7.9, "aciklama": "Aşk ve dram"},
    {"id": 6, "ad": "The Notebook", "tur": "Romantik", "yil": 2004, "puan": 7.8, "aciklama": "Aşk ve duygusal hikaye"},
    {"id": 7, "ad": "La La Land", "tur": "Romantik", "yil": 2016, "puan": 8.0, "aciklama": "Aşk müzik ve hayaller"},
    {"id": 8, "ad": "The Conjuring", "tur": "Korku", "yil": 2013, "puan": 7.5, "aciklama": "Gizemli ve korkutucu olaylar"},
    {"id": 9, "ad": "A Quiet Place", "tur": "Korku", "yil": 2018, "puan": 7.5, "aciklama": "Gerilim ve hayatta kalma"},
    {"id": 10, "ad": "IT", "tur": "Korku", "yil": 2017, "puan": 7.3, "aciklama": "Gizem ve korku"},
    {"id": 11, "ad": "The Dark Knight", "tur": "Aksiyon", "yil": 2008, "puan": 9.0, "aciklama": "Kahraman ve suç mücadelesi"},
    {"id": 12, "ad": "Gladiator", "tur": "Aksiyon", "yil": 2000, "puan": 8.5, "aciklama": "Savaş ve intikam"},
    {"id": 13, "ad": "John Wick", "tur": "Aksiyon", "yil": 2014, "puan": 7.4, "aciklama": "Aksiyon ve mücadele"},
    {"id": 14, "ad": "Mad Max Fury Road", "tur": "Aksiyon", "yil": 2015, "puan": 8.1, "aciklama": "Macera ve mücadele"},
    {"id": 15, "ad": "Forrest Gump", "tur": "Dram", "yil": 1994, "puan": 8.8, "aciklama": "Hayat ve dostluk"},
    {"id": 16, "ad": "The Green Mile", "tur": "Dram", "yil": 1999, "puan": 8.6, "aciklama": "Duygu ve insanlık"},
    {"id": 17, "ad": "The Shawshank Redemption", "tur": "Dram", "yil": 1994, "puan": 9.3, "aciklama": "Umut ve özgürlük"},
    {"id": 18, "ad": "Joker", "tur": "Dram", "yil": 2019, "puan": 8.4, "aciklama": "Psikoloji ve toplum"},
    {"id": 19, "ad": "Toy Story", "tur": "Animasyon", "yil": 1995, "puan": 8.3, "aciklama": "Oyuncaklar ve dostluk"},
    {"id": 20, "ad": "Coco", "tur": "Animasyon", "yil": 2017, "puan": 8.4, "aciklama": "Aile ve müzik"},
    {"id": 21, "ad": "Inside Out", "tur": "Animasyon", "yil": 2015, "puan": 8.1, "aciklama": "Duygular ve aile"},
    {"id": 22, "ad": "Finding Nemo", "tur": "Animasyon", "yil": 2003, "puan": 8.2, "aciklama": "Deniz ve macera"},
    {"id": 23, "ad": "The Hangover", "tur": "Komedi", "yil": 2009, "puan": 7.7, "aciklama": "Eğlence ve arkadaşlık"},
    {"id": 24, "ad": "Home Alone", "tur": "Komedi", "yil": 1990, "puan": 7.7, "aciklama": "Aile ve komik olaylar"},
    {"id": 25, "ad": "The Mask", "tur": "Komedi", "yil": 1994, "puan": 7.0, "aciklama": "Eğlence ve fantastik olaylar"},
    {"id": 26, "ad": "Shrek", "tur": "Animasyon", "yil": 2001, "puan": 7.9, "aciklama": "Fantastik macera ve komedi"},
    {"id": 27, "ad": "The Avengers", "tur": "Aksiyon", "yil": 2012, "puan": 8.0, "aciklama": "Süper kahraman ve macera"},
    {"id": 28, "ad": "Gravity", "tur": "Bilim Kurgu", "yil": 2013, "puan": 7.7, "aciklama": "Uzay ve hayatta kalma"},
    {"id": 29, "ad": "Up", "tur": "Animasyon", "yil": 2009, "puan": 8.3, "aciklama": "Macera ve dostluk"},
    {"id": 30, "ad": "The Proposal", "tur": "Romantik", "yil": 2009, "puan": 6.8, "aciklama": "Aşk ve komedi"}
]


class FilmOneriSistemi:
    """Filmleri analiz ederek kullanıcıya benzer filmler önerir."""

    def __init__(self):
        self.filmler = pd.DataFrame(FILMLER)
        self.vektor = TfidfVectorizer()
        self.film_matrisi = self.vektor.fit_transform(
            self.filmler["tur"] + " " + self.filmler["aciklama"]
        )
        self.benzerlik = cosine_similarity(self.film_matrisi)

    def tum_filmleri_getir(self):
        """Bütün filmleri döndürür."""
        return self.filmler.copy()

    def film_ara(self, kelime):
        """Film adına göre arama yapar."""
        return self.filmler[
            self.filmler["ad"].str.contains(kelime, case=False, na=False)
        ]

    def tur_filtrele(self, tur):
        """Seçilen türe ait filmleri getirir."""
        if tur == "Tümü":
            return self.tum_filmleri_getir()
        return self.filmler[self.filmler["tur"] == tur]

    def film_bilgisi(self, film_adi):
        """Film hakkında bilgi döndürür."""
        sonuc = self.film_ara(film_adi)
        if sonuc.empty:
            return None
        return sonuc.iloc[0]

    def film_oner(self, film_adi, adet=5):
        """Seçilen filme benzeyen filmleri önerir."""
        sonuc = self.film_ara(film_adi)

        if sonuc.empty:
            return pd.DataFrame()

        film_id = sonuc.index[0]
        puanlar = list(enumerate(self.benzerlik[film_id]))
        puanlar.sort(key=lambda x: x[1], reverse=True)

        oneriler = [
            (i, puan) for i, puan in puanlar
            if i != film_id
        ][:adet]

        indeksler = [i for i, puan in oneriler]
        sonuc = self.filmler.iloc[indeksler].copy()
        sonuc["benzerlik"] = [
            round(puan * 100, 2) for i, puan in oneriler
        ]

        return sonuc

    def turleri_getir(self):
        """Film türlerinin listesini döndürür."""
        return sorted(self.filmler["tur"].unique())

    def en_yuksek_puanlilar(self, adet=5):
        """En yüksek puanlı filmleri getirir."""
        return self.filmler.nlargest(adet, "puan")

    def istatistik_getir(self):
        """Film türlerinin sayısını hesaplar."""
        return self.filmler["tur"].value_counts()

    def ortalama_puan(self):
        """Filmlerin ortalama puanını hesaplar."""
        return round(self.filmler["puan"].mean(), 2)