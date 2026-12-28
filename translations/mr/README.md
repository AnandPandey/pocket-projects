<div align="center">

# पॉकेट प्रोजेक्ट्स

**छोटे पण पूर्ण Python प्रोग्राम: एका बैठकीत वाचा, एका आज्ञेने चालवा, एका दुपारीत बदला.**

[प्रकल्प](#-प्रकल्प) • [करून पाहा](#-एक-प्रकल्प-करून-पाहा) • [योगदान](#-योगदान-द्या) • [तपासणी](#-सर्व-काही-तपासा) • [परवाना](#-परवाना)

</div>

---

## 📖 ओळख

कोणतीही स्थापना नाही, कोणतीही तयार चौकट (framework) नाही: फक्त Python 3.10+ आणि त्याचा प्रमाणित कोशसंग्रह (standard library).

प्रत्येक प्रकल्पात कल्पना समजावून सांगणारी README, सुमारे 100 ओळींचा प्रोग्राम, चाचण्या आणि दोन सराव प्रश्न आहेत. एक प्रकल्प निवडा, त्याचा कोड वाचा, तो मोडून पाहा, दुरुस्त करा आणि वाढवा.

## 📚 प्रकल्प

| क्र. | प्रकल्प | तुम्ही कशाचा सराव कराल |
| :---: | :--- | :--- |
| 01 | [पासवर्ड तपासक](https://github.com/AnandPandey/pocket-projects/blob/main/projects/01-password-checker) | `getpass`, छोटी शुद्ध फलने (pure functions), चाचणी लेखन |
| 02 | [कामांची यादी](https://github.com/AnandPandey/pocket-projects/blob/main/projects/02-todo-cli) | `argparse` उप-आज्ञा, JSON फाइल्स, निर्गमन संकेत (exit codes) |
| 03 | [खर्च विभाजक](https://github.com/AnandPandey/pocket-projects/blob/main/projects/03-expense-splitter) | `Decimal`, पूर्णांकांत पैशांचा हिशोब, लोभी पद्धत (greedy algorithm) |
| 04 | [शब्द वारंवारता](https://github.com/AnandPandey/pocket-projects/blob/main/projects/04-word-frequency) | Unicode अक्षर वर्गवारी, `Counter`, फाइल्स आणि stdin |
| 05 | [अभ्यास कार्डे](https://github.com/AnandPandey/pocket-projects/blob/main/projects/05-flashcards) | लाइटनर पद्धत, JSON मध्ये स्थिती जतन, बाहेरून पुरवलेले आदान आणि प्रदान |
| 07 | [चक्रव्यूह सोडवक](https://github.com/AnandPandey/pocket-projects/blob/main/projects/07-maze-solver) | रुंदी-प्रथम शोध (`deque`), द्विमितीय जाळ्या, सर्वात लहान मार्ग |

## 🚀 एक प्रकल्प करून पाहा

```bash
git clone https://github.com/AnandPandey/pocket-projects.git
cd pocket-projects/projects/03-expense-splitter
python expense_splitter.py Asha:1200.50 Ravi:300 Mira:0
python -m unittest
```

## 🤝 योगदान द्या

हा उपक्रम [Winter of Code Social 2026](https://woc.codesocial.tech) मध्ये सहभागी आहे. नवशिक्यांचे स्वागत आहे. मदत करण्याचे काही चांगले मार्ग:

- **एखादा प्रकल्प दुरुस्त करा किंवा सुधारा.** `good first issue` असे लेबल लावलेल्या समस्या (issues) शोधा.
- **नवीन प्रकल्प जोडा.** [CONTRIBUTING.md](https://github.com/AnandPandey/pocket-projects/blob/main/CONTRIBUTING.md#add-a-new-project) पाहा.
- **दस्तऐवजांचे तुमच्या भाषेत भाषांतर करा.** [docs/TRANSLATING.md](https://github.com/AnandPandey/pocket-projects/blob/main/docs/TRANSLATING.md) आणि `translation` असे लेबल लावलेल्या समस्या पाहा.

सुरुवात करण्यापूर्वी [CONTRIBUTING.md](https://github.com/AnandPandey/pocket-projects/blob/main/CONTRIBUTING.md) वाचा. थोडक्यात: एखाद्या समस्येवर टिप्पणी करा, ती तुमच्याकडे सोपवली जाईपर्यंत थांबा आणि पुल रिक्वेस्ट उघडण्यापूर्वी `python scripts/check.py` चालवा.

## ✅ सर्व काही तपासा

```bash
python scripts/check.py
```

ही आज्ञा प्रत्येक प्रकल्पाच्या चाचण्या आणि CI मध्ये होणाऱ्या भांडार तपासण्या (repository checks) चालवते.

## 📄 परवाना

MIT. [LICENSE](https://github.com/AnandPandey/pocket-projects/blob/main/LICENSE) पाहा.