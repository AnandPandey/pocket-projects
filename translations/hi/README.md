> Translation of [the English version](../../README.md).

# Pocket Projects

छोटे और पूरे Python प्रोग्राम, जिन्हें आप एक बार में पढ़ सकते हैं, एक ही कमांड से चला सकते हैं और एक दोपहर में उनमें बदलाव कर सकते हैं। किसी इंस्टॉलेशन या फ्रेमवर्क की ज़रूरत नहीं है: बस Python 3.10+ और इसकी मानक लाइब्रेरी।

हर प्रोजेक्ट में एक README है, जो उसके विचार को समझाती है। साथ ही लगभग 100 लाइनों का एक प्रोग्राम, टेस्ट और दो अभ्यास दिए गए हैं। कोई एक प्रोजेक्ट चुनें, उसका कोड पढ़ें, उसमें बदलाव करके देखें, गलतियाँ सुधारें और उसे आगे बढ़ाएँ।

| **#** | **प्रोजेक्ट** | **आप क्या सीखेंगे** |
| ----- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| 01 | [Password checker](https://github.com/AnandPandey/pocket-projects/blob/main/projects/01-password-checker) | `getpass`, छोटे pure functions, टेस्टिंग |
| 02 | [To-do list](https://github.com/AnandPandey/pocket-projects/blob/main/projects/02-todo-cli) | `argparse` sub-commands, JSON फाइलें, exit codes |
| 03 | [Expense splitter](https://github.com/AnandPandey/pocket-projects/blob/main/projects/03-expense-splitter) | `Decimal`, पूर्णांक में पैसों का हिसाब, Greedy Algorithm |
| 04 | [Word frequency](https://github.com/AnandPandey/pocket-projects/blob/main/projects/04-word-frequency) | Regular Expressions, `Counter`, फाइलें और stdin |
| 05 | [Flashcards](https://github.com/AnandPandey/pocket-projects/blob/main/projects/05-flashcards) | Leitner System, JSON state, input और output को नियंत्रित करना |

## एक प्रोजेक्ट आज़माएँ

```bash
git clone https://github.com/AnandPandey/pocket-projects.git
cd pocket-projects/projects/03-expense-splitter
python expense_splitter.py Asha:1200.50 Ravi:300 Mira:0
python -m unittest
```

## योगदान दें

यह प्रोजेक्ट [Winter of Code Social 2026](https://woc.codesocial.tech/) में भाग ले रहा है। शुरुआती योगदानकर्ताओं का स्वागत है। योगदान देने के कुछ अच्छे तरीके:

- **किसी प्रोजेक्ट की समस्या ठीक करें या उसमें सुधार करें।** `good first issue` लेबल वाले issues देखें।
- **एक नया प्रोजेक्ट जोड़ें।** [CONTRIBUTING.md](https://github.com/AnandPandey/pocket-projects/blob/main/CONTRIBUTING.md#add-a-new-project) देखें।
- **डॉक्यूमेंटेशन का अपनी भाषा में अनुवाद करें।** इसके लिए [docs/TRANSLATING.md](https://github.com/AnandPandey/pocket-projects/blob/main/docs/TRANSLATING.md) और `translation` लेबल वाले issues देखें।

शुरू करने से पहले [CONTRIBUTING.md](https://github.com/AnandPandey/pocket-projects/blob/main/CONTRIBUTING.md) ज़रूर पढ़ें। संक्षेप में: किसी issue पर comment करें, उसके आपको assign होने का इंतज़ार करें और Pull Request खोलने से पहले `python scripts/check.py` चलाएँ।

## सब कुछ जाँचें

```bash
python scripts/check.py
```

यह सभी प्रोजेक्ट्स के टेस्ट और वे repository checks चलाता है, जिन्हें CI भी चलाता है।

## लाइसेंस

MIT. अधिक जानकारी के लिए [LICENSE](https://github.com/AnandPandey/pocket-projects/blob/main/LICENSE) देखें।
