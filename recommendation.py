import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


class FilmOneriSistemi:
    """Kullanici benzerligine gore film onerir."""

    def __init__(self, ratings):
        self.ratings = ratings

        self.film_matrisi = ratings.pivot_table(
            index="userId",
            columns="movieId",
            values="rating"
        )

        self.benzerlik = cosine_similarity(
            self.film_matrisi.fillna(0)
        )

        self.benzerlik_df = pd.DataFrame(
            self.benzerlik,
            index=self.film_matrisi.index,
            columns=self.film_matrisi.index
        )

    def film_oner(self, user_id, adet=5):
        """Kullaniciya benzer kullanicilarin filmlerini onerir."""

        if user_id not in self.film_matrisi.index:
            return None

        benzer_kullanicilar = self.benzerlik_df[user_id]

        benzer_kullanicilar = benzer_kullanicilar.drop(
            user_id
        ).sort_values(ascending=False).head(5)

        benzer_kullanicilar = benzer_kullanicilar[
            benzer_kullanicilar > 0
        ]

        if benzer_kullanicilar.empty:
            return None

        benzer_puanlar = self.film_matrisi.loc[
            benzer_kullanicilar.index
        ]

        agirlikli_puan = benzer_puanlar.mul(
            benzer_kullanicilar, axis=0
        ).sum(axis=0)

        agirlik_toplami = benzer_puanlar.notna().mul(
            benzer_kullanicilar, axis=0
        ).sum(axis=0)

        tahmini_puanlar = (
            agirlikli_puan / agirlik_toplami.replace(0, float("nan"))
        )

        izlenen_filmler = self.film_matrisi.loc[user_id].dropna().index

        tahmini_puanlar = tahmini_puanlar.drop(
            index=izlenen_filmler, errors="ignore"
        )

        return tahmini_puanlar.sort_values(
            ascending=False
        ).head(adet)