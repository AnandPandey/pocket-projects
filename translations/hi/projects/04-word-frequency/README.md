> [अंग्रेज़ी संस्करण](../../../../projects/04-word-frequency/README.md) का अनुवाद।

# 04 · शब्दों की गिनती

> किसी टेक्स्ट फ़ाइल के शब्द गिनें और सबसे ज़्यादा बार आने वाले शब्द दिखाएँ।

## आप क्या सीखेंगे

- शब्द पहचानने के लिए Unicode की character categories का इस्तेमाल
- `collections.Counter`
- एक ही कोड से फ़ाइल या स्टैंडर्ड इनपुट पढ़ना

## इसे चलाएँ

```bash
python word_frequency.py notes.txt
python word_frequency.py notes.txt --top 5 --min-length 4
echo "the cat and the hat" | python word_frequency.py
```

```text
the  2
and  1
cat  1
hat  1
```

आम शब्दों (जिन्हें stop words कहते हैं) को छोड़ने के लिए, उन्हें एक फ़ाइल में लिखें, हर पंक्ति में एक शब्द, और वह फ़ाइल
`--ignore` के साथ दें। अंग्रेज़ी के बड़े और छोटे अक्षरों से कोई फ़र्क नहीं पड़ता, और खाली पंक्तियाँ छोड़ दी जाती हैं। अगर `stop.txt`
में `the` और `and` हों:

```bash
echo "the cat and the hat" | python word_frequency.py --ignore stop.txt
```

```text
cat  1
hat  1
```

अगर कोई फ़ाइल UTF-8 के बजाय किसी दूसरी एन्कोडिंग में है (जैसे Latin-1), तो `--encoding` दें:

```bash
python word_frequency.py latin.txt --encoding latin-1
```

`--encoding` सिर्फ़ फ़ाइल पढ़ते समय काम करता है (डिफ़ॉल्ट: `utf-8`); स्टैंडर्ड इनपुट पर इसका कोई असर नहीं होता।

## यह कैसे काम करता है

शब्द किसी अक्षर से शुरू होता है। Combining mark ऐसा निशान है जो किसी अक्षर के साथ जुड़कर उसे बदलता है,
जैसे हिंदी में मात्रा। काउंटर इन निशानों को शब्द के साथ ही रखता है, इसलिए आप
अपनी ignore फ़ाइल में `का` जैसे शब्द भी लिख सकते हैं।

```bash
echo "हिंदी भाषा हिंदी" | python word_frequency.py
```

```text
हिंदी  2
भाषा   1
```

सीधा apostrophe शब्द के अंदर अक्षरों को जोड़ सकता है (`don't`)। घुमावदार apostrophe (`’`), चाहे शब्द के अंदर हो या `--ignore` फ़ाइल में, उसे भी सीधा apostrophe ही माना जाता है। नंबर, underscore
और बाकी punctuation शब्दों को अलग करते हैं। काउंटर शब्दों को छोटे अक्षरों (lower case) में बदल देता है।
`top` शब्दों को गिनती के हिसाब से लगाता है। जिन शब्दों की गिनती बराबर हो, उन्हें alphabet के क्रम में रखता है।

## इसे टेस्ट करें

```bash
python -m unittest
```

## अभ्यास

1. हर गिनती के आगे `#` कैरेक्टर की एक आसान bar प्रिंट करें।
