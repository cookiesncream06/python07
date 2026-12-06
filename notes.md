# Python07 – Exercise 0: Creature Factory

## 1. Aufbau

Zwei Kreaturenfamilien:

- **Fire:** Flameling → Pyrodon
- **Water:** Aquabub → Torragon

| Klasse | Aufgabe |
|---|---|
| `Creature` | Abstrakte Basisklasse |
| `CreatureFactory` | Abstrakte Vorlage für Fabriken |
| `FlameFactory` | Erstellt Fire-Kreaturen |
| `AquaFactory` | Erstellt Water-Kreaturen |

**Factory Pattern:** Eine Factory erstellt Objekte. Der restliche Code muss nicht selbst wissen, wie sie erstellt werden.

## 2. Wichtige Konzepte

- **Abstrakte Klasse:** Vorlage, von der nicht direkt Objekte erstellt werden.
- **Abstrakte Methode:** Muss von konkreten Unterklassen implementiert werden. Beispiel: `attack()`.
- **Polymorphismus:** Verschiedene Klassen können dieselben Methoden unterschiedlich umsetzen.

`describe()` ist bereits in `Creature` implementiert und wird von den Kreaturen übernommen.

## 3. `super().__init__()`

```python
super().__init__("Flameling", "Fire")
```

Ruft den Konstruktor der Elternklasse `Creature` auf und übergibt Name und Typ.

Dadurch werden `self.name` und `self.creature_type` initialisiert.

## 4. Rückgabetypen und Factories

```python
def create_base(self) -> Creature:
    return Flameling()
```

- `-> Creature` ist der angegebene Rückgabetyp.
- `return Flameling()` erstellt und gibt tatsächlich ein Flameling-Objekt zurück.

Die konkreten Factories dürfen auch genauere Rückgabetypen angeben, z. B. `-> Shiftling`. Das nennt man **kovarianter Rückgabetyp**.

## 5. `__init__.py` und `__all__`

- Imports in `__init__.py` machen Klassen über das Paket verfügbar.
- `__all__` bestimmt, welche Namen bei `from ex0 import *` importiert werden.

---

# Python07 – Exercise 1: Capabilities

## 1. Was sind Capabilities?

Eigene abstrakte Klassen für zusätzliche Fähigkeiten:

- `HealCapability`: `heal()`
- `TransformCapability`: `transform()` und `revert()`

Sie erben nicht von `Creature`.

## 2. Mehrfachvererbung

```python
class Shiftling(Creature, TransformCapability):
```

Eine Klasse erbt von mehreren Elternklassen.

Shiftling bekommt dadurch die normalen Creature-Methoden und die zusätzliche Transformationsfähigkeit.

## 3. Zwei Elternklassen initialisieren

In `TransformCapability`:

```python
self.transformed = False
```

Die Kreatur startet unverwandelt.

`super().__init__()` initialisiert hier `Creature`, aber nicht automatisch `TransformCapability`.

Deshalb zusätzlich:

```python
TransformCapability.__init__(self)
```

**Merke:** `Creature` initialisiert Name und Typ, `TransformCapability` den Verwandlungszustand.

## 4. Verwandlung

- `transform()` setzt `self.transformed = True`.
- `attack()` prüft den Zustand und gibt den passenden Angriff zurück.
- `revert()` setzt `self.transformed = False`.

**Wichtig:** Nach `transform()` muss `attack()` erneut aufgerufen werden, damit der verstärkte Angriff sichtbar wird.

## 5. Factories und mypy

- `HealingCreatureFactory`: Sproutling und Bloomelle.
- `TransformCreatureFactory`: Shiftling und Morphagon.

Ein genauer Rückgabetyp wie `-> Shiftling` hilft mypy, auch die zusätzlichen Methoden `transform()` und `revert()` zu erkennen.

**Merke:** Das Objekt verändert sich nicht. Nur die Typinformation ist genauer.

---

# Python07 – Exercise 2: Abstract Strategy

## 1. Worum geht es?

Jede Kreatur bekommt eine Kampfstrategie. Dadurch können wir unterschiedliches Kampfverhalten festlegen, ohne die Kreaturen umzuschreiben.

| Strategie | Voraussetzung | Verhalten |
|---|---|---|
| `NormalStrategy` | Alle | Angreifen |
| `AggressiveStrategy` | TransformCapability | Verwandeln → Angreifen → Zurückverwandeln |
| `DefensiveStrategy` | HealCapability | Angreifen → Heilen |

## 2. `BattleStrategy`

Abstrakte Vorlage für alle Kampfstrategien:

- `is_valid(creature)`: Prüft, ob die Kreatur zur Strategie passt (`True`/`False`).
- `act(creature)`: Führt die Strategie aus.

Die konkreten Strategien müssen beide Methoden implementieren.

## 3. `isinstance()`

```python
return isinstance(creature, TransformCapability)
```

Prüft, ob das Objekt zu dieser Klasse gehört oder von ihr erbt.

So prüfen wir, ob eine Kreatur die benötigte Fähigkeit besitzt.

## 4. Eigene Exceptions

```python
class InvalidStrategy(Exception):
    pass
```

Eine eigene Fehlerklasse.

- `raise`: Löst den Fehler aus, wenn eine Strategie nicht zur Kreatur passt.
- `except InvalidStrategy as e`: Fängt genau diesen Fehler ab.
- `e`: Enthält die Fehlermeldung.
- `return`: Beendet die gesamte `battle()`-Funktion.

**Unterschied:** `break` beendet nur die Schleife, `return` die ganze Funktion.

## 5. `tournament.py` – Das Turnier

Liegt im Hauptordner und organisiert alle Kämpfe.

Jeder Gegner besteht aus einer Factory und einer Strategie:

```python
(HealingCreatureFactory(), DefensiveStrategy())
```

### Typ der `battle()`-Funktion

```python
def battle(
    opponents: list[tuple[CreatureFactory, BattleStrategy]]
) -> None:
```

- `list`: Mehrere Gegner.
- `tuple`: Jeder Gegner besteht aus zwei Elementen.
- `CreatureFactory`: Erstellt die Kreatur.
- `BattleStrategy`: Bestimmt das Kampfverhalten.
- `None`: Die Funktion gibt nichts zurück.

### Wichtige Code-Konzepte

**Tuple Unpacking (Tupel-Entpacken):**

```python
creature1, strategy1 = fighters[i]
```

Teilt die zwei Elemente eines Tupels direkt auf zwei Variablen auf. Kurzform von `fighters[i][0]` und `fighters[i][1]`.

**Verschachtelte Schleifen:**

```python
for i in range(len(fighters)):
    for j in range(i + 1, len(fighters)):
```

Lassen jeden Gegner genau einmal gegen jeden anderen kämpfen. `i + 1` verhindert Kämpfe gegen sich selbst und doppelte Kämpfe.

**Strategie ausführen:**

```python
strategy1.act(creature1)
```

Die jeweilige Kreatur kämpft mit ihrer zugeordneten Strategie.

## 6. `if __name__ == "__main__":`

Der Code darunter wird nur ausgeführt, wenn die Datei direkt gestartet wird – nicht beim Import.

## 7. F-Strings

- Normaler `print()`: Für festen Text.
- F-String: Wenn Variablen eingesetzt werden.

```python
print(f"{len(opponents)} opponents involved")
```

Hier wird die Anzahl der Gegner in den Text eingesetzt.