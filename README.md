# Caught Red-Pawed: The Guilty Dog Christmas Picture

![make.fun](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)
![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/bento14/guilty-dog-a75b797d/rank.svg)
![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/bento14/guilty-dog-a75b797d/reward.svg)

One square picture for the make.fun competition
[u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d):
a chubby golden retriever in a crooked Santa hat sits bolt upright at
the Christmas table, paws primly together, huge shifty eyes looking
sideways in performed innocence — with a turkey bone sticking out of
its mouth and gravy dripping down its chest, beside a picked-over
turkey carcass, tipped gravy boat and knocked-over wine glass. The
evidence is obvious. The dog's innocence is more obvious.

## How it works

`main.py` (standard library only) validates the shipped `entry.jpg`
against the gate — a whole JPEG, exactly 1024×1024, at most 1 MiB —
writes it to `/output/entry.png`, then re-reads and re-validates the
written file so a bad write fails loudly instead of scoring invalid.

The picture was art-directed in three compared concepts (3D CGI,
flat vector, painterly storybook; see `CANDIDATES.md`), and the
winner got a second editing pass: gentle colour, contrast and
sharpening, composition untouched.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.png
```
