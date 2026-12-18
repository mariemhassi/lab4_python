# animaux.py

class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


def faire_parler(animal):
    print(animal.parler())


# ---------- Exemple d'utilisation / tests ----------
if __name__ == "__main__":
    import io
    from contextlib import redirect_stdout

    animaux = [Chien(), Chat(), Chien()]
    for a in animaux:
        faire_parler(a)

    # Vérifications : on capture ce qui est affiché
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        for a in animaux:
            faire_parler(a)
    assert tampon.getvalue().splitlines() == ["Ouaf !", "Miaou !", "Ouaf !"]

    # Polymorphisme : même appel, résultat propre à chaque classe
    assert [a.parler() for a in animaux] == ["Ouaf !", "Miaou !", "Ouaf !"]
    assert all(isinstance(a, Animal) for a in animaux)

    # La classe de base impose de redéfinir parler()
    try:
        Animal().parler()
    except NotImplementedError as e:
        print("NotImplementedError :", e)
    else:
        raise AssertionError("NotImplementedError attendue")

    print("Tous les tests sont passés.")