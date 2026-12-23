# The picture protocol

*Copy to `docs/PICTURES.md`. Fill the slots before the first picture is taken. The method comes from practice, from one brand audit (grade E: one case), except where a citation stands beside it.*

**What the evidence says.** On one platform, listings with verified professional photographs had 8.98 percent higher occupancy (7,423 listings over 16 months; an association on one platform) (37 T7, B). That is about rooms to rent, so it is a reason to take pictures seriously, not a forecast for {PRODUCT}. The knowledge base holds no test of a shot list, a backdrop or a grey card.

## 1. Product pictures: one fixed setup

| Fixed thing | The choice | Never changed without a date written here |
|---|---|---|
| Backdrop | {THE REAL COLOUR IT WILL BE SHOWN ON}, so that no cut out is needed | |
| Light | {DAYLIGHT BALANCED LAMP, OR ONE WINDOW AT ONE HOUR}, from {SIDE} | |
| Camera or phone | {WHICH}, at {HEIGHT} and {DISTANCE}, marked on the floor | |
| First frame of every session | A grey card, so the colour can be corrected the same way each time | |

**The shot list, the same for every item.** *Adapt the six to the product; keep the order and the number once chosen.*

| No. | Shot | For something worn or carried | For food, a tool, a service or an app |
|---|---|---|---|
| 1 | In use, from the front | On a person, front | Served, held or working; the first real screen |
| 2 | In use, from the side | On a person, side | The same moment from a second angle |
| 3 | Flat | Laid flat, whole | The whole thing by itself |
| 4 | Inside or lining | The lining, the seam | Cut open, unpacked, or the back |
| 5 | A detail | Stitch, clasp, texture | The part a buyer asks about |
| 6 | In the hand, for scale | Held | Held, or beside a common object |

Compare every picture with the item itself before it is shown: colour, size and number of parts. A buyer who receives something other than the picture has a complaint, not a surprise.

## 2. Campaign pictures: plan the shots, then stop

*Eight to ten named shots, written before the day. When the list is done, the shoot is over.*

| No. | The shot, in a few words | Where it will be used | Taken |
|---|---|---|---|
| 1 | {SHOT} | {POST, PAGE, PACK} | |

* Clothes and props contrast with both the skin and the product, so that the product is what the eye finds.
* For faces in daylight, use a reflector or open shade.
* Every person in a picture has signed a consent before the picture is used (`docs/CONSENT.md`; `docs/QUESTIONS.md`, question 30).
* No borrowed character, pattern or artwork in the frame.

## 3. Pictures made by an image model

A generated picture of a product that does not exist is **concept art, not advertising.** It may help the maker decide. It is labelled “concept” wherever it is kept and is not shown to a buyer as the thing on sale. Whether and how one may ever be shown in public is a question for the lawyer (`docs/QUESTIONS.md`, question 31). Generated images that looked generated also drew fewer clicks, 0.62 against 0.79 percent (12 T1, A, observational).

## 4. When the product is itself a picture

*For photography, listings, a catalogue service or anything where the customer pays for pictures. Otherwise delete this part.*

Count how many delivered pictures are **true to the object** in both colour and detail. Write the line before the count.

1. **What true means:** laid beside the object in daylight, {A PERSON WHO DID NOT TAKE THE PICTURE} finds no wrong colour and no added, missing or changed detail. Yes or no for each picture; “nearly” is no.
2. **The floor:** the share that must be true for the work to pay, from the minutes one redo costs: {FLOOR} percent, *chosen*.
3. **The line,** from the kit’s tool: `python3 tools/lines.py go {N} {FLOOR}` and `python3 tools/lines.py stop {N} {FLOOR}`. Paste both, then fill the card (`test-card` skill).
4. **The count:** {X} of {N} true. Read it with `python3 tools/lines.py read {X} {N} --go {GO} --stop {STOP}`.

> **Example, with a chosen floor of 75 percent and 40 pictures:** go at 36 of 40 (38 ÷ 44 = 0.864; half width 0.101; 76.2 to 96.5 percent). Stop at 24 or fewer (26 ÷ 44 = 0.591; half width 0.145; 44.6 to 73.6 percent). From 25 to 35, change one thing in the setup and count 40 fresh pictures.

The line is a decision rule, not a finding. It judges the method, not the customer’s order: **every picture that is not true is redone before delivery, whatever the count.** The convention is in `knowledge/TEST_PROTOCOL.md`, 1.3.
