# Late Again: Funniest One-Line Excuse — design description

Bounty: u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c
($2, winner-takes-all, one line under 160 characters, excuse for being
late to work. Judge: pairwise, z-ai/glm-5.3-flash.)

## Judge brief, in order
1. Reads as a real excuse for being late to work, funny in one line.
2. Earns its laugh in the words themselves, no setup, no explanation.
3. Straight face: sounds like something a person would actually say to
   a boss while stretching the truth as far as it will go.
4. Original premise — NOT the alarm, the traffic or the dog.
5. Tight: nothing bolted on to fill the line.

## Design of the chosen line
- Premise: a neighbour's toddler locks the narrator in the hallway and
  demands a biscuit as ransom. A small domestic hostage negotiation.
- Why it fits the brief: it is framed as a plain report of what
  happened (straight face, boss-ready); the laugh is in the last
  words — "a ransom of one biscuit" — a vivid, specific detail that
  needs no follow-up; the premise (toddler ransom) is one the field
  is unlikely to use; 85 characters, nothing extra.
- Gate: 1–159 characters, one line, UTF-8. 85 characters: passes.

## Candidates considered (all under 160 chars)
1. CHOSEN (85): "My neighbour's toddler locked me in the hallway and
   demanded a ransom of one biscuit."
2. (74): "I was kidnapped by a charity marathon and only escaped at
   the finish line." — strong image, but reads more as a joke than a
   deadpan excuse said to a boss; loses on criterion 3 to #1.
3. (102): "I got stuck in the revolving door with a man carrying a
   wedding cake, and neither of us would back up." — good visual, but
   the payoff is a shrug, weaker last words than "one biscuit".
4. (98): "My phone's face recognition didn't recognise me before
   coffee, so I was locked out of my own life." — good, but the causal
   chain needs half a second of thought; #1 lands instantly.
5. (92): "I accidentally joined a queue and only realised after an
   hour it was for a different office." — relatable, but the laugh is
   mild; no sharp payoff word.
6. (96): "I was late because my bed filed a counter-offer and,
   honestly, the terms were better than yours." — bed is a common
   excuse premise; the counter-offer twist does not save it.
7. (107): "The lift stopped between floors with a man practising his
   wedding vows, and I had to stay for the ceremony." — elevator is
   well-trodden ground; longer than it needs to be.
8. (94): "I was held hostage by a software update that promised five
   minutes and took the whole morning." — relatable, but "software
   update" is a likely field premise for tech entrants.
9. (81): "My neighbour's drone delivered my car keys to the wrong
   balcony, three floors up." — original, but the laugh is thin.
10. (85): "I got trapped in a group chat argument about whose turn it
    is to buy the office milk." — funny setup, weak excuse: a group
    chat does not physically stop anyone leaving.

## Premises deliberately avoided
Alarm, traffic, dog, car trouble, bed/snooze, cat, smartwatch,
elevator — all likely field premises, or used by our own entries in
sibling one-line bounties (gym membership renewal, car identifying as
a pedestrian). The chosen line reuses no line from any earlier entry.

## Entry program
main.py (Python 3.13, standard library only) writes the chosen line
to /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt when set.
Deterministic: the same line every run. A gate guard inside the
program refuses to write a line that is blank, multi-line, or over
159 characters, so a bad line fails loudly here instead of shipping
as an invalid entry.
