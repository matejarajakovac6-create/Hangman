
import os
import random
import time
"""
Die Aufgabenstellung findet sich im ReadMe. Viel Spaß!
"""

#---------Starte hier mit dem Code-------------

def wortLaden():
    leeren_funktion()
    ratewort = ''
    with open('wörter_datenbank', 'r') as file:
        lines = file.readlines()
        random_line = random.choice(lines)
        wort = random_line.split()
        ratewort = random.choice(wort)
        länge_wort = len(ratewort) #Die Länge des Wortes, also eine Zahl!
        return (ratewort, länge_wort)   

def baueSpielfeld(länge_wort):   
    spielfeld = [] #Eine Liste, die unser Spielfeld darstellt

    for i in range(länge_wort):
        spielfeld.append('_')
    return (spielfeld)

def leeren_funktion():
    try:
        os.system('clear')
    except:
        os.system('cls')

def hang_man_spiel(ratewort): #todo
    anzahl_falscher_versuche = 0
    sonderzeichen = '!"#$%&\'()*+,-./:;<=>?@[\]^_`{|}~ '
    zahlen = '1234567890'
    falsche_eingabe = 'Falscher Buchstabe :('


    while True:
            #print(spielfeld[0])
        for feld in spielfeld:
            print(feld, end=' ')

        print('\n'*2)
        if '_' not in spielfeld:
            print ('Glüchwunsch Sie haben gewonnen!')
            print ()
            return
        print ('Falsche Versuche (max. 6):  ', end='')
        print (anzahl_falscher_versuche)
        print ()
        wort_eingabe = input('Bitte raten Sie die Buchstaben hier:').lower()
        wort_eingabe_länge = len(wort_eingabe)

        if wort_eingabe_länge > 1 or wort_eingabe in sonderzeichen or wort_eingabe in zahlen:
            leeren_funktion()
            print ('HINWEIS: Sie können nicht mehr als ein Zeichen/Sonderzeichen/Leerzeichen/Zahl eingeben.')
        elif wort_eingabe in ratewort:
            leeren_funktion()
            index = ratewort.index(wort_eingabe)
            spielfeld[index] = wort_eingabe
            ratewort = ratewort[:index] + ratewort[index].replace(wort_eingabe, '_') + ratewort[index+1:]
        elif anzahl_falscher_versuche > 4:
            leeren_funktion()
            print ('GAME OVER!')
            return()
        else:
            leeren_funktion()
            print (falsche_eingabe)
            anzahl_falscher_versuche = anzahl_falscher_versuche +1

if __name__ == '__main__':
    while True:
        print("Python Terminal-Hangman")
        print('\n'*2)
        print ('Willkommen zu dem Hangman Spiel!')
        print ('Viel Spaß!')
        time.sleep(1.5)
        ratewort, länge_wort = wortLaden()
        spielfeld = baueSpielfeld(länge_wort)
        hang_man_spiel(ratewort)
        while True:
            nochmal_spielen = input('Nochmal spielen? j/n:').lower()
            if nochmal_spielen == 'j':
                break
            elif nochmal_spielen == 'n':
                exit()
            else:
                print ('HINWEIS: Es können nur die zwei vorgegebenen Buchstaben eingegeben werden.')
            