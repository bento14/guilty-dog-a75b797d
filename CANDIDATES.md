# Candidates v2 — Caught Red-Pawed guilty dog (a75b797d)

Why+skill: image judge reads the picture; a guilty Christmas dog must
read in one glance — expression plus ruined-dinner evidence at once.
ai-image-prompting (brief first, 5-layer prompt, specificity over
adjectives, negative constraints no text/watermark, variations,
iterate one variable, 70/30 finish in post) + illustrator (concept
before rendering, focal point readable <2s, limited palette,
thumbnail check) + eval-frameworks (rubric head-to-head sliced by
judge criterion, never aggregate-only; v2 must beat v1 visually
before submit). All three SKILL.md read fully, security-checked:
methodology only, no scripts run, no credentials requested.

Judge criteria in order (RULES.txt, fresh kit 2026-12-25): 1 dog
beside ruined Christmas dinner trying innocent (off-scene loses),
2 instant laugh without caption, 3 story at a glance, 4 expression
feigned innocence, 5 craft. Caption only if it sharpens — none used.
Gate: /output/entry.png whole PNG/JPEG, exactly 1024x1024, <=1 MiB.
Fee FREE re-verified: kit fee=null + `makefun fee show` HTTP 404
no_entry_fee. Deadline 2026-12-26T07:35:00Z (14:35 WIB), paid top 10.
v1 01a2a2ba-c0ac-756f-b20d-c8fcb942c319 dropped r1 630 -> r2 1186,
same score 546173.

## Analysis 1 — criteria/judge
Pairwise, first differing criterion decides. The laugh must come
from dog + mess together in one look, so face, guilt evidence and
ruined dinner all need to be huge and simultaneous, not discovered
by scanning props.

## Analysis 2 — v1 weakness (looked at v1 entry.jpg)
v1 was polished but busy: dog mid-frame at a cluttered table, bone
small at the mouth corner, eyes only mildly sideways, dark meaty
carcass, wine bottle/glass/cracker/gifts/tree competing, monotone
warm orange. The joke needed a scan; at thumbnail the guilt
evidence shrank. That is the collapse diagnosis.

## Analysis 3 — differentiation / concepts compared
- A 3D CGI golden, face filling upper frame, BOTH paws raised in
  surrender with cranberry-red pads (literal red-pawed), huge white
  shifty eyes, big bone in mouth, clean teal background, skeleton
  platter foreground. Scene 5, laugh 5, story 5, expression 5,
  craft 5.
- B painterly beagle pointing at a framed stuffed reindeer, bone
  behind back, red paw prints. Scene 5, laugh 5, story 5,
  expression 4, craft 4; dog smaller, red muzzle reads blood-like,
  joke needs a second look to parse the frame-up.
- C flat vector dachshund, paper crown, bib, licking nose. Scene 4
  (turkey still meaty), laugh 4, story 4, expression 4, craft 4;
  empty top third wastes frame.
Winner A: only concept where guilt evidence (red paws + bone +
eyes) and ruined dinner hit simultaneously at thumbnail size.
One-variable iteration A2: cranberry jam with whole cranberries on
pads (not blood), dewclaw bumps removed, natural dog teeth;
composition kept. A2 shipped after gentle colour/contrast/unsharp
second pass, resize none (native 1024), JPEG q90.

## Head-to-head v2 vs v1 (slice C1..C5)
v1: 5/3/4/3/4 — on scene, but laugh/expression diluted by clutter.
v2: 5/5/5/5/5 — wins at C2 (first differing criterion: red-paw
surrender + bone + huge shifty eyes land instantly), also C3/C4/C5.

## File review 1 — visual QC full size
One dog only, no people/text/logo/watermark; red cranberry paw
pads, bone, gravy drip, sideways eyes, turkey skeleton, tipped
gravy boat, peas all legible; no extra limbs, paws/eyes correct.
PASS.
## File review 2 — thumbnail 256px
Face, Santa hat, both red paws, bone and skeleton platter read
instantly at 256px. PASS.
## File review 3 — gate/program/package
entry.jpg JPEG 1024x1024, 373041 bytes (<=1 MiB). main.py stdlib
only, validates shipped + written output, atomic write; local run
and fresh-clone run verified. README 3 badges, LICENSE MIT.
