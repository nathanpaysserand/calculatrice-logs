import logging

logging.basicConfig(
    filename="calculatrice.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Programme démarré")


def addition(a, b):
    return a + b

logging.info("Calcul addition")

def division(a, b):
    if b == 0:
        return None
    return a / b

logging.info("Calcul division")

x = float(input("Premier nombre : "))
y = float(input("Second nombre : "))

resultat_addition = addition(x, y)
logging.info("Résultat de l'addition : %s", resultat_addition)

resultat_division = division(x, y)
if resultat_division is not None:
    logging.info("Résultat de la division : %s", resultat_division)
else:
    logging.error("Division impossible")

logging.info("Programme terminé")