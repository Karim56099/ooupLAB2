def mymax(iterable, key=lambda x: x):
    max_x = None
    max_key = None
    for x in iterable:
        if max_x is None or key(x) > max_key:
            max_x = x
            max_key = key(x)
    return max_x



words = ["ovo", "je", "jednostavan", "primjer", "za", "testiranje"]
print("Najdulja rijec:", mymax(words, key=lambda x: len(x)))


print("Max int:", mymax([1, 3, 5, 7, 4, 6, 9, 2, 0]))
print("Max char:", mymax("Suncana strana ulice"))
print("Max string:", mymax([
    "Gle", "malu", "vocku", "poslije", "kise",
    "Puna", "je", "kapi", "pa", "ih", "njise"]))


# D.get mozemo koristiti kao slobodnu funkciju jer je to vezana metoda (bound method)
# objekta D. Kad napisemo D.get, Python vraca objekt koji pamti da pripada rjecniku D,
# pa ga mozemo pozvati kao D.get(kljuc) - sto je upravo ono sto mymax radi s key argumentom.
D = {'burek': 8, 'buhtla': 5}
print("Najskuplji:", mymax(D, key=D.get))


osobe = [("Ana", "Anic"), ("Ivan", "Zugaj"), ("Pero", "Peric"), ("Marko", "Babic")]
print("Posljednja osoba leksikografski:", mymax(osobe))
