> ఆంగ్ల మూలానికి అనువాదం: [ఇక్కడ చూడండి](../../README.md).

# పాకెట్ ప్రాజెక్టులు

[![CI](https://github.com/AnandPandey/pocket-projects/actions/workflows/ci.yml/badge.svg)](https://github.com/AnandPandey/pocket-projects/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

చిన్నవైనా పూర్తిస్థాయిలో పనిచేసే Python ప్రోగ్రామ్‌లు. ఒక్కసారి కూర్చుని చదవొచ్చు, ఒకే కమాండ్‌తో నడపొచ్చు, ఒక మధ్యాహ్నంలో మార్చొచ్చు. ఇన్‌స్టాలేషన్‌లు, ఫ్రేమ్‌వర్క్‌లు అవసరం లేదు: Python 3.10+ మరియు దాని ప్రామాణిక లైబ్రరీ చాలు.

ప్రతి ప్రాజెక్టులో ఆలోచనను వివరించే README, సుమారు 100 లైన్ల ప్రోగ్రామ్, పరీక్షలు, రెండు అభ్యాసాలు ఉంటాయి. ఒకదాన్ని ఎంచుకోండి, కోడ్ చదవండి, దానిలో పొరపాటు చేయండి, సరిచేయండి, ఇంకా మెరుగుపరచండి.

| # | ప్రాజెక్ట్ | మీరు అభ్యసించేది |
|---|---------|-------------------|
| 01 | [పాస్‌వర్డ్ తనిఖీ](projects/01-password-checker/) | `getpass`, చిన్న స్వతంత్ర ఫంక్షన్లు, పరీక్షలు |
| 02 | [చేయాల్సిన పనుల జాబితా](projects/02-todo-cli/) | `argparse` సబ్‌కమాండ్లు, JSON ఫైళ్లు, ఎగ్జిట్ కోడ్‌లు |
| 03 | [ఖర్చుల పంచకం](projects/03-expense-splitter/) | `Decimal`, పూర్ణసంఖ్యలలో డబ్బు, లోభి అల్గారిథమ్ |
| 04 | [పదాల తరచుదనం](projects/04-word-frequency/) | యూనికోడ్ అక్షర వర్గాలు, `Counter`, ఫైళ్లు, stdin |
| 05 | [ఫ్లాష్‌కార్డులు](projects/05-flashcards/) | Leitner విధానం, JSON స్థితి, ఇన్‌పుట్ మరియు అవుట్‌పుట్‌ను అందించడం |
| 07 | [చిట్టడవి పరిష్కారి](projects/07-maze-solver/) | వెడల్పు-మొదటి శోధన (`deque`), 2D గ్రిడ్‌లు, అతి తక్కువ మార్గాలు |

## ఒకదాన్ని ప్రయత్నించండి

```bash
git clone https://github.com/AnandPandey/pocket-projects.git
cd pocket-projects/projects/03-expense-splitter
python expense_splitter.py Asha:1200.50 Ravi:300 Mira:0
python -m unittest
```

## సహకరించండి

ఈ ప్రాజెక్టు [Winter of Code Social 2026](https://woc.codesocial.tech) కార్యక్రమంలో పాల్గొంటోంది. కొత్తగా నేర్చుకుంటున్నవారికీ స్వాగతం. సహకరించడానికి కొన్ని మంచి మార్గాలు:

- **ప్రాజెక్టును సరిచేయండి లేదా మెరుగుపరచండి.** `good first issue` లేబుల్ ఉన్న సమస్యలను చూడండి.
- **కొత్త ప్రాజెక్టును జోడించండి.** [CONTRIBUTING.md](CONTRIBUTING.md#add-a-new-project) చూడండి.
- **డాక్యుమెంట్లను మీ భాషలోకి అనువదించండి.** [docs/TRANSLATING.md](docs/TRANSLATING.md) మరియు `translation` లేబుల్ ఉన్న సమస్యలను చూడండి.

ప్రారంభించే ముందు [CONTRIBUTING.md](CONTRIBUTING.md) చదవండి. సంక్షిప్తంగా: ఒక సమస్యపై వ్యాఖ్యానించండి, అది మీకు కేటాయించే వరకు వేచి ఉండండి, పుల్ రిక్వెస్ట్ తెరవడానికి ముందు `python scripts/check.py` నడపండి.

ఇక్కడ వాడిన కొన్ని పదాలు కొత్తగా అనిపిస్తున్నాయా? [పదకోశం](docs/GLOSSARY.md) చూడండి.

## అన్నింటినీ తనిఖీ చేయండి

```bash
python scripts/check.py
```

ఇది ప్రతి ప్రాజెక్టు పరీక్షలతో పాటు CI నడిపే రిపాజిటరీ తనిఖీలన్నింటినీ నిర్వహిస్తుంది.

## లైసెన్స్

MIT. [LICENSE](LICENSE) చూడండి.
