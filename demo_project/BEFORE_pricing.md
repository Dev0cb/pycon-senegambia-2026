# `pricing.py` — État initial (avant démo)

> Ce fichier documente l'état de départ utilisé dans les slides "Live code" pour
> illustrer les problèmes. Il ne fait **pas** partie du projet final, qui
> utilise `src/pricing/__init__.py` corrigé. Les sorties ci-dessous sont les
> sorties **réelles** de ruff 0.17.6 et ty 0.0.111 (via uv 0.11.32, CPython 3.12.13)
> et du Python système 3.13.13 pour `python pricing.py`, capturées sur la machine du talk.

## Le code initial

```python
import sys
import os
from dataclasses import dataclass

@dataclass
class OrderLine:
    label: str
    unit_price: float
    quantity: int

def receipt(line, rate):
    total = line.unit_price * line.quantity * (1 - rate)
    return "Commande {}: {} unité(s), total {:.2f} EUR".format(line.label, line.quantity, total)

sys.stdout.write(receipt(OrderLine("T-shirt", 20.0, 2), "0.1"))
```

## Les 4 défauts détectés par Ruff (sortie réelle)

Commande : `ruff check --select E,F,I,B,UP --output-format concise pricing.py`

```
pricing.py:1:1: I001 [*] Import block is un-sorted or un-formatted
pricing.py:2:8: F401 [*] `os` imported but unused
pricing.py:13:12: UP032 [*] Use f-string instead of `format` call
pricing.py:13:89: E501 Line too long (96 > 88)
Found 4 errors.
[*] 3 fixable with `--fix`.
```

| # | Défaut                                        | Règle  | Correction auto ? |
| - | --------------------------------------------- | ------ | ----------------- |
| 1 | Bloc d'imports non trié (`sys` avant `os`)    | I001   | Oui (`--fix`)     |
| 2 | `import os` inutilisé                         | F401   | Oui (`--fix`)     |
| 3 | `.format()` au lieu d'une f-string            | UP032  | Oui (`--fix`)     |
| 4 | Ligne 13 : 96 caractères (> 88)               | E501   | Non — réécriture  |

`ruff format --check pricing.py` signale aussi `1 file would be reformatted`
(le formateur ajoute les 2 lignes vides PEP 8 entre définitions de haut
niveau et replie l'appel `.format()` trop long).

## Le bug de types (invisible pour Ruff — et pour ty tant que le code n'est pas annoté)

À la ligne 15, `"0.1"` est une `str` passée là où un `float` est attendu —
le code **plante à l'exécution**. `ty check` sur ce fichier répond `All checks passed!` :
`receipt(line, rate)` n'a aucune annotation, donc aucun contrat à vérifier :

```
TypeError: unsupported operand type(s) for -: 'int' and 'str'
```

Après annotation de la fonction (slide "ty : une promesse rompue"), un
second bug de type apparaît — une fonction `-> float` qui renvoie une `str`
sur le chemin d'erreur (sortie réelle de `ty check`) :

```
error[invalid-explicit-return]: Return type does not match returned value
 --> pricing.py:4:16
  |
1 | def apply_discount(price: float, rate: float) -> float:
  |                                                  ----- Expected `float` because of return type
2 |     if not 0.0 <= rate <= 1.0:
3 |         message = f"rate invalide : {rate!r}"   # une str
4 |         return message   # pas un float
  |                ^^^^^^^ expected `float`, found `str`

Found 1 diagnostic
```

Notez : ce bug **ne plante pas** — la fonction renvoie la `str` silencieusement.
La correction (lever une exception au lieu de renvoyer une valeur d'erreur)
est celle du projet final : `raise ValueError(...)`, vérifiée avec
`ty check` → `All checks passed!`.
