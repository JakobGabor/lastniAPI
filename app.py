# Lasten API

# 3 routi
# random število med x in y
# met kovanca
# met kocke
# generator gesla

from flask import Flask
import random
app = Flask(__name__)

@app.route("/randomIme")
def randIme():
    imena = [
    "Zaphod",  # Kot Zaphod Beeblebrox iz "Hitchhiker's Guide to the Galaxy"
    "Quixoticus",  # Kombinacija "Quixotic" in latinskega konca
    "Wobbletron",  # Zveni kot nekaj iz znanstvene fantastike
    "Flibbertigibbet",  # Staro angleško ime za nemirno osebo
    "Xyloquix",  # Mešanica znanstvene fantastike in glasbe
    "Nebulon",  # Po nebesnem telesu, kot "nebulas"
    "Yogibob",  # Kombinacija jogija in boba
    "Vortexia",  # Po vorteksu ali nečem vrtinčastem
    "Gobblefunk",  # Beseda, ki jo je izumil Roald Dahl
    "Zigzog",  # Ime z zvočno dinamičnostjo
    "Grumbleton",  # Zveni kot ime kraja ali lik iz pravljice
    "Jellywobble",  # Kombinacija slastne hrane in gibanja
    "Pangaroo",  # Mešanica pande in kenguruja
    "Quirkle",  # Ime, ki pomeni nenavadno ali čudno
    "Skrinkle",  # Zveni kot ime za nekaj zabavnega ali čudnega
    "Flummox",  # Beseda za zmedo ali presenečenje
    "Thumpenstein",  # Mešanica zvoka in znanstvene fantastike
    "Bamboozler",  # Nekaj, kar zmeda ali prevara
    "Whizbang",  # Eksplozivno ime z energijo
    "Zigzagoon",  # Ime, ki bi ga lahko uporabili v fantazijskem svetu
]
    return {"ime" : random.choice(imena)}

@app.route("/rndNum/<x>/<y>")
def rndNum(x, y):
    rnd = random.randint(int(x), int(y))
    return {"rnd": rnd, "x" : x, "y" : y}

@app.route("/metKovanca")
def metKovanca():
    kovanec = ["grb", "cifra"]
    return {"izbira" : random.choice(kovanec)}

@app.route("/metKocke/<d>")
def metKovanca(d):
    return {"stKocke" : random.randint(1,int(d))}

@app.route("/randomGesla")
def randGeslo():
random_gesla = [
    "Zp7&2sQ!fX9d",
    "Uu4@D8k#qRtG",
    "9wT^aFz3dVsL",
    "Xk!0mR@2vC8J",
    "L5zN$W9bPq2Y",
    "Y7uBz6W!rQtE",
    "V@2tFmP9o3Bx",
    "D5g#K8jN*1pQ",
    "Pq7V0J$XkFz6",
    "L3sZ9W@5uTpY"
]
    return {"imegeslo" : random.choice(imenageslo)}

app.run(debug = True)