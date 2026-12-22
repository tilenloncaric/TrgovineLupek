import sqlite3


def leta(pot_do_baze):
    """poišče vsa leta zapisana v tabeli"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT DISTINCT SUBSTR(datum, -4) AS leto FROM evidenca
                ORDER BY leto
          """
    
    
    cursor.execute(sql) 
    rezultat = cursor.fetchall()

    povezava_na_bazo.close()
    return rezultat
    


def poslovalnica_uporabnika(vpisan_id_uporabnika, pot_do_baze):
    """vrne id poslovalnice, v kateri je zaposlen uporabnik"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT id_poslovalnice FROM zaposleni
              WHERE id_zaposlenega = ?
         """
    
    
    cursor.execute(sql, (vpisan_id_uporabnika,))
    rezultat = cursor.fetchone()
    
    povezava_na_bazo.close()
    
    return rezultat
  


def prodaja(poslovalnica, izbrano_leto, pot_do_baze):
    """izračuna skupno prodajo v letu, izračuna nabavne stroške prodanega blaga in dobiček iz prodaje"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT SUM(prodaja.kolicina * izdelki.prodajna_cena) AS celotna_prodaja, SUM(prodaja.kolicina * izdelki.nabavna_cena) AS stroski, SUM(prodaja.kolicina * izdelki.prodajna_cena - prodaja.kolicina * izdelki.nabavna_cena) AS dobicek FROM prodaja
                JOIN izdelki ON izdelki.ime = prodaja.izdelek
                    WHERE prodaja.id_poslovalnice = ? AND datum LIKE ?
         """
    
    
    cursor.execute(sql, (poslovalnica, izbrano_leto))
    rezultat = cursor.fetchone()
    
    povezava_na_bazo.close()         
    
    return rezultat



def top10(poslovalnica, izbrano_leto, pot_do_baze):
    """poišče 10 najboljše prodajanih izdelkov v poslovalnici"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT izdelek, SUM(kolicina) FROM prodaja
                  WHERE id_poslovalnice = ? AND datum LIKE ?
                    GROUP BY izdelek
                        ORDER BY SUM(kolicina) DESC
                         LIMIT 10
         """
    
    
    cursor.execute(sql, (poslovalnica, izbrano_leto))
    rezultat = cursor.fetchall()
    
    povezava_na_bazo.close()
    
    return rezultat



def najslabsih10(poslovalnica, izbrano_leto, pot_do_baze):
    """poišče 10 najslabše prodajanih izdelkov v poslovalnici"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT izdelek, SUM(kolicina) FROM prodaja
                WHERE id_poslovalnice = ? AND datum LIKE ?
                    GROUP BY izdelek
                        ORDER BY SUM(kolicina) ASC
                            LIMIT 10
       """
    
    
    cursor.execute(sql, (poslovalnica, izbrano_leto))
    rezultat = cursor.fetchall()
    
    povezava_na_bazo.close()
    
    return rezultat



def najboljsi_dan_prodaje(poslovalnica, izbrano_leto, pot_do_baze):
    """poišče dan v letu, ko je bila prodaja najvišja, ko je podjetje zabeližilo največ dohodkov iz prodaje"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT datum, SUM(prodaja.kolicina * izdelki.prodajna_cena) AS dnevni_prihodek FROM prodaja
                JOIN izdelki ON izdelki.ime = prodaja.izdelek
                    WHERE prodaja.id_poslovalnice = ? AND datum LIKE ?
                        GROUP BY datum
                            ORDER BY dnevni_prihodek DESC
                                LIMIT 1
            """
    
    
    cursor.execute(sql, (poslovalnica, izbrano_leto))
    rezultat = cursor.fetchone()
    
    povezava_na_bazo.close()
    
    return rezultat



def najslabsi_dan_prodaje(poslovalnica, izbrano_leto, pot_do_baze):
    """poišče dan v letu, ko je bila prodaja najnižja, ko je podjetje zabeližilo najmanj dohodkov iz prodaje"""
  
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT datum, SUM(prodaja.kolicina * izdelki.prodajna_cena) AS dnevni_prihodek FROM prodaja
                JOIN izdelki ON izdelki.ime = prodaja.izdelek
                    WHERE prodaja.id_poslovalnice = ? AND datum LIKE ?
                        GROUP BY datum
                            ORDER BY dnevni_prihodek ASC
                                LIMIT 1
            """
    
    
    cursor.execute(sql, (poslovalnica, izbrano_leto))
    rezultat = cursor.fetchone()
    
    povezava_na_bazo.close()
    
    return rezultat



def stevilo_prodaj(poslovalnica, izbrano_leto, pot_do_baze):
    """izpiše število prodaj, ki so bile izvedene v izbranem letu"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT COUNT(DISTINCT id_racuna) FROM prodaja
                WHERE id_poslovalnice = ? AND datum LIKE ?
            """
    
    
    cursor.execute(sql, (poslovalnica, izbrano_leto))
    rezultat = cursor.fetchone()
    
    povezava_na_bazo.close()
    
    return rezultat
