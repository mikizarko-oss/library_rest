# Library API

REST API za upravljanje bibliotekom, knjigama, autorima i pozajmicama, razvijen korišćenjem Django REST Framework-a.

## Tehnologije

- Python 3.14
- Django 6.1.4
- Django REST Framework 3.18.3
- django-filter 26.2
- MySQL
- mysqlclient

## Funkcionalnosti

### Autori
- Kreiranje, pregled, izmena i brisanje autora.
- Prikaz knjiga određenog autora.
- Validacija godine rođenja.

### Knjige
- Kreiranje, pregled, izmena i brisanje knjiga.
- Povezivanje knjiga sa autorima.
- Prikaz imena i prezimena autora.
- Jedinstven ISBN.
- Validacija ISBN-a (10 ili 13 cifara).
- Validacija godine izdanja.
- Validacija broja primeraka.
- Prikaz ukupnog i dostupnog broja primeraka.
- Pretraga po naslovu i prezimenu autora.
- Filtriranje po autoru i opsegu godina izdanja.
- Sortiranje po naslovu i godini izdanja.

### Pozajmice
- Pozajmljivanje knjiga.
- Automatsko određivanje roka vraćanja od 14 dana.
- Evidencija datuma pozajmice i vraćanja.
- Sprečavanje pozajmice kada nema dostupnih primeraka.
- Sprečavanje ponovnog vraćanja iste knjige.
- Prikaz aktivnih i zakasnelih pozajmica.
- Ograničenje od maksimalno tri aktivne pozajmice po članu.
- Validacija podataka člana.

## API endpointi

Osnovni URL:

`http://127.0.0.1:8000/api/`

| Metoda | Endpoint | Opis |
|---|---|---|
| GET | `/authors/` | Lista autora |
| POST | `/authors/` | Kreiranje autora |
| GET | `/authors/{id}/` | Detalji autora |
| PUT/PATCH | `/authors/{id}/` | Izmena autora |
| DELETE | `/authors/{id}/` | Brisanje autora |
| GET | `/authors/{id}/books/` | Knjige autora |
| GET | `/books/` | Lista knjiga |
| POST | `/books/` | Kreiranje knjige |
| GET | `/books/{id}/` | Detalji knjige |
| PUT/PATCH | `/books/{id}/` | Izmena knjige |
| DELETE | `/books/{id}/` | Brisanje knjige |
| POST | `/books/{id}/borrow/` | Pozajmljivanje knjige |
| GET | `/loans/` | Lista pozajmica |
| GET | `/loans/{id}/` | Detalji pozajmice |
| POST | `/loans/{id}/return/` | Vraćanje knjige |

## Pretraga, filtriranje i sortiranje

Primeri:

Pretraga po naslovu ili prezimenu autora:

`GET /api/books/?search=Andric`

Filtriranje po autoru:

`GET /api/books/?author=1`

Filtriranje po opsegu godina:

`GET /api/books/?publication_year_min=1940&publication_year_max=1950`

Sortiranje po naslovu:

`GET /api/books/?ordering=title`

Sortiranje po godini izdanja:

`GET /api/books/?ordering=publication_year`

Prikaz zakasnelih pozajmica:

`GET /api/loans/?overdue=true`

## Instalacija i pokretanje

1. Klonirati ili preuzeti projekat.
2. Kreirati i aktivirati Python virtuelno okruženje.
3. Instalirati zavisnosti:

```bash
pip install -r requirements.txt
```

4. Konfigurisati MySQL bazu podataka u `config/settings.py`.
5. Kreirati bazu podataka u MySQL-u.
6. Pokrenuti migracije:

```bash
python manage.py migrate
```

7. Pokrenuti razvojni server:

```bash
python manage.py runserver
```

API je dostupan na:

`http://127.0.0.1:8000/api/`

## Testiranje

API endpointi su testirani korišćenjem PyCharm HTTP Client-a kroz fajl `library_api.http`.

Testirane su uspešne operacije, validacije, neispravni zahtevi, ograničenja pozajmljivanja, filtriranje, pretraga i sortiranje.

## Arhitektura projekta

Projekat je organizovan po odgovornostima:

- `models/` – Django modeli.
- `serializers/` – serijalizacija i validacija podataka.
- `views/` – API ViewSet klase i endpointi.
- `services/` – poslovna logika pozajmljivanja i vraćanja knjiga.
- `filters.py` – filtriranje knjiga.
- `config/` – Django konfiguracija i URL rutiranje.

## Napomene

- API trenutno nema autentifikaciju i autorizaciju.
- Član biblioteke identifikuje se imenom i email adresom.
- Baza podataka je MySQL.
- API koristi JSON format za razmenu podataka.