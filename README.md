# User Account Audit

Ett litet Pythonverktyg som granskar simulerade användarkonton från `users.json` och skriver avvikelser i konsolen.

Detta är ett skolprojekt för kursen Programmering och Automation för Säkerhet.

## Kontroller

- Hittar konton med rollen `admin` där MFA inte är aktiverat.
- Hittar konton som har `active` satt till `false`.

Admin-kontrollen kontrollerar inte om kontot är aktivt, så även inaktiva admin-konton utan MFA rapporteras. Konton som är markerade som aktiva men inte har loggat in på länge flaggas inte av inaktivitetskontrollen.

## Krav

- Python 3.12 eller senare
- Inga externa Pythonpaket behövs

## Starta programmet

Kör kommandot från projektmappen, där `main.py` och `users.json` finns:

```bash
python3 main.py
```

Programmet skriver två resultatgrupper i konsolen: admin-konton utan MFA och inaktiva konton. Om `users.json` saknas eller innehåller ogiltig JSON visas ett felmeddelande.

## Köra testerna

Testerna ligger i `test_main.py` och använder separat, simulerad testdata.

```bash
python3 test_main.py
```

Testerna täcker de två kontrollerna, felaktig MFA-datatyp, saknad fil, ogiltig JSON och programmets samlade rapportering.

## Projektfiler

- `main.py` – inläsning, kontroller och rapportering
- `users.json` – simulerade användarkonton som programmet granskar
- `test_main.py` – automatiserade tester
- `Rapport.md` – projektrapport
