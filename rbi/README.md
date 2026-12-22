# RBI Portal CMS — razvoj v1
Razvojna grana rbi-portal-v1. Izvorni Hatamoto ostaje netaknut.

## Lokalno testiranje
Potreban Docker Compose 2.24.4+ (zbog !override).
Koristiti novi projekt i prazne volumene, ne postojeću bazu.
```sh
export RBI_DB_PASSWORD="$(openssl rand -hex 32)"
docker compose -p rbi-portal-dev -f docker-compose.yml -f docker-compose.rbi-dev.yml config --quiet
docker compose -p rbi-portal-dev -f docker-compose.yml -f docker-compose.rbi-dev.yml up -d
docker compose -p rbi-portal-dev -f docker-compose.yml -f docker-compose.rbi-dev.yml logs hatamoto
```
Sačuvati lozinku privatno za naredna pokretanja. Otvoriti http://localhost:8090 i setup adresu iz loga. Ne objavljivati setup kod. Ovo nije produkcijska konfiguracija.

## RBI News
Razvijati kao zasebnu temu: Go HTML predlošci, CSS, JS i JSON, bez izmjene jezgre. Prvo naslovnica, arhiva i članak; zatim reklamne pozicije, mobilni meni, svijetli/tamni prikaz. Testirati theme check i theme dev prije potpisivanja paketa. Privatni ključ ne smije biti u Git repozitoriju.

## Kriteriji prihvata
- Kreiranje, uređivanje i objava članka, kategorije i mediji.
- Mobilni prikaz, pristupačnost, SEO i stabilni URL-ovi.
- Backup i probni restore baze i medija.
- Test opterećenja prije produkcije.
- Provjera licence i zadržavanje upstream obavijesti.
- Produkcijski HTTPS, tajne i plan nadogradnji.
