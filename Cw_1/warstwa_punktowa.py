import arcpy


# USTAWIENIE ŚRODOWISKA
arcpy.env.workspace = r"C:\Users\abc\OneDrive\Dokumenty\ArcGis_nowy\zadanie1\zadanie2.gdb"

warstwa_punktowa = "LUBART2020OT_OIPR_P"

#FUNKCJE DLA WARSTWY PUNKTOWEJ
def odczytywanie_wspolrzednych(warstwa):
    lista_wsp = []
    with arcpy.da.SearchCursor(warstwa_punktowa, ['SHAPE@X', 'SHAPE@Y']) as cursor:
        for row in cursor:
            lista_wsp.append([row])
        return lista_wsp

#WYWOŁANIE FUNKCJI    
print(odczytywanie_wspolrzednych(warstwa_punktowa)[:50])

print("KONIEC")