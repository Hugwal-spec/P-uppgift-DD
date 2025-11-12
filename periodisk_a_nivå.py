"""P-Uppgift DD1310 - Hugo Wallin - 178 Periodiska systemet"""

# Skillnad från B-Nivå: Infört högre ordningens funktioner för att undvika kodupprepning vid GUI

import random
from periodiskasystemetsplaceringar import placeringar

class Atom:
    """
    En klass för att representera atomer i det periodiska systemet.
    
    Attribut:
        nummer: Atomnumret (dvs antal protoner).
        beteckning: Atombeteckningen, t.ex "I" för jod.
        namn: Atomens namn.
        vikt: Atomens vikt.
        rad: Vilken rad atomen befinner sig i.
        kolonn: Vilken kolonn atomen befinner sig i.

    Klassen används för att underlätta hanteringen av atomer vid memoreringsträning
    """
    def __init__(self, nummer, beteckning, namn, vikt):
        self.nummer = nummer
        self.beteckning = beteckning
        self.namn = namn
        self.vikt = vikt
        self.rad = placeringar[nummer][0]
        self.kolonn = placeringar[nummer][1]

    def __str__(self):
        return f"{self.namn}, {self.beteckning}, atomnummer: {self.nummer}, atomvikt: {self.vikt}"

    def kontrollera_svar(self, egenskap, svar):
        """
        Jämför användarens svar med en viss egenskap hos atomen.

        Parametrar:
            egenskap: "nummer", "beteckning", "namn", "vikt"
            svar: Användarens inmatning
        
        Returnerar True om svaret är rätt, annars False.
        """
        if egenskap == "nummer":
            return int(svar) == self.nummer

        elif egenskap == "beteckning":
            return svar.strip().lower() == self.beteckning.lower() # Python är "case-sensitive"

        elif egenskap == "namn":
            return svar.strip().lower() == self.namn.lower()

        elif egenskap == "vikt":
            return float(svar) == self.vikt

        else:
            # Om man skickar in något ogiltigt
            return False

    # lt = less than. Metoden avgör self < other
    def __lt__(self, other):
        """Definierar att jämförelsen sker på atomnummer"""
        return self.nummer < other.nummer

def läs_in_atomer_från_fil(filnamn):
    """
    Läser in atominformation från en fil formaterad på följande sätt:
    beteckning, nummer, namn, vikt.

    Parameter:
        filnamn: en fil innehållande information av atomer separerade med mellanslag.

    Returnerar en lista med atom-objekt.
    """
    atomlista = list()
    try:
        with open(filnamn, "r", encoding = "UTF-8") as öppnad_fil:
            for rad in öppnad_fil:
                if not rad.strip():
                    continue

                # Skapar en lista där varje element är allt i raden som är separerat med mellanslag.
                separerad_rad = rad.strip().split()

                # Om längden inte är 4 måste något vara fel på formateringen
                if len(separerad_rad) != 4:
                    raise ValueError("Fel format på raderna, förväntade 4 delar: beteckning, " \
                                     "nummer, namn, vikt")

                # Filen har format : beteckning, nummer, namn, vikt.
                beteckning = separerad_rad[0]
                nummer = int(separerad_rad[1])
                namn = separerad_rad[2]
                vikt = float(separerad_rad[3])

                atom = Atom(nummer, beteckning, namn, vikt)
                atomlista.append(atom)

        return atomlista

    except FileNotFoundError:
        print("Kunde inte hitta filen i mappen")
        return list()
    except ValueError:
        print("Formatet på din givna textfil är inkorrekt. " \
        "formatet ska vara: beteckning, nummer, namn, vikt, där nummer är ett heltal " \
        "och vikt ett flyttal")
        return list()

