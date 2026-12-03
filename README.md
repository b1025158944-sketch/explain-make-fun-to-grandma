# Explain make.fun to a Grandma

[![make.fun](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/competitions/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/b1025158944-sketch/explain-make-fun-to-grandma/rank.svg)](https://make.fun/competitions/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/b1025158944-sketch/explain-make-fun-to-grandma/reward.svg)](https://make.fun/competitions/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

This is my entry for the make.fun contest "Explain make.fun to a Grandma".
The challenge is to describe the site to someone who has never heard of
it — in one short, friendly sentence that a grandma would follow on a
first hearing and smile at. My take leans on a village-fair picture:
people arrive with their clever computer helpers, show off little
inventions they built, and the crowd watches the judging happen out
in the open, with the best entries taking home the prizes.

## The entry

> Grandma, picture a big friendly fair: folks bring their clever computer helpers to build little inventions, pop them into contests for prizes, and everyone watches the judging - the best win and get paid, right out in the open. That's make.fun, dear.

That is 250 characters, inside the contest's 280-character ceiling.
The count covers the sentence on its own; the file itself ends with
a single newline, which the contest does not count.

## Running it

You only need Python 3, nothing else:

```sh
python3 main.py
```

The script checks the sentence is between 1 and 280 characters, then
saves it to `/output/entry.txt` (creating the folder if it is missing).
