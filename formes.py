# formes.py
from abc import ABC, abstractmethod
import math


class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"


class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur


# ---------- Exemple d'utilisation / tests ----------
if __name__ == "__main__":
    import io
    from contextlib import redirect_stdout

    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2)
    ]

    for f in formes:
        print(f)

    # Vérifications
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        for f in formes:
            print(f)
    assert tampon.getvalue().splitlines() == [
        "Cercle – aire : 28.27",
        "Rectangle – aire : 20.00",
        "Triangle – aire : 6.00",
    ]
    assert math.isclose(formes[0].aire(), math.pi * 9)
    assert formes[1].aire() == 20 and formes[2].aire() == 6

    # Substitution : toutes sont des Forme
    assert all(isinstance(f, Forme) for f in formes)

    # Collection hétérogène : tri et somme sans connaître les types
    assert [type(f).__name__ for f in sorted(formes, key=lambda f: f.aire())] == ["Triangle", "Rectangle", "Cercle"]
    assert math.isclose(sum(f.aire() for f in formes), math.pi * 9 + 26)

    # La classe abstraite ne s'instancie pas
    try:
        Forme()
    except TypeError as e:
        print("TypeError :", e)
    else:
        raise AssertionError("TypeError attendue")

    print("Tous les tests sont passés.")