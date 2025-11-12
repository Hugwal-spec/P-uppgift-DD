"""P-Uppgift DD1310 - Hugo Wallin - 178 Periodiska systemet - Grafiskt gränssnitt"""

import tkinter as tk
import tkinter.simpledialog as sd
import random
from periodisk_a_nivå import *

def gui_fråga_sträng(fråga):
    """
    Funktionen visar en dialogruta där användaren får skriva in en sträng.

    Parametrar:
        fråga: texten som visas i dialogrutan.

    Returnerar användarens inmatade svar (blir None om dialogen avbryts).
    """
    return sd.askstring("Fråga", fråga)

def gui_fråga_heltal(fråga):
    """
    Funktionen visar en dialogruta där användaren får skriva in ett heltal.

    Parameter:
        fråga: texten som visas i dialogrutan.

    Returnerar användarens inmatade svar (None om dialogen avbryts).
    """
    return sd.askinteger("Fråga", fråga)


# Definerade om den här funktionen eftersom att det endast får plats en atom per kolumn nu.
def visa_atomer(atomlista,textfält):
    """
    Funktionen rensar textfältet och skriver ut en tabell med alla atomer.

    Parametrar:
        atomlista: en lista bestående av atom-objekt
        textfält: ett tkinter.Text-objekt där tabellen ska skrivas
    """
    textfält.delete("1.0", tk.END) # Rensar textfältet från rad 1 till slutet
    textfält.insert(tk.END, f'{"Atomnummer":<17}{"Beteckning":<20}{"Namn":<20}Vikt\n')
    for atom in atomlista:
        textfält.insert(tk.END, f"{atom.nummer:<17}{atom.beteckning:<20}"\
                        f"{atom.namn:<20}{atom.vikt}\n")
    textfält.see(tk.END) # Bläddrar ned till botten av textfältet

def träna_nummer(atomlista, gui_skriv):
    """
    Funktionen låter användaren träna på en slumpad atoms atomnummer.

    Parametrar:
        atomlista: en lista bestående av atom-objekt
        gui_skriv: en funktion som skrivet ut text i ett tkinter.Text-objekt.
    """
    atom = random.choice(atomlista)
    egenskap = "nummer"
    hantera_försök(atom, egenskap, skapa_fråga(atom, egenskap), 3,
                   gui_skriv, gui_fråga_sträng, gui_fråga_heltal)

def träna_beteckning(atomlista, gui_skriv):
    """
    Funktionen låter användaren träna på en slumpad atoms beteckning

    Parametrar:
        atomlista: en lista bestående av atom-objekt
        gui_skriv: en funktion som skrivet ut text i ett tkinter.Text-objekt.
    """
    atom = random.choice(atomlista)
    egenskap = "beteckning"
    hantera_försök(atom, egenskap, skapa_fråga(atom, egenskap), 3,
                   gui_skriv, gui_fråga_sträng, gui_fråga_heltal)

def träna_namn(atomlista, gui_skriv):
    """
    Funktionen låter användaren träna på en slumpad atoms namn
    Frågeställningen slumpas och kan antingen handla om beteckning, eller nummer.

    Parametrar:
        atomlista: en lista bestående av atom-objekt
        gui_skriv: en funktion som skrivet ut text i ett tkinter.Text-objekt.
    """
    atom = random.choice(atomlista)
    egenskap = "namn"
    hantera_försök(atom, egenskap, skapa_fråga(atom, egenskap), 3,
                   gui_skriv, gui_fråga_sträng, gui_fråga_heltal)

def träna_vikt(atomlista, gui_skriv):
    """
    Funktionen låter användaren träna på en slumpad atoms vikt.
    Användaren får tre alternativ i textfältet där ett är korrekt.
    De felaktiga vikterna är tagna från två andra slumpade atomer.

    Parametrar:
        atomlista: en lista bestående av atom-objekt
        gui_skriv: en funktion som skrivet ut text i ett tkinter.Text-objekt.
    """
    träna_på_vikt(atomlista, 3, 2, gui_skriv, gui_fråga_heltal) # 3 försök - 2 felaktiga alternativ