def visa_alla_atomer(atomlista):
    """
    Funktionen skriver ut alla atomer från en atomlista i tabellform i terminalen.

    Parameter
        atomlista: En lista med atomobjekt
    """
    # Rubrikerna. Formateringen gör att det fylls ut med mellanslag till den angivna teckenbredden
    print(f'{"Atomnummer":<17}{"Beteckning":<20}{"Namn":<20}{"Vikt":<12}', end="\t\t")
    print(f'{"Atomnummer":<17}{"Beteckning":<20}{"Namn":<20}{"Vikt":<12}')


    räknare = 0 # för att räkna hur många atomer vi har på en rad
    for atom in atomlista:
        print(f"{atom.nummer:<17}{atom.beteckning:<20}{atom.namn:<20}{atom.vikt:<12}", end="\t\t")
        räknare += 1

        # Detta eftersom att utskriften skulle bli hysteriskt lång utan att ha minst två atomer
        # på samma rad
        if räknare == 2:
            räknare = 0
            print("\n")

    # Gör en nyrad om vi inte hamnade jämnt med atomer för att underlätta framtida utskrifter
    if räknare != 0:
        print()

def meny():
    """
    Funktionen skriver ut menyn för programmet
    """
    print()
    print("-"*14, "MENY", "-"*14)
    print("1. Visa alla atomer")
    print("2. Träna på atomnummer")
    print("3. Träna på atombeteckningar")
    print("4. Träna på atomnamn")
    print("5. Träna på atomvikt")
    print("6. Träna på placering i det periodiska systemet")
    print("7. Visa periodiska systemets placering")
    print("8. Avsluta programmet")
    print("-"*34, "\n")

def avsluta_programmet():
    """
    Funktionen skriver ut ett snällt hejdå-meddelande och avslutar därefter programmet.
    """
    print("Tack för att du använde mitt program. Ses nästa gång!")
    exit(0)

def be_om_heltal(fråga):
    """
    Funktionen frågar om indata tills att det kommer ett heltal.
    Returnerar ett heltal.
    """
    while True:
        try:
            val = int(input(fråga))
            return val

        except ValueError:
            print("\nDu måste ange ett heltal, försök igen!\n")

def skapa_fråga(atom, egenskap):
    """
    Returnerar en sträng med en fråga baserat på vald egenskap.
    """
    if egenskap == "nummer":
        return f"Vilket atomnummer har {atom.namn}? "
    elif egenskap == "beteckning":
        return f"Vilken beteckning har {atom.namn}? "

    # Här kan man antingen få frågan med beteckning eller nummer
    elif egenskap == "namn":
        if random.choice([True, False]):
            return f"Vad heter atomen med beteckning {atom.beteckning}? "
        else:
            return f"Vad heter atomen med atomnummer {atom.nummer}? "
    else:
        return

def hantera_försök(atom, egenskap, fråga, max_försök, skrivfunktion=print,
                   frågfunktion=input, heltalsfråga=be_om_heltal):
    """
    Hanterar användarens försök att svara på en fråga.
    En högre ordningens funktion med tre funktionsparametrar
    
        Parametrar:
            atom: ett atomobjekt
            egenskap: vilken egenskap som ska hanteras
            fråga: frågan som ska ställas till användaren
            max_försök: maximala antalet försök användaren ska få
            skrivfunktion: En funktion som möjliggör utskrift
            frågfunktion: En funktion som möjligör indata
            heltalsfråga: en funktion som kräver heltalsindata
    """
    försök = 0
    while försök < max_försök:
        if egenskap == "nummer":
            svar = heltalsfråga(fråga)
            if svar is None: # Denna if-sats blir true om man trycker avbryt i Gui-fönstret
                skrivfunktion("Avbrutet.")
                skrivfunktion(f"Rätt svar är {atom.nummer}")
                return
        else:
            svar = frågfunktion(fråga)
            if svar is None:
                skrivfunktion("Avbrutet.")
                skrivfunktion("\nHär kommer informationen " \
                  "om atomen så att du kan repetera")
                skrivfunktion(str(atom)) # Detta eftersom det annars blir TypeError i guin.
                return
        if atom.kontrollera_svar(egenskap, svar):
            skrivfunktion("Rätt svar!\n")
            return
        försök += 1
        if försök < max_försök:
            skrivfunktion("Fel svar, försök igen.")
        else:
            skrivfunktion("\nTyvärr har dina försök tagit slut, här kommer informationen " \
                  "om atomen så att du kan öva")
            skrivfunktion(str(atom))

