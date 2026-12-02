def raggruppa_stazioni(dati):
    stazioni = {}

    for riga in dati:
        station = riga["station"]
        rainfall = riga["rainfall"]

        if station not in stazioni:
            stazioni[station] = []

        stazioni[station].append(rainfall)

    return stazioni     