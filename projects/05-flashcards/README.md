# 05 · Flashcards

> A flashcard trainer in the terminal that shows hard cards more often than easy ones.

## What you will learn

- The Leitner system: five boxes, each shown half as often as the one before
- Saving state between runs in a JSON file, keyed by question text
- Passing input and output functions in, so tests need no terminal

## Run it

```bash
python flashcards.py
```

```text
Session 1: 8 of 8 cards due.
Q: What is the capital of France?
Your answer: Paris
Correct. Card moves to box 2.
Q: What is the capital of Japan?
Your answer: Tokyo
Correct. Card moves to box 2.
Q: Which planet is known as the Red Planet?
Your answer: Mars
Correct. Card moves to box 2.
Q: What is the chemical symbol for water?
Your answer: H2O
Correct. Card moves to box 2.
Q: How many sides does a hexagon have?
Your answer: 6
Correct. Card moves to box 2.
Q: Who wrote the play Romeo and Juliet?
Your answer: Shakespeare
Not quite. The answer is William Shakespeare. Card goes back to box 1.
Q: What is 15 percent of 200?
Your answer: 30
Correct. Card moves to box 2.
Q: Which ocean is the largest?
Your answer: Atlantic
Not quite. The answer is Pacific. Card goes back to box 1.
Done: 6 of 8 correct.
```

Answers are compared ignoring case and surrounding spaces. Progress is saved in
`progress.json` in the current folder. To use your own cards, copy `deck.example.json`
to `deck.json`, edit the questions, and run:

```bash
python flashcards.py --deck deck.json
```

A deck is a JSON list of `{"question": "...", "answer": "..."}`. Use `--progress` to
keep progress for a deck in another file.

To see how many cards are in each box without starting a session, pass `--boxes`:

```bash
python flashcards.py --boxes
```

```text
Box 1: 2 cards
Box 2: 6 cards
Box 3: 0 cards
Box 4: 0 cards
Box 5: 0 cards
```

## How it works

Every run is one session, and the session number is kept in the progress file, so no
real dates are involved. A card in box 1 is due every session, box 2 every 2nd session,
box 3 every 4th, box 4 every 8th and box 5 every 16th. A right answer moves a card up
one box, never past box 5; a wrong answer sends it back to box 1.

Progress is keyed by question text. A new question starts in box 1, and a question you
remove from the deck is dropped from progress on the next run, so editing a question
starts that card again. A missing or broken deck file, or a broken progress file, prints
an error and exits with code 2 without changing anything.

## Test it

```bash
python -m unittest
```

## Exercises

1. Add a `--reset` option that deletes saved progress for the deck (or resets every card
   back to box 1 and session 0) after asking for confirmation.
2. Shuffle the due cards before asking, with a seed taken from the session number so a
   session still behaves the same way every time it is tested.
