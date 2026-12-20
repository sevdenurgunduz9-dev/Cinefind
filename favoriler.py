import json
import os

DOSYA_ADI = "favoriler.json"


def favorileri_getir():
    if not os.path.exists(DOSYA_ADI):
        return []

    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            return json.load(dosya)
    except (json.JSONDecodeError, OSError):
        return []


def favori_ekle(film_id):
    favoriler = favorileri_getir()

    film_id = int(film_id)

    if film_id not in favoriler:
        favoriler.append(film_id)

    favorileri_kaydet(favoriler)


def favori_sil(film_id):
    favoriler = favorileri_getir()

    if film_id in favoriler:
        favoriler.remove(film_id)

    favorileri_kaydet(favoriler)


def favorileri_kaydet(favoriler):
    with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
        json.dump(favoriler, dosya, ensure_ascii=False, indent=4)