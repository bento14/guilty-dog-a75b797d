# Candidates — Caught Red-Pawed guilty dog (a75b797d)

Skills applied (read fully, methodology only, security-checked):
ai-image-prompting (brief first, 5-layer prompt, specificity over
adjectives, negative constraints no text/watermark, iterate one
variable, 70/30 finish in post), illustrator (concept before
rendering, focal point readable <2s, limited palette, thumbnail
check), eval-frameworks (rubric head-to-head sliced by judge
criterion, never aggregate-only).

Judge criteria in order (RULES.txt): 1 on-subject scene (dog beside
ruined Christmas dinner, trying innocent; off-scene loses outright),
2 instant laugh without caption, 3 story at a glance, 4 expression
feigned innocence, 5 craft. Caption only if it sharpens the joke —
none used; the bone-in-mouth gag needs no words.

## Analysis pass 1 — criteria/gate
Gate: /output/entry.png whole PNG/JPEG, exactly 1024x1024, <=1 MiB.
Blind rounds, pairwise, top-10 paid of $2. Design target: face huge
upper half + ruined dinner huge lower foreground, evidence props
(bone, gravy, carcass ribs, toppled glass) readable at 256px.

## Analysis pass 2 — concepts compared (head-to-head by criterion)
- A 3D CGI golden retriever, Santa hat, bone in mouth, gravy drip,
  shifty sideways eyes, carcass with bare ribs foreground.
  Scene 5, laugh 5, story 5, expression 5, craft 5.
- B flat vector beagle, paw prints in gravy, turkey skeleton.
  Scene 5, laugh 3 (cute, not guilty), story 5, expression 3,
  craft 4; empty lower third weakens focal punch.
- C painterly dachshund on table, paw in cranberry bowl, pleading
  eyes, lights tangled. Scene 4 (turkey half-intact, less ruined),
  laugh 4, story 4, expression 5, craft 4; busy/dark.
Winner A on criteria 2+4, the decisive slices; B/C lose laugh first.

## Analysis pass 3 — weakness/iteration
A's risk: busy background (tree, bottle, gifts). Mitigation checked:
face + hat + bone dominate upper half, carcass dominates lower;
background stays warm/blurred and Christmas-coded, supporting story
without competing. No regeneration needed; one-variable finish only:
second editing pass (colour +6%, contrast +5%, brightness +2%,
unsharp) + resize 1600->1024 JPEG q88, composition untouched.

## File review 1 — visual QC full size
One dog only, no people/text/logo/watermark; bone, gravy drip,
sideways eyes, prim paws, carcass ribs, tipped gravy boat, fallen
wine glass, peas, cracker all present and legible. PASS.
## File review 2 — thumbnail 256px
Dog, Santa hat, bone in mouth and turkey carcass still read
instantly at 256px. PASS.
## File review 3 — gate/program
entry.jpg JPEG 1024x1024, 344978 bytes (<=1 MiB). main.py stdlib
only, validates shipped + written output, atomic write. Local run
python3 -P -s verified before push; fresh-clone cmp after push.
