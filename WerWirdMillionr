import sys

def runde_beenden():
   print(f"""\r---------------------------------------------------------------------
Vielen Dank fürs Spielen du hast {geld} Franken Gewonnen!""")
   sys.exit()
def aufhoeren():
    global aufgeben
    aufgeben = input(
        f"\rWeiter gehts zu zur nächsten Frage, möchtest zu weiter machen oder beenden und {geld} Franken gewinnen? [y/n] ").capitalize()
def neustart():
    global neustart_antwort
    neustart_antwort = input("\rMöchtest du neustarten oder das Programm beenden? [New/End] ").capitalize()

while True:
        geld = 0
        name = input("""\rBist du bereit für die Teilnahme bei Wer wird millionär?
Wie lautet dein Spielname? """)
        name = name.replace(" ", "")
        if name == "":
            continue
        dialog1 = input(f"\rHallo {name}, ich wünsche dir viel glück bist du bereit? Los gehts! [Enter to skip] " )
        regeln  = input("""Die Regel sind ganz simpel, um die fragen zu beantworten musst du einfach den Buchstaben eingeben
Dialoge kannst du mit enter überspringen oder weitergehen, viel spass. """)
        antwort1= input("""---------------------------------------------------------------------
Die 1 Euro frage, Was ist das erste ÜK von den Informatiker Plattformentwickler?
A: 106 - Datenbanken    B: 188 - Server Dienste
C: 216 - IOT            D: 187 - Betriebssysteme
Antwort: """).capitalize()
        if antwort1 == "D":
            dialog2 = print("""---------------------------------------------------------------------
Richtig, das erste Ük ist das Modul 187 - Betriebssysteme, weiter so!""")
            geld = 1
        else:
            print("""---------------------------------------------------------------------
Haha, fast, die korrekte antwort wäre D gewesen, 187 - Betriebssysteme""")
            neustart()
            if neustart_antwort == "New":
                continue
            else:
                sys.exit()
                break
        aufhoeren()
        if aufgeben == "N":
            print(f"""---------------------------------------------------------------------
Tschüss, du hast {geld} Franken Gewonnen""")
            break
        input("Weiter gehts zu zur 10 Euro frage! ")
        antwort2 = input("""---------------------------------------------------------------------
Die 10 Euro frage, Wann kam von GTA VI der Extended Look?
A: 27. August       B: 26. Mai
C: 19. November     D: 5. Dezember
Antwort: """).capitalize()
        if antwort2 == "A":
            dialog2 = print("""---------------------------------------------------------------------
Richtig, der Extended Look kam am 27. August raus! """)
            geld = 10
        else:
            print("""---------------------------------------------------------------------
Vielleicht nächstes mal, die korrekte antwort wäre A gewesen, 27. August""")
            neustart()
            if neustart_antwort == "New":
                continue
            else:
                sys.exit()
                break
        aufhoeren()
        if aufgeben == "N":
            print(f"""---------------------------------------------------------------------
Tschüss, du hast {geld} Franken Gewonnen""")
            break
        input("Weiter gehts zu zur 100 Euro frage! ")
        antwort3 = input("""---------------------------------------------------------------------
Die 100 Euro frage, Was ist der beste Internet Anbieter?
A: Swisscom       B: Sunrise
C: Salt           D: Yallo
Antwort: """).capitalize()
        if antwort3 == "B":
            dialog2 = print("""---------------------------------------------------------------------
Richtig, Sunrise ist der Beste Anbieter! """)
            geld = 100
        else:
            print("""---------------------------------------------------------------------
Wow, ich bin enttäuscht, natürlich ist Sunrise der beste! """)
            neustart()
            if neustart_antwort == "New":
                continue
            else:
                sys.exit()
                break
        aufhoeren()
        if aufgeben == "N":
            print(f"""---------------------------------------------------------------------
Tschüss, du hast {geld} Franken Gewonnen""")
            break
        input("Weiter gehts zu zur 1000 Euro frage! ")
        antwort4 = input("""---------------------------------------------------------------------
Die 1000 Euro frage, Was ist der beste Fussball Club in Italien?
A: Inter Milan       B: AC Milan
C: Juventus Turin    D: AS Roma
Antwort: """).capitalize()
        if antwort4 == "C":
            dialog2 = print("""---------------------------------------------------------------------
Richtig, Juventus ist der beste! """)
            geld = 1000
        else:
            print("""---------------------------------------------------------------------
Falsch! Es wäre Juventus Turin gewesen! """)
            neustart()
            if neustart_antwort == "New":
                continue
            else:
                sys.exit()
                break
        aufhoeren()
        if aufgeben == "N":
            print(f"""---------------------------------------------------------------------
Tschüss, du hast {geld} Franken Gewonnen""")
            break
        input("Weiter gehts zu zur 10'000 Euro frage! ")
        antwort5 = input("""---------------------------------------------------------------------
Die 10'000 Euro frage, Welcher der folgenden Superhelden ist nicht Teil des MARVEL-
Universums??
A: Spiderman B: Daredevil
C: Batman    D: Hulk
Antwort: """).capitalize()
        if antwort5 == "C":
            dialog2 = print("""---------------------------------------------------------------------
Genau, Batman gehört nicht zum Marvel Universum! """)
            geld = 10_000
        else:
            print("""---------------------------------------------------------------------
Falsch! Batman wäre die korrekte Antwort gewesen! """)
            neustart()
            if neustart_antwort == "New":
                continue
            else:
                sys.exit()
                break
        aufhoeren()
        if aufgeben == "N":
            print(f"""---------------------------------------------------------------------
Tschüss, du hast {geld} Franken Gewonnen""")
            break
        input("Weiter gehts zu zur 100'000 Franken    frage! ")
        antwort6 = input("""---------------------------------------------------------------------
Die 100'000 Franken frage, Wie viele Herzen hat ein Tintenfisch?
A: 0 B: 1
C: 2 D: 3
Antwort: """).capitalize()
        if antwort6 == "D":
            dialog2 = print("""---------------------------------------------------------------------
Korrekt, ein Tintenfisch hat genau 3 Herzen, wie speziell! """)
            geld = 100_000
        else:
            print("""---------------------------------------------------------------------
Falsch! Ein Tintenfisch hat 3 Herzen, also D wäre richtig gewesen! """)
            neustart()
            if neustart_antwort == "New":
                continue
            else:
                sys.exit()
                break
        aufhoeren()
        if aufgeben == "N":
            print(f"""---------------------------------------------------------------------
Tschüss, du hast {geld} Franken Gewonnen""")
            break
        input("Kommen wir zu der letze Frage die eine Millionen Frage! ")
        input("Bist du bereit! Los Gehts!")
        antwort7 = input("""---------------------------------------------------------------------
Die 1'000'000 Franken frage, Welches ist das Behrümteste Werk von Wolfgang Amadeus Mozart?
A: Die Zauberflöte     B: Die Hochzeit des Figaro
C: Requiem in d-moll   D: Eine kleine Nachtmusik
Antwort: """).capitalize()
        if antwort7 == "D":
            dialog2 = print("""---------------------------------------------------------------------
Wow, das ist vollkommen Richtig Gratulation du Hast gewonnen! """)
            geld = 100_000
        else:
            print("""---------------------------------------------------------------------
Falsch, tut mir leid du hast bei der Letzen Frage verloren es wäre D gewesen, Eine kleine Nachtmusik! """)
            neustart()
            if neustart_antwort == "New":
                continue
            else:
                sys.exit()
        input(f"Gratulation {name}, du hast gewonnen, du bist der Gewinner von Wer wird Millionär [Enter to finish]")
        break
