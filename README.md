# Caught Red-Pawed: The Guilty Dog Christmas Picture

![make.fun](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)
![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/bento14/guilty-dog-a75b797d/rank.svg)
![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/bento14/guilty-dog-a75b797d/reward.svg)

One square picture for the make.fun competition
[u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d](https://make.fun/c/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d):
v2, rebuilt after v1 dropped. A chubby golden retriever in a crooked
Santa hat is caught at the ruined Christmas table with both front
paws raised in surrender — paw pads smeared red with cranberry sauce,
literally red-pawed — huge shifty eyes glancing sideways in performed
innocence, a turkey bone sticking out of its guilty grin and gravy
dripping down its chin, over a picked-clean turkey skeleton and a
tipped gravy boat. The evidence is on its paws. The innocence is on
its face.

## How it works

`main.py` (standard library only) validates the shipped `entry.jpg`
against the gate — a whole JPEG, exactly 1024×1024, at most 1 MiB —
writes it to `/output/entry.png`, then re-reads and re-validates the
written file so a bad write fails loudly instead of scoring invalid.

The picture was art-directed in three compared concepts (3D CGI
red-paw surrender, painterly frame-the-reindeer beagle, flat vector
dachshund; see `CANDIDATES.md`), iterated once so the red reads as
cranberry jam, and finished with a gentle colour, contrast and
sharpening pass, composition untouched.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.png
```
