import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_100km"



def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)

    X = cars[VARIABLES]
    y = cars[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    modele = LinearRegression()
    modele.fit(X_train, y_train)

    test = cars.loc[X_test.index]

    return modele, test

def read_propositions(text):
    text = text.replace(",", ".")

    try:
        valeur = float(text)
    except ValueError:
        return None

    if valeur <= 0:
        return None

    return valeur


def play_game(modele, test, nb_rounds=5):
    cars = test.sample(nb_rounds)

    score_player = 0
    score_ai = 0

    erreurs_player = []
    erreurs_ai = []
    for _, car in cars.iterrows():
            

        print("\nNouvelle voiture :")
        print("Poids :", car["weight"], "kg")
        print("Puissance :", car["horsepower"], "ch")
        print("Cylindres :", car["cylinders"])

        while True:
            saisie = input("Votre estimation (L/100 km) : ")
            proposition_player = read_propositions(saisie)

            if proposition_player is not None:
                break

            print("Valeur invalide. Réessayez.")

        proposition_ai = modele.predict(

            pd.DataFrame([car[VARIABLES]])

        )[0]


        resultat = (proposition_player, proposition_ai, car[TARGET])

        if resultat == "player":
           score_player += 1
        elif resultat == "ai":
           score_ai += 1
        else:
            print("Égalité !")

    

    erreurs_player.append(abs(proposition_player - car[TARGET]))
    erreurs_ai.append(abs(proposition_ai - car[TARGET]))