"""paiements.py : polymorphisme appliqué aux moyens de paiement."""

import sys
import unittest
from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# 1. Classe abstraite
# ---------------------------------------------------------------------------
class Paiement(ABC):
    """Interface commune à tous les moyens de paiement."""

    def __init__(self, montant: float):
        if not isinstance(montant, (int, float)) or isinstance(montant, bool):
            raise TypeError("Le montant doit être un nombre.")
        if montant <= 0:
            raise ValueError("Le montant doit être strictement positif.")
        self._montant = float(montant)  # attribut protégé

    @abstractmethod
    def payer(self) -> str:
        """Effectue le paiement et retourne une chaîne de confirmation."""


# ---------------------------------------------------------------------------
# 2. Sous-classes
# ---------------------------------------------------------------------------
class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        numero = str(numero).replace(" ", "")
        if not self._luhn_valide(numero):
            raise ValueError("Numéro de carte invalide (échec de l'algorithme de Luhn).")
        cvv = str(cvv)
        if not (cvv.isdigit() and len(cvv) in (3, 4)):
            raise ValueError("Le CVV doit contenir 3 ou 4 chiffres.")
        self._numero = numero
        self._cvv = cvv

    @staticmethod
    def _luhn_valide(numero: str) -> bool:
        """Vérification de Luhn simplifiée."""
        if not numero.isdigit() or not (13 <= len(numero) <= 19):
            return False
        total = 0
        for i, chiffre in enumerate(reversed(numero)):
            n = int(chiffre)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n
        return total % 10 == 0

    def payer(self) -> str:
        masque = "**** **** **** " + self._numero[-4:]
        return f"[Carte bancaire] Paiement de {self._montant:.2f} € effectué avec la carte {masque}."


class PayPal(Paiement):
    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Adresse e-mail invalide.")
        if not token:
            raise ValueError("Le token d'API est obligatoire.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"[PayPal] Paiement de {self._montant:.2f} € effectué depuis le compte {self._email}."


class Crypto(Paiement):
    RESEAUX_VALIDES = ("BTC", "ETH", "LTC", "SOL")

    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        if len(wallet_id) < 8:
            raise ValueError("Identifiant de portefeuille trop court.")
        reseau = reseau.upper()
        if reseau not in self.RESEAUX_VALIDES:
            raise ValueError(f"Réseau non supporté : {reseau}.")
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self) -> str:
        return (f"[Crypto] Paiement de {self._montant:.2f} € effectué via le réseau "
                f"{self._reseau} (portefeuille {self._wallet_id[:6]}...).")


# ---------------------------------------------------------------------------
# 3. Fonction utilitaire (sans isinstance : le polymorphisme fait le travail)
# ---------------------------------------------------------------------------
def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


# ---------------------------------------------------------------------------
# 4. Programme principal
# ---------------------------------------------------------------------------
def main():
    paiements = [
        CarteBancaire(120.50, "4111 1111 1111 1111", "123"),
        CarteBancaire(75.00, "5500000000000004", "4567"),
        PayPal(49.99, "alice@example.com", "tok_abc123"),
        PayPal(15.00, "bob@example.org", "tok_xyz789"),
        Crypto(300.00, "1A1zP1eP5QGefi2DMPTf", "BTC"),
        Crypto(89.90, "0x32Be343B94f860124dC4", "ETH"),
    ]
    traiter_paiements(paiements)


# ---------------------------------------------------------------------------
# 5. Tests unitaires
# ---------------------------------------------------------------------------
class TestPaiements(unittest.TestCase):
    def test_carte(self):
        msg = CarteBancaire(120.5, "4111111111111111", "123").payer()
        self.assertIn("120.50", msg)
        self.assertIn("Carte bancaire", msg)

    def test_paypal(self):
        msg = PayPal(49.99, "a@b.com", "tok").payer()
        self.assertIn("49.99", msg)
        self.assertIn("PayPal", msg)

    def test_crypto(self):
        msg = Crypto(300, "1A1zP1eP5QGefi2DMPTf", "btc").payer()
        self.assertIn("300.00", msg)
        self.assertIn("Crypto", msg)

    def test_montant_invalide(self):
        with self.assertRaises(ValueError):
            PayPal(-5, "a@b.com", "tok")

    def test_luhn_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(10, "1234567812345678", "123")

    def test_classe_abstraite(self):
        with self.assertRaises(TypeError):
            Paiement(10)

    def test_polymorphisme(self):
        liste = [CarteBancaire(10, "4111111111111111", "123"),
                 PayPal(20, "a@b.com", "tok"),
                 Crypto(30, "wallet12345", "ETH")]
        for p in liste:
            self.assertIsInstance(p.payer(), str)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        unittest.main(argv=[sys.argv[0]])
    else:
        main()