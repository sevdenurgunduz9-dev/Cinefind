import pandas as pd
from recommendation import FilmOneriSistemi

movies = pd.read_csv("movies.csv") 
ratings = pd.read_csv("ratings.csv")

sistem = FilmOneriSistemi(ratings)
print(movies.shape)
print(ratings.shape)

print(movies.head())
print(ratings.head())

print(movies.columns)
print(ratings.columns)

print("================================")
print("   CINEFIND FILM SISTEMI   ")
print("================================")

print("\n------ ANA MENU ------")
print("1 - Film Oner")
print("2 - Film Ara")
print("3 - Cikis")

secim = input("\nSeciminiz: ")

if secim == "1":
    print("\n--- KISIYE OZEL FILM ONERISI ---")

    try:
        user_id = int(input("Kullanici numaranizi girin: "))

        oneriler = sistem.film_oner(user_id)

        if oneriler is None or oneriler.empty:
            print("Bu kullanici icin film onerisi bulunamadi.")

        else:
            print("\nSize ozel film onerileri:\n")

            for movie_id, puan in oneriler.items():
                film = movies[movies["movieId"] == movie_id]

                if not film.empty:
                    film_adi = film.iloc[0]["title"]
                    print(f"{film_adi} - Tahmini puan: {puan:.2f}")

    except ValueError:
        print("Lutfen gecerli bir kullanici numarasi girin!")

elif secim == "2":
    print("\n--- FILM ARAMA ---")

    aranan = input("Aramak istediginiz film: ")

    bulunan_filmler = movies[
        movies["title"].str.contains(aranan, case=False, na=False)
    ]

    if bulunan_filmler.empty:
        print("Film bulunamadi.")

    else:
        for _, film in bulunan_filmler.head(10).iterrows():

            film_puanlari = ratings[
                ratings["movieId"] == film["movieId"]
            ]["rating"]

            if not film_puanlari.empty:
                ortalama = film_puanlari.mean()
            else:
                ortalama = 0

            print("\nFilm:", film["title"])
            print("Tur:", film["genres"])
            print("Ortalama puan:", round(ortalama, 2))

elif secim == "3":
    print("\nCinefind kullandiginiz icin tesekkurler!")
else: 
    print("Gecersiz secim! Lutfen 1, 2 veya 3 girin.")



    