def träna(atomlista, egenskap, max_försök = 3, skrivfunktion=print,
                   frågfunktion=input, heltalsfråga=be_om_heltal):
    """
    Funktionen används för att träna på olika egenskaper hos atomer. 
    Beroende på vald egenskap ställs olika frågor till användaren. 
    Användaren får maximalt ett visst antal försök innan rätt svar visas.

    Parametrar:
        atomlista: en lista innehållande atom-objekt
        egenskap: en sträng som anger vilken egenskap som ska tränas på 
                  ("namn", "vikt", "beteckning", "nummer")
        max_försök: heltal som anger hur många försök användaren får (standardinställning = 3)
        skrivfunktion: En funktion som möjliggör utskrift
        frågfunktion: En funktion som möjligör indata
        heltalsfråga: en funktion som kräver heltalsindata
    """
    atom = random.choice(atomlista)
    fråga = skapa_fråga(atom, egenskap)
    if not fråga:
        skrivfunktion("Ogiltig egenskap")
        return
    hantera_försök(atom, egenskap, fråga, max_försök, skrivfunktion, frågfunktion, heltalsfråga)

def generera_svarsalternativ(atomlista, rätt_atom, antal_felaktiga_alternativ):
    """
    Funktionen genererar en slumpad lista med olika atomvikter

    Parametrar:
        atomlista: en lista innehållande atom-objekt
        rätt_atom: Den korrekta atomen
        antal_felaktiga_alternativ: heltal som bestämmer hur många alternativ användaren ska få

    Returnerar en lista med olika atomvikter på slumpad plats
    """
    svarsalternativ = [rätt_atom.vikt]
    felsvarslistan = list()
    for i in range(antal_felaktiga_alternativ):
        slumpmässig_atom = random.choice(atomlista)
        while slumpmässig_atom == rätt_atom or slumpmässig_atom.vikt in felsvarslistan:
            slumpmässig_atom = random.choice(atomlista)
        felsvarslistan.append(slumpmässig_atom.vikt)

    # Adderar ihop alternativen och blandar dem
    svarsalternativ += felsvarslistan
    random.shuffle(svarsalternativ)
    return svarsalternativ

def träna_på_vikt(atomlista, max_försök = 3, antal_felaktiga_alternativ = 2, skrivfunktion=print,
                  heltalsfråga=be_om_heltal):
    """
    Funktionen används för att träna på atomvikter. 
    Användaren får (i standardinställning) tre svarsalternativ, varav ett är korrekt och 
    två är felaktiga. 
    Alternativen blandas slumpmässigt och användaren får maximalt ett visst antal försök.

    Parametrar:
        atomlista: en lista innehållande atom-objekt
        max_försök: heltal som anger hur många försök användaren får (standardinställning = 3)
        antal_felaktiga_alternativ: heltal som bestämmer antalet felaktiga alternativ (standard = 2)
        skrivfunktion: En funktion som möjliggör utskrift
        frågfunktion: En funktion som möjligör indata    
    """
    atom = random.choice(atomlista)
    försök = 0
    fråga = f"Vilken vikt har {atom.namn} ({atom.beteckning})? "
    svarsalternativ = generera_svarsalternativ(atomlista, atom, antal_felaktiga_alternativ)
    skrivfunktion(fråga)
    skrivfunktion("Dina svarsalternativ är: ")

    # Pylint gav mig tips att använda enumerate
    # https://pylint.readthedocs.io/en/latest/user_guide/messages/convention/consider-using-enumerate.html
    for plats, alternativ in enumerate(svarsalternativ):
        skrivfunktion(f"{plats+1}: {alternativ}")
    while försök < max_försök:
        svar = heltalsfråga("Vilket alternativ väljer du? ")
        if svar is None: # Denna if-sats blir true om man trycker avbryt i Gui-fönstret
            skrivfunktion("Avbrutet.")
            skrivfunktion(f"Rätt svar är {atom.vikt}")
            return
        while svar not in range(1, antal_felaktiga_alternativ + 2):
            skrivfunktion(f"Du måste skriva ett tal i intervalet 1-{antal_felaktiga_alternativ+1},"\
                   " försök igen: ")
            svar = heltalsfråga("")
        if atom.kontrollera_svar("vikt", svarsalternativ[svar-1]):
            skrivfunktion("Rätt svar!\n")
            return
        else:
            försök += 1
            if försök < max_försök:
                skrivfunktion("Fel svar, försök igen.")
            else:
                skrivfunktion("\nTyvärr har dina försök tagit slut, här kommer "\
                "informationen om atomen så att du kan repetera")
                skrivfunktion(str(atom))
                return

