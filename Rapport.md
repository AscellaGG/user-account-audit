## Inledning och syfte

Organisationer bör regelbundet kontrollera status på de konton som finns. Ett program som utför detta automatiskt kan flagga allt från inaktiva konton till konton om saknar MFA eller som inte följer definierade säkerhetsregler. Detta hjälper organisationen kontinuerligt övervaka läget och att kunna ta åtgärder när saker flaggas.

Detta program flaggar de användarkonton som inte följer de regler som är definierade. I detta fall så gäller det admin-konton som saknar MFA och inaktiva konton. En organisation skulle då med den informationen kunna agera utifrån den informationen utan att behöva manuellt gå igenom konto för konto. 

## Planering och lösningsdesign

Ett program ska utvecklas i Python som ska användas för att granska simulerade användarkonton. Syftet är att flagga problem och åtgärder som behöver tas för att öka säkerheten inom en organisation.

Programmet kommer att hämta data från en JSON-fil men simulerade användarkonton. Datan kommer valideras och sedan gå igenom två kontroller. Information om körningen kommer skrivas ut i konsolen, och tydligt markera vilka konton som inte passerade kontrollerna och varför.

Kontrollerna som initalt planeras är följande:

- Identifiera aktiva administratörskonton utan MFA.
- Identifiera inaktiva användarkonton.

Tester kommer implementeras för att verifiera att programmet producerar korrekta resultat baserat på förväntningar.

Programmet bör ha minst en funktion per kontroll som ska ske. All kod som återanvänds bör läggas i en egen funktion. Hämtningen av data från JSON-filen bör även det vara i en egen funktion.

Hela projektet versionshanteras med Git och GitHub. Commits sker löpande med tydliga commit-meddelanden.

AI kommer användas löpande under projektets gång, främst för att planera och kvalitetskontroller, och även debugging. AI kommer användas för att generera våra simulerade användarkonton.

## Teknisk implementation

Programmet fungerar så att den först använder funktionen read_data läser av filen users.json och sparar datan i en lista "users". Denna listan skickas sedan vidare till funktionen audit_users. Modulen är uppdelad i funktioner främst för testbarhet och läsbarhet. 

audit_users loopar igenom alla användare, och för varje användare kör den två stycken kontroller. Först skickar den användaren till funktionen check_admin_mfa, och sparar alla admins utan MFA till en lista. Sedan sker samma sak med funktionen check_inactive, och där sparar den alla konton som är inaktiva i en separat lista. Därefter skickas båda listorna, admins_without_mfa och inactive_users, till funktionen print_audit, som sköter output. 

## Säkerhetskontroller

Båda kontrollerna som körs har funktionalitet för att hantera inkorrekta datatyper. Funktionen read_data har hantering av saknad fil och om den inte lyckas läsa av JSON. audit_users fångar även alla exceptions som eventuellt kan dyka upp och skriver ut felet i konsolen.

Funktionen check_admin_mfa returnerar False om en användare är admin och saknar MFA, i alla andra fall returnerar den True. Dess syfte är att hitta alla admin-konton som inte har MFA. Funktionen flaggar även inaktiva admin-konton utan MFA.

Funktionen check_inactive returnerar True om ett konto är inaktivt, annars False. Den rapporterar vilka konton som är inaktiva. Konton som inte används på länge men ändå är markerade aktiva fångas inte upp. Önskas den funktionaliteten kan man enkelt lägga till att funktionen markerar inaktiva konton samt konton som inte använts på x antal dagar. 

## Testning och verifiering

Modulen test_main.py testar funktionerna i main.py, med egen testdata. Testerna kördes med python3 test_main.py. Alla nio tester passerade.

| Test | Vad testades? | Förväntat resultat | Faktiskt resultat | Status |
|---|---|---|---|---|
| Admin med MFA | Admin-konto med MFA aktiverat | Kontot passerar kontrollen | Funktionen returnerade `True` | Godkänd |
| Admin utan MFA | Admin-konto utan MFA | Kontot flaggas | Funktionen returnerade `False` | Godkänd |
| Vanlig användare utan MFA | Användarkonto utan MFA | Kontot flaggas inte av admin-kontrollen | Funktionen returnerade `True` | Godkänd |
| Inaktiv användare | Konto med `active: false` | Kontot identifieras som inaktivt | Funktionen returnerade `True` | Godkänd |
| Aktiv användare med gammal inloggning | Aktivt konto med 120 dagar sedan senaste inloggning | Kontot flaggas inte av kontrollen för inaktiv status | Funktionen returnerade `False` | Godkänd |
| Felaktig MFA-datatyp | `mfa_enabled` innehåller text i stället för booleskt värde | Ett `ValueError` uppstår | `ValueError` uppstod | Godkänd |
| Saknad fil | Inläsning av en fil som inte finns | Ett `FileNotFoundError` uppstår | `FileNotFoundError` uppstod | Godkänd |
| Ogiltig JSON | Inläsning av felaktigt JSON-innehåll | Ett `ValueError` uppstår | `ValueError` uppstod | Godkänd |
| Regressionstest av rapporten | Körning av båda kontrollerna på testlistan | Förväntade avvikande konton visas och ett normalt konto visas inte | Rapporten innehöll de förväntade namnen | Godkänd |

Testet visar även att ett inaktivt admin-konto utan MFA hamnar i admin-kontrollens resultat. Den nuvarande funktionen kontrollerar admin-roll och MFA, men inte om kontot är aktivt.

## AI-användning och utvecklingsprocess

Det AI-verktyg som används är OpenAI Codex.

Codex användes främst för handledning och för att generera båda datan i users.json samt testdatan i test_main.py. Jag skrev själv koden i main.py. I test_main.py skrev jag ett par tester själv, och bad sedan Codex skriva klart resterande då det kändes repetitivt. Den kod Codex genererade la alla tester i egna funktioner och la även till lite mer avancerade tester, till exempel för att validera att fel i JSON-datan fångas upp korrekt och ett regressionstest. Syftet med regressionstestet är att kolla att hela flödet ger förväntat output. 

Använder man AI för att generera tester är det viktigt att kontrollera att testerna stämmer överens med vad man vill ska ske. I detta fall genererades testerna utifrån koden och inte en kravspec, och AI kan då utgå från att saker ska fungera på ett visst sätt som inte stämmer överens med verkligheten. AI tolkar koden som ett facit i detta fall, och tar inte hänsyn till att det kan finnas felaktig logik, därför har jag själv gått igenom alla genererade tester och kontrollerat att allt stämmer enligt specifikationerna.

Codex har även används för att skriva README.md baserat på denna rapport och koden. 

## Git och versionshantering

Git har används löpande, med en remote på GitHub. 

## Reflektion och slutsats

Programmet gör två kontroller på varje användare och rapporterar resultatet av dessa kontroller. Tester för alla funktioner finns i en separat modul och alla tester passerar. Utvecklingen gick som förväntat, inga större hinder uppstod. 

Förbättringar som kan implementeras är till exempel fler kontroller och mer avancerade regler. Funktionen check_admin_mfa behöver kanske inte flagga inaktiva admin-konton som saknar MFA, och check_inactive kanske även ska flagga konton som inte använts på länge. Ytterligare kontroller kan läggas till, om användare har för höga behörigheter till exempel, men då måste man definiera hur man vet vad som räknas som för höra behörigheter. 