from abc import ABC, abstractmethod


class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif")
        self._montant = montant

    @abstractmethod
    def payer(self):
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        self._numero = numero
        self._cvv = cvv

    def payer(self):
        return f"Paiement par Carte Bancaire de {self._montant} €"


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        self._email = email
        self._token = token

    def payer(self):
        return f"Paiement PayPal confirmé : {self._montant} €"


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self):
        return f"Paiement Crypto ({self._reseau}) validé : {self._montant} €"


def traiter_paiements(liste_paiements):
    for p in liste_paiements:
        print(p.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(120, "1234 5678 9012 3456", "123"),
        CarteBancaire(80, "9876 5432 1098 7654", "456"),
        PayPal(75, "user@mail.com", "token123"),
        PayPal(50, "test@mail.com", "token456"),
        Crypto(300, "walletABC", "BTC"),
        Crypto(150, "walletXYZ", "ETH")
    ]

    traiter_paiements(paiements)