def skapa_tomt_system():
    """
    Skapar ett tomt periodiskt system med 7 rader och 18 kolonner.
    Returnerar en lista av listor där varje listas element är None.
    """
    system = []
    for rad in range(7):
        ny_rad = []
        for kolonn in range(18): # Varje rad har 18 kolonner
            ny_rad.append(None)
        system.append(ny_rad)
    return system



def skriv_ut_system(system, lantanoider, aktinoider, skrivfunktion=print):
    """
    Skriver ut det periodiska systemet i tabellform.
    Tomma platser markeras med punkt ( . ), placerade atomer med sin beteckning.

    Parametrar:
        lantanoider: en lista av atom-objekt som representerar lantanoider
        aktinoider: en lista av atom-objekt som representerar aktinoider
        system: en lista av listor som motsvarar det periodiska systemet
        skrivfunktion: En funktion som möjliggör utskrift
    """
    skrivfunktion("\nPeriodiskt system:\n")

    # Skriv kolonnnummer
    skrivfunktion(" "*7, end="") # Förskjuter kolonnmarkeringen utåt
    for kolonn in range(1, 19):
        skrivfunktion(f"{kolonn:>3}", end=" ") # Högerjusterat så det blir 3 tecken brett
    skrivfunktion("\n" + "-" * 79)

    # Skriv huvudsystemet (rad 1–7)
    for rad in range(7):
        skrivfunktion(f"Rad {rad+1:<2} ", end=" ")
        for atom in system[rad]:
            if atom:
                skrivfunktion(f"{atom.beteckning:>3}", end=" ")
            else:
                skrivfunktion(" . ", end=" ")
        skrivfunktion("")

    skrivfunktion("\nNedanstående rader motsvarar Lantanider och aktinider.")
    skrivfunktion("\nLantanoider (rad 6): ", end="")
    for atom in lantanoider:
        skrivfunktion(f"{atom.beteckning:>3}", end=" ")
    skrivfunktion("")

    skrivfunktion("Aktinoider  (rad 7): ", end="")
    for atom in aktinoider:
        skrivfunktion(f"{atom.beteckning:>3}", end=" ")
    skrivfunktion("")

def träna_periodisk_placering(atomlista, skrivfunktion=print, heltalsfråga=be_om_heltal):
    """
    Funktionen används för att träna på atomernas placering i det periodiska systemet.
    Användaren får en slumpad atom i taget och ska ange rätt rad och kolonn.
    Programmet fortsätter tills alla atomer är placerade.

    Parametrar:
        atomlista: En lista med atom-objekt som innehåller information om alla atomer.
        skrivfunktion: En funktion som möjliggör utskrift
        heltalsfråga: en funktion som kräver heltalsindata
    """
    system = skapa_tomt_system()
    lantanoider = list()
    aktinoider = list()
    kvarvarande_atomer = atomlista.copy() # kopierar atomlistan för att undvika listmutation
    random.shuffle(kvarvarande_atomer)

    while kvarvarande_atomer:
        skriv_ut_system(system, lantanoider, aktinoider, skrivfunktion)
        atom = kvarvarande_atomer.pop() # tar bort och returnerar det sista elementet
        skrivfunktion(f"\nPlacera atomen: {atom.namn} ({atom.beteckning}) i det " \
                      "periodiska systemet")
        skrivfunktion("Skriv -1 när som helst om du vill avsluta träningen och visa " \
                      "hela periodiska systemets placering.")

        försök = 0
        while försök < 3:
            rad_svar = heltalsfråga("Ange rad (1–7): ")
            while rad_svar not in range(1,8) and rad_svar != -1:
                rad_svar = heltalsfråga("Du måste ange ett svar i intervalet (1-7): ")
            if rad_svar == -1:
                skrivfunktion("Träningen avslutas. Här är hela periodiska systemet:\n")
                hela_periodiska_systemet(atomlista, skrivfunktion)
                return
            kol_svar = heltalsfråga("Ange kolonn (0–18). Lantanoider och aktinoider " \
                                    "representeras med 0: ")
            while kol_svar not in range(0,19) and kol_svar != -1:
                kol_svar = heltalsfråga("Du måste ange ett svar i intervallet (0-18): ")
            if kol_svar == -1:
                skrivfunktion("Träningen avslutas. Här är hela periodiska systemet:\n")
                hela_periodiska_systemet(atomlista, skrivfunktion)
                return

            if rad_svar == atom.rad and kol_svar == atom.kolonn:
                skrivfunktion("Rätt svar!\n")
                lantanoider, aktinoider, system = placera_atom(atom,lantanoider,aktinoider,system)
                break
            else:
                försök += 1
                if försök < 3:
                    skrivfunktion("Fel placering, försök igen.\n")
                else:
                    skrivfunktion("Tyvärr har dina försök för den här atomen tagit slut...")
                    skrivfunktion(f"\nRätt placering är rad {atom.rad}, kolonn {atom.kolonn}")
                    lantanoider, aktinoider, system = placera_atom(atom, lantanoider, aktinoider, system)
    skrivfunktion("Grattis! Du har placerat ut alla atomer!")
    skriv_ut_system(system, lantanoider, aktinoider, skrivfunktion)

