def sila_hasla(haslo):
    if len(haslo) >= 12:
        return "silne"
    elif len(haslo) >= 8:
        return "srednie"
    else:
        return "slabe"

print(sila_hasla("Infotech2026"))