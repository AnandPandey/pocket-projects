> Translation of [the English version](../../README.md).

નાના અને સંપૂર્ણ Python પ્રોગ્રામ્સ, જેને તમે એક જ વખતમાં વાંચી શકો, એક જ કમાન્ડથી ચલાવી શકો અને એક બપોરમાં તેમાં ફેરફાર કરી શકો. કોઈ વધારાના ઇન્સ્ટોલેશન કે ફ્રેમવર્કની જરૂર નથી: ફક્ત Python 3.10+ અને તેની standard library પૂરતી છે.

દરેક પ્રોજેક્ટમાં એક README છે, જે પ્રોજેક્ટનો વિચાર સમજાવે છે. તેમાં લગભગ 100 લાઇનનો પ્રોગ્રામ, ટેસ્ટ્સ અને બે અભ્યાસ માટેની કસરતો છે. કોઈ એક પ્રોજેક્ટ પસંદ કરો, તેનો કોડ વાંચો, તેમાં ફેરફાર કરીને જુઓ, ભૂલો સુધારો અને તેમાં નવી સુવિધાઓ ઉમેરો.

| **#** | **પ્રોજેક્ટ** | **તમે શું શીખશો** |
|---|---|---|
| 01 | [પાસવર્ડ ચેકર](https://github.com/AnandPandey/pocket-projects/blob/main/projects/01-password-checker) | `getpass`, નાના pure functions અને testing |
| 02 | [ટુ-ડૂ લિસ્ટ](https://github.com/AnandPandey/pocket-projects/blob/main/projects/02-todo-cli) | `argparse` sub-commands, JSON files અને exit codes |
| 03 | [ખર્ચની વહેંચણી](https://github.com/AnandPandey/pocket-projects/blob/main/projects/03-expense-splitter) | `Decimal`, integer money અને greedy algorithm |
| 04 | [શબ્દોની આવર્તન ગણતરી](https://github.com/AnandPandey/pocket-projects/blob/main/projects/04-word-frequency) | Unicode character categories, `Counter`, files અને stdin |
| 05 | [ફ્લેશકાર્ડ્સ](https://github.com/AnandPandey/pocket-projects/blob/main/projects/05-flashcards) | Leitner system, JSON state, injected input અને output |
| 07 | [મેઝ સોલ્વર](https://github.com/AnandPandey/pocket-projects/blob/main/projects/07-maze-solver) | breadth-first search (`deque`), 2D grids અને shortest paths |

## એક પ્રોજેક્ટ અજમાવો

```bash
git clone https://github.com/AnandPandey/pocket-projects.git
cd pocket-projects/projects/03-expense-splitter
python expense_splitter.py Asha:1200.50 Ravi:300 Mira:0
python -m unittest
```

## યોગદાન આપો

આ પ્રોજેક્ટ [Winter of Code Social 2026](https://woc.codesocial.tech/) માં ભાગ લઈ રહ્યો છે. નવા શીખનારાઓનું સ્વાગત છે. તમે નીચેની રીતે મદદ કરી શકો છો:

- **કોઈ પ્રોજેક્ટની ભૂલ સુધારો અથવા તેમાં સુધારો કરો.** `good first issue` લેબલ ધરાવતા issues જુઓ.
- **નવો પ્રોજેક્ટ ઉમેરો.** [CONTRIBUTING.md](https://github.com/AnandPandey/pocket-projects/blob/main/CONTRIBUTING.md#add-a-new-project) જુઓ.
- **દસ્તાવેજોનું તમારી ભાષામાં ભાષાંતર કરો.** [docs/TRANSLATING.md](https://github.com/AnandPandey/pocket-projects/blob/main/docs/TRANSLATING.md) અને `translation` લેબલ ધરાવતા issues જુઓ.

શરૂઆત કરતાં પહેલાં [CONTRIBUTING.md](https://github.com/AnandPandey/pocket-projects/blob/main/CONTRIBUTING.md) વાંચો. ટૂંકમાં: કોઈ issue પર comment કરો, તે તમને assign થાય ત્યાં સુધી રાહ જુઓ અને Pull Request ખોલતાં પહેલાં `python scripts/check.py` ચલાવો.

અહીં વપરાયેલા કેટલાક શબ્દો નવા હોય તો [glossary](https://github.com/AnandPandey/pocket-projects/blob/main/docs/GLOSSARY.md) જુઓ.

## બધું તપાસો

```bash
python scripts/check.py
```

આ કમાન્ડ દરેક પ્રોજેક્ટના tests અને repository ના checks ચલાવે છે, જે CI દ્વારા પણ ચલાવવામાં આવે છે.

## લાઇસન્સ

MIT. વધુ માહિતી માટે [LICENSE](https://github.com/AnandPandey/pocket-projects/blob/main/LICENSE) જુઓ.
