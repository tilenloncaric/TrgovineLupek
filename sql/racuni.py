import sqlite3


def leta(pot_do_baze):
    """poišče vsa leta zapisana v tabeli"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT DISTINCT SUBSTR(datum, -4) AS leto FROM prodaja
                ORDER BY leto
          """
    
    
    cursor.execute(sql) 
    rezultat = cursor.fetchall()

    povezava_na_bazo.close()
    


def stevilke_racunov(izbran_mesec, izbrano_leto, vnesen_id_zaposlenega, pot_do_baze):
    """vrne vse številke računov, ki so bili izdani za izbran mesec in leto"""
    
    datum_niz = f'%{izbran_mesec}.{izbrano_leto}'
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT DISTINCT prodaja.id_racuna FROM prodaja
                JOIN zaposleni ON prodaja.id_poslovalnice = zaposleni.id_poslovalnice
                    WHERE datum LIKE ? 
                        AND
                    prodaja.id_poslovalnice = (SELECT id_poslovalnice FROM zaposleni
                                                    WHERE id_zaposlenega = ?)
          """
    
    
    cursor.execute(sql, (datum_niz, vnesen_id_zaposlenega)) 
    rezultat = cursor.fetchall()

    povezava_na_bazo.close()
    
    

def poslovalnica(stevilka_racuna, pot_do_baze):
      """vrne poslovalnico, v kateri je bil izdan račun"""
      
      povezava_na_bazo = sqlite3.connect(pot_do_baze)
      cursor = povezava_na_bazo.cursor()
      
      
      sql = """ SELECT poslovalnice.ime FROM poslovalnice
                    JOIN prodaja ON poslovalnice.id_poslovalnice = prodaja.id_poslovalnice
                        WHERE prodaja.id_racuna = ?
                            GROUP BY poslovalnice.ime
            """
    
    
      cursor.execute(sql, (stevilka_racuna,))  
      rezultat = cursor.fetchone()

      povezava_na_bazo.close()       

      return rezultat



def skupni_sestevek_prodaje(stevilka_racuna, pot_do_baze):
      """vrne seštevek prodaje za izbran račun"""
      
      povezava_na_bazo = sqlite3.connect(pot_do_baze)
      cursor = povezava_na_bazo.cursor()


      sql = """ SELECT SUM(prodaja.kolicina * izdelki.prodajna_cena) FROM prodaja
                  JOIN izdelki ON prodaja.izdelek = izdelki.ime
                   WHERE prodaja.id_racuna = ?
            """
    
    
      cursor.execute(sql, (stevilka_racuna,)) 
      rezultat = cursor.fetchone()

      povezava_na_bazo.close()         

      return rezultat



def prodani_izdelki(stevilka_racuna, pot_do_baze):
      """vrne seznam prodanih izdelkov, prodano količino in vmesno ceno posameznega izdelka za izbran račun"""

      povezava_na_bazo = sqlite3.connect(pot_do_baze)
      cursor = povezava_na_bazo.cursor()


      sql = """ SELECT prodaja.izdelek, prodaja.kolicina, izdelki.prodajna_cena, prodaja.kolicina * izdelki.prodajna_cena FROM prodaja
                  JOIN izdelki ON prodaja.izdelek = izdelki.ime
                   WHERE prodaja.id_racuna = ?
            """
      
                   
      cursor.execute(sql, (stevilka_racuna,))  
      rezultat = cursor.fetchall()

      povezava_na_bazo.close()         

      return rezultat
      


def blagajnik(stevilka_racuna, pot_do_baze):
      """vrne ime blagajnika, ki je izdal račun"""
    
      povezava_na_bazo = sqlite3.connect(pot_do_baze)
      cursor = povezava_na_bazo.cursor()
      
      
      sql = """ SELECT zaposleni.ime, zaposleni.priimek FROM zaposleni
                  JOIN prodaja ON prodaja.id_prodajalca = zaposleni.id_zaposlenega
                   WHERE prodaja.id_racuna = ?
                    GROUP BY zaposleni.ime
            """
      
      cursor.execute(sql, (stevilka_racuna,))  
      rezultat = cursor.fetchone()
      
      povezava_na_bazo.close()         
      
      return rezultat

    
    
def datum_izdaje(stevilka_racuna, pot_do_baze):
      '''vrne datum izdaje računa'''
      
      povezava_na_bazo = sqlite3.connect(pot_do_baze)
      cursor = povezava_na_bazo.cursor()


      sql =  """ SELECT datum FROM prodaja
                  WHERE id_racuna = ?
                   GROUP BY datum
             """


      cursor.execute(sql, (stevilka_racuna,))  
      rezultat = cursor.fetchone()

      povezava_na_bazo.close()         

      return rezultat
      
      
      
def podatki_poslovalnice(stevilka_racuna, pot_do_baze):
      '''vrne podatke o poslovalnici, v kateri je bil izdan račun'''
      
      povezava_na_bazo = sqlite3.connect(pot_do_baze)
      cursor = povezava_na_bazo.cursor()


      sql =  """ SELECT poslovalnice.ime, poslovalnice.delovni_cas, poslovalnice.postna_stevilka, poslovalnice.kraj, poslovalnice.naslov, poslovalnice.telefon FROM poslovalnice
                  JOIN prodaja ON poslovalnice.id_poslovalnice = prodaja.id_poslovalnice
                   WHERE prodaja.id_racuna = ?
                    GROUP BY poslovalnice.ime
             """
      
      
      cursor.execute(sql, (stevilka_racuna,))  
      rezultat = cursor.fetchone()

      povezava_na_bazo.close()         

      return rezultat
