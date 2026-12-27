> [अंग्रेज़ी मूल संस्करण](../../../../projects/02-todo-cli/README.md) का अनुवाद।

# 02 · To-do सूची

> टर्मिनल में चलने वाली एक to-do सूची, जो प्रोग्राम दोबारा चलाने पर भी आपके काम याद रखती है।

## आप क्या सीखेंगे

- `argparse` (कमांड लाइन से दिए गए इनपुट पढ़ने वाला Python मॉड्यूल) और उसके sub-commands (`add`, `list`, `done`, `remove`)
- JSON को सेव करना और लोड करना
- गलत इनपुट पर क्रैश होने के बजाय exit code लौटाना

## इसे चलाएँ

```bash
python todo_cli.py add "buy milk"
python todo_cli.py add "call Asha"
python todo_cli.py done 1
python todo_cli.py list
```

```text
1. [x] buy milk
2. [ ] call Asha
```

सूची मौजूदा फ़ोल्डर में `todo.json` में सेव होती है। किसी दूसरी फ़ाइल के लिए `--file` का इस्तेमाल करें:

```bash
python todo_cli.py --file work.json add "send report"
```

## यह कैसे काम करता है

हर कमांड पहले फ़ाइल लोड करती है, मेमोरी में सूची बदलती है, उसे सेव करती है और नतीजा दिखाती है।
आउटपुट में आइटम की गिनती 1 से शुरू होती है, और वही नंबर आप `done` और `remove` को देते हैं।
गलत नंबर देने पर एक एरर दिखता है और प्रोग्राम फ़ाइल को बदले बिना code 2 के साथ बंद हो जाता है।

## इसे टेस्ट करें

```bash
python -m unittest
```

## अभ्यास

1. एक `edit NUMBER "new text"` कमांड जोड़ें।
2. सिर्फ़ अधूरे काम दिखाने के लिए `list --open` जोड़ें।