def visa_system(atomlista,textfält, gui_skriv):
    """
    Funktionen rensar textfältet och skriver ut hela periodiska systemet i en form där dess
    placeringar kan utläsas.

    Parametrar:
        atomlista: en lista bestående av atom-objekt
        textfält: ett tkinter.Text-objekt
        gui_skriv: en funktion som skrivet ut text i ett tkinter.Text-objekt.
    """
    textfält.delete("1.0", tk.END)
    hela_periodiska_systemet(atomlista, gui_skriv)

def träna_placeringar(atomlista,textfält, gui_skriv):
    """
    En funktion som låter användaren träna på att placera ut atomer i det periodiska systemet.

    Parametrar:
        atomlista: en lista bestående av atom-objekt
        textfält: ett tkinter.Text-objekt
        gui_skriv: en funktion som skrivet ut text i ett tkinter.Text-objekt.

    """
    textfält.delete("1.0", tk.END)
    träna_periodisk_placering(atomlista, gui_skriv, gui_fråga_heltal)

def skapa_menyknapp(ram, etikett, funktion):
    """
    Skapar en knapp i ett gränssnittet och placerar den i en given behållare (t.ex. en Frame).

    Parametrar:
        ram: Den frame som knappen ska placeras i.
        etikett: Texten som ska visas på knappen.
        funktion: Den funktion som ska anropas när knappen klickas.

    Returnerar referensen till den skapade knappen.
    """
    knapp = tk.Button(ram, text=etikett, command=funktion)
    # Dessa hamnar i botten eftersom att de placeras från vänster i ramen (som är i botten)
    knapp.pack(side=tk.LEFT, padx=5)
    return knapp

def huvudfunktion():
    """
    Huvudfunktionen för GUI-programmet. Har en inre hjälpfunktion som används för att skriva ut
    i textfältet. 
    """
    # Ladda atomer
    atomlista = sorted(läs_in_atomer_från_fil("avikt.txt"))

    # Huvudfönstret
    rot = tk.Tk()
    rot.title("Periodiska systemet - Träningsprogram")
    rot.geometry("1000x500")

    # Textfält för utskrifter
    textfält = tk.Text(rot, height=25, width=97) # 25 teckenrader högt, 97 tecken brett. INTE pixlar
    textfält.pack(pady=10) # Placerar textfältet i mitten av toppen av huvudfönstret (Standard för pack)
    textfält.insert("end", "Detta är ett övningsprogram för att öva på det periodiska systemet.\n\n")
    textfält.insert("end", "Var god och välj ett av alternativen nedan för att bestämma vad du"\
                    "ska få träna på :).\n\n")

    def gui_skriv(sträng, end = "\n"): # Skapades så att man kan återanvända funktionerna från
                                       # det gamla programmet utan att behöva skriva om dem.
        """                            
        Funktionen skriver ut en sträng i textfältet i GUI:t.

        Parametrar:
            sträng: texten som ska skrivas ut.
            end: avslutande tecken som läggs till efter strängen (standard = radbrytning).
        """
        textfält.insert("end", sträng + end)
        textfält.see("end")

    # Ramen för knapparna
    knapp_frame = tk.Frame(rot)
    knapp_frame.pack(side=tk.TOP, pady=10)

    # Skapar knapparna med hjälp av anonyma funktioner. Detta eftersom att (tk.button) kräver parameterlös command.
    skapa_menyknapp(knapp_frame, "Visa alla atomer", lambda: visa_atomer(atomlista, textfält))
    skapa_menyknapp(knapp_frame, "Träna atomnummer", lambda: träna_nummer(atomlista,gui_skriv))
    skapa_menyknapp(knapp_frame, "Träna beteckning", lambda: träna_beteckning(atomlista,gui_skriv))
    skapa_menyknapp(knapp_frame, "Träna namn", lambda: träna_namn(atomlista,gui_skriv))
    skapa_menyknapp(knapp_frame, "Träna vikt", lambda: träna_vikt(atomlista,gui_skriv))
    skapa_menyknapp(knapp_frame, "Visa periodiska systemet",
                    lambda: visa_system(atomlista, textfält,gui_skriv))
    skapa_menyknapp(knapp_frame, "Träna på placeringar i periodiska systemet",
                    lambda: träna_placeringar(atomlista,textfält,gui_skriv))
    skapa_menyknapp(knapp_frame, "Avsluta", rot.destroy)

    # Startar GUI:t
    rot.mainloop()

if __name__ == "__main__":
    huvudfunktion()
