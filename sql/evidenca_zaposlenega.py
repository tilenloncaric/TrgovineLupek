import sqlite3


def leta(pot_do_baze):
    """poišče vsa leta zapisana v tabeli"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    
    
    sql = """ SELECT DISTINCT SUBSTR(datum, -4) AS leto FROM evidenca
                ORDER BY CAST(leto AS INTEGER)
          """
    
    
    cursor.execute(sql) 
    rezultat = cursor.fetchall()

    povezava_na_bazo.close()
    
    return rezultat



def mesec(vnesen_id_zaposlenega, izbran_datum, pot_do_baze):
    """sešteje oddelane ure (v podjetju se šteje kot oddelana le polna ura, torej 8 ur 56 min, pomeni 8 oddelanih ur) zaposlenega v izbranem mesecu in letu, izračuna mesečno obvezo in mesečni manjko oziroma nadure"""

    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()
    

    sql =  """ SELECT SUM((strftime('%s', cas_odhoda) - strftime('%s', cas_prihoda)) / 60 / 60) AS sestevek, SUM(delovna_obveznost), SUM((strftime('%s', cas_odhoda) - strftime('%s', cas_prihoda)) / 60 / 60 - delovna_obveznost) AS razlika FROM evidenca
                    WHERE datum LIKE ?
                            AND 
                        id_zaposlenega = ?
            """
    
    
    cursor.execute(sql, (izbran_datum, vnesen_id_zaposlenega)) 
    rezultat = cursor.fetchone()

    povezava_na_bazo.close()         

    return rezultat
                            
            
            
def posamezen_dan(vnesen_id_zaposlenega, izbran_datum, pot_do_baze):
    """sešteje oddelane ure (v podjetju se šteje kot oddelana le polna ura, torej 8 ur 56 min, pomeni 8 oddelanih ur) zaposlenega v izbranem mesecu in letu za vsak posamezen dan, izračuna mesečno obvezo in mesečni manjko oziroma nadure"""
    
    povezava_na_bazo = sqlite3.connect(pot_do_baze)
    cursor = povezava_na_bazo.cursor()


    sql =  f""" SELECT datum, cas_prihoda, cas_odhoda, ((strftime('%s', cas_odhoda) - strftime('%s', cas_prihoda)) / 60 / 60) AS sestevek, delovna_obveznost, ((strftime('%s', cas_odhoda) - strftime('%s', cas_prihoda)) / 60 / 60 - delovna_obveznost) AS razlika FROM evidenca
                    WHERE datum LIKE ?
                            AND 
                        id_zaposlenega = ?
            """
    
    
    cursor.execute(sql, (izbran_datum, vnesen_id_zaposlenega))  
    rezultat = cursor.fetchall()

    povezava_na_bazo.close()         

    return rezultat
    
