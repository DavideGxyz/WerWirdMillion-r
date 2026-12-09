import sys
import tkinter as tk
import time
from doctest import debug_script

fenster = tk.Tk()
fenster.geometry("1000x600")
fenster.title("Wer Wird Millionär")
fenster.configure(bg="#2b2d42")

geld = 0

def weiter2():
    print("test erfolgreich")
    text1.destroy()
    w1ter.destroy()
    global frage1frage
    frage1frage= tk.Label(fenster, text="""Die 1 Euro frage:
Was ist das erste ÜK von den Informatiker Plattformentwickler?""", fg="White",bg="#2b2d42", font=("Amasis MT Pro Black", 25))
    frage1frage.place(x=50,y=60)
    global frage1A
    global frage1B
    global frage1C
    global frage1D
    frage1A = tk.Button(fenster, text="A: 106 - Datenbanken",command=frage1falschA , fg="White",bg="#2b2d42",width=70, height=8, font=("Arial", 10),)
    frage1B = tk.Button(fenster, text="B: 188 - Server Dienste",command=frage1falschB , fg="White",bg="#2b2d42",width=70, height=8, font= ("Arial", 10))
    frage1C = tk.Button(fenster, text="C: 216 - IOT ", command=frage1falschC ,fg="White",bg="#2b2d42",width=70, height=8, font= ("Arial", 10))
    frage1D = tk.Button(fenster, text="D: 187 - Betriebssysteme", command=frage1Richtig, fg="White",bg="#2b2d42",width=70, height=8 , font= ("Arial", 10))
    frage1A.place(x=0, y=280)
    frage1B.place(x=0, y=410)
    frage1C.place(x=500, y=280)
    frage1D.place(x=500, y=410)
def Benutzername():
    name = str(nameEingabe.get())
    name = name.replace(" ", "")
    global text1
    text1=tk.Label(fenster, text=f"Hallo {name}, ich wünsche dir viel glück bist du bereit? Los gehts!", fg="White",bg="#2b2d42")
    text1.place(x=350,y=20)
    global w1ter
    w1ter=tk.Button(fenster, text="fortfahren", command=weiter2, width=20, height=2, fg="White",bg="#2b2d42")
    w1ter.place(x=470,y=60)
    begrüssung.destroy()
    regeln.destroy()
    weiter1.destroy()
    namenhinweis.destroy()
    namensfeld.destroy()
def frage1Richtig():
    frage1D.config(bg="green")
    geld = 1
    geldText.config(text=f"Geld: {geld}")
    print("test antwort")
    fenster.after(3000, frage1entfernen)
def frage1falschA():
    time.sleep(1)
    frage1A.config(bg="red")
    frage1D.config(bg="green")
    fenster.after(3000, frage1entfernen)
    geldText.destroy()
def frage1falschB():
    time.sleep(1)
    frage1B.config(bg="red")
    frage1D.config(bg="green")
    fenster.after(3000, frage1entfernen)
    geldText.destroy()
def frage1falschC():
    time.sleep(1)
    frage1C.config(bg="red")
    frage1D.config(bg="green")
    fenster.after(3000, frage1entfernen)
    geldText.destroy()
def frage1entfernen():
    frage1A.destroy()
    frage1B.destroy()
    frage1C.destroy()
    frage1D.destroy()
    frage1frage.destroy()
    fenster.after(10, FragenNeustart)
    global WeiterZuFrage2
    global jaBeenden
    global neinBeenden
    WeiterZuFrage2 = tk.Label(fenster, text="Weiter Gehts zur Frage 2! Möchtest du aufhören und 1 Franken mitnehmen oder weiter machen?")
    jaBeenden = tk.Button(fenster, text="Neustarten", command=neustart, width=25, height=4, fg="White", bg="#2b2d42")
    neinBeenden = tk.Button(fenster, text="Beenden", command=fenster.destroy, width=25, height=4, fg="White",bg="#2b2d42")
def FragenNeustart():
    beenden.destroy()
    global frafNeu
    global jaNeustart
    global neinNeustart
    frafNeu = tk.Label(fenster, text="Möchtest du Neustarten", fg="White", bg="#2b2d42", font=("Bodoni MT Black", 20))
    jaNeustart = tk.Button(fenster, text="Neustarten",command=neustart , width=25, height=4, fg="White", bg="#2b2d42")
    neinNeustart = tk.Button(fenster, text="Beenden",command=fenster.destroy , width=25, height=4, fg="White", bg="#2b2d42")
    frafNeu.place(x=350, y=20)
    neinNeustart.place(x=310, y=90)
    jaNeustart.place(x=510, y=90)
def neustart():
    frafNeu.destroy()
    jaNeustart.destroy()
    neinNeustart.destroy()
    begrüssung = tk.Label(fenster, text="Herzlich Willkommen zu wer wird Millionär!", fg="White", bg="#2b2d42",font=("Bodoni MT Black", 10))
    begrüssung.place(x=360, y=10)
    regeln = tk.Label(fenster, text="""Die Regel sind ganz simpel, um die fragen zu beantworten musst du einfach den Buchstaben eingeben
    Dialoge kannst du unten rechts fortfahren oder weitergehen, viel spass.""", fg="White", bg="#2b2d42",font=("Amasis MT Pro Black", 14))
    regeln.place(x=80, y=40)
    namenhinweis = tk.Label(fenster, text="Name:", fg="White", bg="#2b2d42")
    namenhinweis.place(x=487, y=175)
    geldText = tk.Label(fenster, text=f"Geld: {geld}", fg="White", bg="#2b2d42", font=("Amasis MT Pro Black", 14))
    geldText.pack(side="bottom")
    nameEingabe = tk.StringVar()
    namensfeld = tk.Entry(fenster, textvariable=nameEingabe, fg="White", bg="#2b2d42")
    namensfeld.place(x=450, y=200)
    beenden = tk.Button(fenster, text="Beenden", command=fenster.destroy, fg="White", bg="#2b2d42")
    beenden.place(x=0, y=575)
    weiter1 = tk.Button(fenster, text="fortfahren", command=Benutzername, fg="White", bg="#2b2d42")
    weiter1.place(x=937, y=575)

begrüssung = tk.Label(fenster, text="Herzlich Willkommen zu wer wird Millionär!", fg="White",bg="#2b2d42", font=("Bodoni MT Black", 10))
begrüssung.place(x=360,y=10)

regeln= tk.Label(fenster, text="""Die Regel sind ganz simpel, um die fragen zu beantworten musst du einfach den Buchstaben eingeben
Dialoge kannst du unten rechts fortfahren oder weitergehen, viel spass.""", fg="White",bg="#2b2d42", font=("Amasis MT Pro Black", 14))
regeln.place(x=80,y=40)

namenhinweis=tk.Label(fenster,text="Name:", fg="White",bg="#2b2d42")
namenhinweis.place(x=487,y=175)

geldText= tk.Label(fenster, text=f"Geld: {geld}", fg="White",bg="#2b2d42", font=("Amasis MT Pro Black", 14))
geldText.pack(side="bottom")

nameEingabe=tk.StringVar()
namensfeld=tk.Entry(fenster, textvariable=nameEingabe, fg="White",bg="#2b2d42")
namensfeld.place(x=450,y=200)

beenden = tk.Button(fenster, text="Beenden", command=fenster.destroy, fg="White",bg="#2b2d42")
beenden.place(x = 0, y= 575)

weiter1 = tk.Button(fenster, text= "fortfahren", command=Benutzername, fg="White",bg="#2b2d42")
weiter1.place(x = 937 , y= 575)


fenster.mainloop()