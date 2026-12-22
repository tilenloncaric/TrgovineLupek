# Trgovine Lupek

Seminarska naloga pri predmetu **Podatkovne baze 1**.

Aplikacija omogoča zaposlenim v podjetju trgovine Lupek vstop v osebni profil. V osebnem profilu uporabnik izbira v meniju različne možnosti. Izpišejo se mu lahko osebni podatki in podatki o poslovalnici, v kateri je zaposlen. Pregleda lahko svojo evidenco delovnega časa in račune, ki so bili izdani v njegovi poslovalnici. Če ga zanima poslovna statistika za poslovalnico, lahko pogleda tudi to. Ker gredo v podjetjih zaposleni v pokoj, dajo odpoved ali pa se na novo zaposlijo, aplikacija omogoča tudi vnos novih zaposlenih oziroma njihov izbris. Omogoča tudi spremembo podatkov zaposlenega.

## Podatkovni model

Podatkovna baza (SQLite) je sestavljena iz petih tabel.

| Tabela | Opis |
|---|---|
| `evidenca` | Hrani podatke zaposlenih o prihodih na delo in odhodih iz dela, skupaj z dnevno delovno obvezo za posamezen dan. |
| `izdelki` | Hrani imena izdelkov, njihove prodajne in nabavne cene, dobavitelje itd. |
| `poslovalncie` | Hrani podatke o poslovalnici. |
| `prodaja` | Hrani podatke o prodaji za leto 2024 in 2025. |
| `zaposleni` | Hrani osebne podatke zaposlenih. |

### ER diagram
![ER diagram](ER_diagram.png)

## Namestitev in zagon

Vsi spodnji ukazi se izvajajo iz **korena repozitorija**.

### 1. Priprava virtualnega okolja in namestitev knjižnic
```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows terminal: .venv\Scripts\activate

pip install -r farm_system/requirements.txt
```

### 2. Inicializacija baze in uvoz testnih podatkov
Bazo podatkov vedno zgradimo na novo in jo napolnimo z vzorčnimi relacijskimi podatki iz CSV datotek z zaporednim zagonom:
```bash
# Ustvari prazno bazo in tabele (nastane farm_system/farm.db)
python3 farm_system/init_db.py

# Uvozi začetno stanje iz data/*.csv datotek
python3 farm_system/load_data.py
```

### 3. Zagon spletnega vmesnika (Flask)
```bash
python3 farm_system/web.py
```
Aplikacija bo dostopna v brskalniku na naslovu: **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

### 4. Zagon tekstovnega vmesnika (CLI)
```bash
python3 farm_system/cli.py
```

---

## Pripravljeni testni računi

Za hitro testiranje različnih nivojev pravic in transakcij so v bazi že na voljo naslednji uporabniki:

| Vloga | E-poštni naslov | Geslo |
|---|---|---|
| **Kupec** | `ana.kranjc@gmail.com` | `ana123` |
| **Lastnik kmetije** | `cene@med.si` | `cene123` |
| **Administrator** | `ziva.hribar@kmet.si` | `admin123` |


## ✨ Funkcionalnosti po vlogah

* **Neregistrirani obiskovalci:** Brskanje in iskanje izdelkov po imenu, vrsti ali kmetiji, filtriranje po regijah ter vpogled v splošno statistiko tržnice.
* **Kupec:** Upravljanje interaktivne košarice (dodajanje, spreminjanje količine, odstranjevanje), oddaja naročila s potrditvijo transakcije, pregled lastne zgodovine nakupov ter možnost ocenjevanja izdelkov (1–5 zvezdic + komentar).
* **Lastnik kmetije:** Nadzorna plošča *Moja kmetija* z ločenim pregledom svojih kmetij, artiklov in prejetih naročil. Omogoča dodajanje/urejanje/brisanje lastnih kmetij ter posodabljanje cen in zalog artiklov. Lastnik lahko prejeta naročila označi kot zaključena, ko kupec izdelke prevzame.
* **Administrator:** Pregled celotnega seznama uporabnikov, spreminjanje tipov računov, brisanje računov (če niso vezani z RESTRICT omejitvijo) ter polne administrativne pravice nad vsemi kmetijami, izdelki in ocenami na tržnici.

---

## Struktura projekta

TrgovineLupek/
├── README.md               
├── ER_diagram.png           
├── .gitignore  
├── baza/
│   └── ustvari.py
├── podatki/
│   ├── evidenca.csv
│   ├── izdelki.csv
│   ├── poslovalnice.csv
│   ├── prodaja.csv
│   └── zaposleni.csv
├── sql/
│   ├── evidenca_zaposlenega.py
│   ├── podatki_zaposlenega.py
│   ├── poslovalnica_zaposlenega.py
│   ├── poslovna_statistika.py
│   ├── prijava.py
│   ├── racuni.py
│   └── sprememba_podatkov.py
├── static/
└── templates
    ├── izpis_racunov.html
    ├── moja_poslovalnica.html
    ├── napaka_v_prijavi.html
    ├── osebna_evidenca.html
    ├── osebni_podatki.html
    ├── prijava_v_portal.html
    ├── sprememba_podatkov.html
    ├── statistika.html
    └── zacetna_stran.html