def placera_atom(atom, lantanoider, aktinoider, system):
    """
    En funktion som hanterar placeringen av nya atomer.
    Beroende på atomen placeras det in speciallistorna lantanoider och aktinoider eller systemet.
    
    Parametrar:
        atom: ett atom-objekt
        lantanoider: en lista av atom-objekt som representerar lantanoider
        aktinoider: en lista av atom-objekt som representerar aktinoider
        system: en lista av listor som motsvarar det periodiska systemet

    Returnerar de muterade listorna.
    """
    if atom.kolonn == 0:
        if atom.rad == 6:
            lantanoider.append(atom)
        elif atom.rad == 7:
            aktinoider.append(atom)
    else:
        system[atom.rad - 1][atom.kolonn - 1] = atom

    return lantanoider, aktinoider, system

def hela_periodiska_systemet(atomlista, skrivfunktion = print):
    """
    Visar hela det periodiska systemet.
    Lantanoider och aktinoider (kolonn 0) skrivs ut separat.
    """
    system = skapa_tomt_system()
    lantanoider = list()
    aktinoider = list()
    for atom in atomlista:
        placera_atom(atom, lantanoider, aktinoider, system)
    skriv_ut_system(system, lantanoider, aktinoider, skrivfunktion)




def huvud():
    """
    Huvudprogrammet
    """
    # Sorted sorterar i stigande ordning.
    # __lt__ metoden användes för att definera jämförelsen av objekt på atomnummer
    atomlista = sorted(läs_in_atomer_från_fil("avikt.txt"))

    if not atomlista: # Om något skulle gå fel vid inläsningen returneras en tom lista.
        exit(0) # Här fångas det upp så att programmet inte går vidare

    print("\nVälkommen till mitt lilla program som du kan använda för att öva på det periodiska" \
          "systemet!")
    print("Var god och välj ett av alternativen nedan för att bestämma vad du ska få träna på :)")
    while True:
        meny()
        val = be_om_heltal("Vad vill du göra? ")
        print()

        if val == 1:
            visa_alla_atomer(atomlista)
        elif val == 2:
            träna(atomlista, "nummer")
        elif val == 3:
            träna(atomlista, "beteckning")
        elif val == 4:
            träna(atomlista, "namn")
        elif val == 5:
            träna_på_vikt(atomlista)
        elif val == 6:
            träna_periodisk_placering(atomlista)
        elif val == 7:
            hela_periodiska_systemet(atomlista)
        elif val == 8:
            avsluta_programmet()
        else:
            print("\nDu måste välja ett av alternativen nedan!\n")




if __name__== "__main__":
    huvud()
