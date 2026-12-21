import os
import sqlite3
import pandas as pd



def ustvari_bazo(pot_do_baze):
    """ustvari SQLite bazo"""
    
    # ustvari povezavo na SQLite bazo (če ne obstaja, se ustvari nova)
    # dodam kar absolutno pot do baze
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    
    # kazalec oziroma orodje za izvajanje SQL ukazov
    cursor = povezava_na_bazo.cursor()
    
    # shrani vse spremembe v bazo
    povezava_na_bazo.commit() 
    # zapre povezavo na bazo
    cursor.close()
    


def ustvari_tabele(pot_do_baze):
    """v bazi ustvari tabele, ki so na začetku še prazne"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    # FOREIGN KEY poskrbi, da so podatki med dvema tabelama pravilno povezani
    # preprečuje, da bi vnesli nek podatek, ki v drugi tabeli ka tereo se navezuje sploh ne obstaja
    # npr. ne moremo imeti evidence zaposlenega, če tega zaposlenga v tabeli zaposleni sploh ni
    # npr. ne moremo imeti zaposlega v neki polovalnici, če poslovalnica ne obstaja
    # npr. ne moremo imeti prodaje izdelka, če ga sploh ni naši ponudbi, se ni prodal v obstoječi poslovalnici, nimamo prodajalca, ki bi ga prodal
    
    
    # ustvari tabelo z imenom "evidenca" z določenimi stolpci in omejitvami
    cursor.execute("""
    CREATE TABLE evidenca (
        id INTEGER PRIMARY KEY,
        id_zaposlenega INTEGER NOT NULL,
        datum TEXT NOT NULL,
        cas_prihoda TEXT NOT NULL,
        cas_odhoda TEXT NOT NULL,
        delovna_obveznost INTEGER NOT NULL CHECK (delovna_obveznost > 0),

        FOREIGN KEY (id_zaposlenega)
            REFERENCES zaposleni(id_zaposlenega)
    );
    """)
    
    
    # ustvari tabelo z imenom "izdelki" z določenimi stolpci in omejitvami
    cursor.execute("""
    CREATE TABLE izdelki (
        id INTEGER PRIMARY KEY,
        ime TEXT UNIQUE NOT NULL,
        nabavna_cena REAL NOT NULL,
        prodajna_cena REAL NOT NULL,
        drzava_porekla TEXT NOT NULL,
        dobavitelj TEXT NOT NULL,
        id_izdelka INTEGER UNIQUE NOT NULL
    );
    """)
    
    
    # ustvari tabelo z imenom "poslovalnice" z določenimi stolpci in omejitvami
    cursor.execute("""
    CREATE TABLE poslovalnice (
        id INTEGER PRIMARY KEY,
        ime TEXT UNIQUE NOT NULL,
        id_poslovalnice INTEGER UNIQUE NOT NULL,
        delovni_cas TEXT NOT NULL,
        kraj TEXT NOT NULL,
        naslov TEXT NOT NULL,
        postna_stevilka TEXT NOT NULL,
        telefon TEXT NOT NULL
    );
    """)
    
    
    # ustvari tabelo z imenom "prodaja" z določenimi stolpci in omejitvami
    cursor.execute("""
    CREATE TABLE prodaja (
        id INTEGER PRIMARY KEY,
        id_racuna INTEGER NOT NULL,
        izdelek TEXT NOT NULL,
        datum TEXT NOT NULL,
        id_prodajalca INTEGER NOT NULL,
        id_poslovalnice INTEGER NOT NULL,
        kolicina INTEGER NOT NULL CHECK (kolicina > 0),

        FOREIGN KEY (izdelek)
            REFERENCES izdelki(ime),

        FOREIGN KEY (id_prodajalca)
            REFERENCES zaposleni(id_zaposlenega),

        FOREIGN KEY (id_poslovalnice)
            REFERENCES poslovalnice(id_poslovalnice)
    );
    """)


    # ustvari tabelo z imenom "zaposleni" z določenimi stolpci in omejitvami
    cursor.execute("""
    CREATE TABLE zaposleni (
        id INTEGER PRIMARY KEY,
        ime TEXT NOT NULL,
        priimek TEXT NOT NULL,
        spol TEXT NOT NULL CHECK (spol IN ('Moški', 'Ženski')),
        delovno_mesto TEXT NOT NULL CHECK (delovno_mesto IN ('Poslovodja', 'Izmenovodja', 'Prodajalec', 'Prodajalka')),
        id_poslovalnice INTEGER NOT NULL,
        id_zaposlenega INTEGER UNIQUE NOT NULL,
        geslo INTEGER NOT NULL,
        
        FOREIGN KEY (id_poslovalnice)
            REFERENCES poslovalnice(id_poslovalnice)
    );
    """)
    
    
    povezava_na_bazo.commit()      
    povezava_na_bazo.close()     



def nalozi_podatke(pot_do_baze, glavna_mapa):
    """naloži začetne podatke v bazo"""
    
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    # branje CSV datotek, ki se nahajajo v mapi "podatki" znotraj glavne mape projekta
    evidenca = pd.read_csv(os.path.join(glavna_mapa, "podatki", "evidenca.csv"), sep=",", encoding="utf-8")
    izdelki = pd.read_csv(os.path.join(glavna_mapa, "podatki", "izdelki.csv"), sep=",", encoding="utf-8")
    poslovalnice = pd.read_csv(os.path.join(glavna_mapa, "podatki", "poslovalnice.csv"), sep=",", encoding="utf-8")
    prodaja = pd.read_csv(os.path.join(glavna_mapa, "podatki", "prodaja.csv"), sep=",", encoding="utf-8")
    zaposleni = pd.read_csv(os.path.join(glavna_mapa, "podatki", "zaposleni.csv"), sep=",", encoding="utf-8")
    
    
    # vnos podatkov v tabele
    # vrstni red je pomemben, ker so nekatere tabele povezane z drugimi tabelami preko tujih ključev (FOREIGN KEY)
    # najprej morajo biti v bazi poslovalnice, izdelki in zaposleni, šele nato lahko vstavimo evidence in prodajo
    poslovalnice.to_sql("poslovalnice", povezava_na_bazo, if_exists="append", index=False)
    izdelki.to_sql("izdelki", povezava_na_bazo, if_exists="append", index=False)
    zaposleni.to_sql("zaposleni", povezava_na_bazo, if_exists="append", index=False)
    evidenca.to_sql("evidenca", povezava_na_bazo, if_exists="append", index=False)
    prodaja.to_sql("prodaja", povezava_na_bazo, if_exists="append", index=False)
    
    
    povezava_na_bazo.commit()      
    povezava_na_bazo.close()
    
    