from __future__ import annotations
from typing import List, Optional, Union

Valeur = Union[str, int, float]


class Noeud:
    """
    Représente un noeud d'un arbre d'expression.

    - valeur : str (opérateur ou variable) | int | float (constante)
    - enfants : liste de Noeud

    Exemple :
        >>> x = Noeud("x")
        >>> sinx = Noeud("sin", [x])
        >>> expr = Noeud("mul", [Noeud(3), sinx])
        >>> expr.vers_polonais()
        'mul(3, sin(x))'
    """

    def __init__(self, valeur: Valeur, enfants: Optional[List["Noeud"]] = None) -> None:
        if not isinstance(valeur, (str, int, float)):
            raise TypeError("valeur doit être de type str, int ou float")
        self.valeur: Valeur = valeur
        self.enfants: List[Noeud] = list(enfants) if enfants else []

    # Méthodes utilitaires
    @property
    def est_feuille(self) -> bool:
        return len(self.enfants) == 0

    def ajouter_enfant(self, enfant: "Noeud") -> None:
        if not isinstance(enfant, Noeud):
            raise TypeError("enfant doit être une instance de Noeud")
        self.enfants.append(enfant)

    # Affichages
    def vers_polonais(self) -> str:
        """
        Retourne la chaîne en notation polonaise "fonctionnelle" de type:
            op(arg1, arg2, ...)
        Pour une feuille :
            - constantes: '2', '3.14'
            - variables : 'x', 'y'
        """
        # Feuille : juste la valeur
        if self.est_feuille:
            return str(self.valeur)

        # Noeud interne : valeur doit être un opérateur/variable (str)
        if not isinstance(self.valeur, str):
            # On accepte quand même, mais on met entre parenthèses
            # Ex: 2( ... ) n'a pas de sens mathématique, on prévient.
            raise ValueError(
                "Un noeud non-feuille doit généralement porter un opérateur (str)."
            )

        args = ", ".join(enf.vers_polonais() for enf in self.enfants)
        return f"{self.valeur}({args})"

    # Confort Python
    def __str__(self) -> str:
        return self.vers_polonais()

    def __repr__(self) -> str:
        return f"Noeud(valeur={self.valeur!r}, enfants={self.enfants!r})"
    
if __name__ == "__main__":
    # mul(3, sin(x))
    x = Noeud("x")
    sinx = Noeud("sin", [x])
    expr = Noeud("mul", [Noeud(3), sinx])
    print(expr.vers_polonais())  # -> mul(3, sin(x))

    # exp(add(2, y))
    y = Noeud("y")
    expr2 = Noeud("exp", [Noeud("add", [Noeud(2), y])])
    print(expr2)  # -> exp(add(2, y))