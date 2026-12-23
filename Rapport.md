## Inledning och syfte

Organisationer bör regelbundet kontrollera status på de konton som finns. Ett program som utför detta automatiskt kan flagga allt från inaktiva konton till konton om saknar MFA eller som inte följer definierade säkerhetsregler. Detta hjälper organisationen kontinuerligt övervaka läget och att kunna ta åtgärder när saker flaggas.

## Planering och lösningsdesign

Ett program ska utvecklas i Python som ska användas för att granska simulerade användarkonton. Syftet är att flagga problem och åtgärder som behöver tas för att öka säkerheten inom en organisation.

Programmet kommer att hämta data från en JSON-fil men simulerade användarkonton. Datan kommer valideras och sedan gå igenom fyra kontroller. Information om körningen kommer skrivas ut i konsolen, och tydligt markera vilka konton som inte passerade kontrollerna och varför.

Kontrollerna som initalt planeras är följande:

- Identifiera aktiva administratörskonton utan MFA.
- Identifiera inaktiva användarkonton.
- Identifiera konton med förhöjda behörigheter.
- Identifiera konton som inte följer definierade säkerhetsregler.

Tester kommer implementeras för att verifiera att programmet producerar korrekta resultat baserat på förväntningar.

Programmet bör ha minst en funktion per kontroll som ska ske. All kod som återanvänds bör läggas i en egen funktion. Hämtningen av data från JSON-filen bör även det vara i en egen funktion.

Hela projektet versionshanteras med Git och GitHub. Commits sker löpande med tydliga commit-meddelanden.

AI kommer användas löpande under projektets gång, främst för att planera och kvalitetskontroller, och även debugging. AI kommer användas för att generera våra simulerade användarkonton.

## Teknisk implementation

## Säkerhetskontroller

## Testning och verifiering

## AI-användning och utvecklingsprocess

## Git och versionshantering

## Reflektion och slutsats
