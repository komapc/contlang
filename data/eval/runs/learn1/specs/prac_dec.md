# min-co: how a word is written

A word is `ROOTS | FORM`.

- ROOTS: 1 to 3 roots. The first is the head: what kind of thing, action or quality it is. Each next root narrows everything before it.
- FORM: the part of speech, then optional marks.
  - Parts of speech: `o` noun, `i` verb, `a` adjective, `e` adverb.
  - Example: `PLACE LIVE | o` = a place where one lives = house.

A root may carry a value on its axis, `ROOT(=v)`, with v from -5 to +5.
Every axis works the same way: -5 is the opposite pole, 0 the middle, +5 the full pole.
With no value, the root is meant plainly (`GOOD` = good, of unspecified degree).
Roots marked "no axis" never take a value.

## Roots (45)

- GOOD: -5 terrible … +5 excellent
- BIG: -5 tiny … +5 huge (size only)
- NEAR: -5 far, abroad, journey … +5 here, nearby, downtown, center
- ABOVE: -5 below, down … +5 above, up
- LIVE: -5 dead … -2 asleep … +5 alive
- SAME: -5 opposite, different … -4 special … +3 ordinary … +5 identical
- TIME: -5 long ago … 0 now … +5 far future (-1 just now, +1 soon)
- INSIDE: -5 outside … 0 on the border, at the edge, the surface … +5 inside
- PART: -5 particle, crumb … -2 a part, member … +2 the whole … +5 a group of many
- SIDE: -5 back, behind, backward; also going back, return … +5 front, ahead, forward; also coming up, ready
- KNOW: -5 stupid, foolish, absurd … 0 aware … +5 know, inform, teach
- WANT: -5 hate, refuse … +5 love, crave
- HEAT: -5 ice cold … +5 fire hot
- BEGIN: -5 start … 0 ongoing … +5 end
- GIVE: -5 grab, seize, steal … 0 exchange, get … +5 give, donate, grant
- TOUCH: -5 soft, smooth, tender … +5 hard, stiff, tough, harsh
- SEX: -5 female … +5 male (only for words of explicit sex)
- HAPPEN: event, happen (no axis)
- THINK: -5 doubt … 0 think … +5 decide
- CAN: -5 impossible … -3 hard … +5 easy
- MANY: -5 none, never … -1 few … 0 some … +3 many … +5 all, always
- SOMEONE: -5 they, others … 0 someone … +3 you … +5 I
- THING: -5 stone, inanimate … 0 plant … +4 animal
- MOVE: -5 stand still … 0 walk … +5 rush
- FEEL: -5 calm … +5 excited, intense (pleasant or not is GOOD)
- RULE: -5 private, informal … +4 authority, institution … +5 law, official
- CHANGE: -5 stay the same … 0 change … +5 transform (the direction comes from the next root: `CHANGE GOOD(=+3)` improve)
- ART: -5 technology, exact science … +5 arts, humanities (the plain root means skill, craft)
- JOIN: -5 separate, remove … +5 join, add, attach
- VALUE: -5 cheap, a bargain, buying and selling … +5 precious, important, vital (price, worth)
- CARE: -5 careless, a mistake, fault … +5 careful, thorough, diligent
- FRIEND: -5 enemy, hostile, cruel … +5 friend, friendly, kind (attitude toward people)
- MOOD: -5 tragic … -3 sad … 0 serious … +3 glad … +5 funny
- CONSUME: -5 give out (emit, speak, write) … +5 take in (eat, drink, read, listen)
- MEASURE: -5 an amount (size, length, weight, quantity) … 0 a level, degree … +5 a ratio, rate, percentage, statistics
- LONG: -5 thread, cloth, textile … 0 wire, rod, fastening … +5 beam, plank, wooden furniture (long objects and what is made of them)
- SAY: -5 whisper … 0 speak … +5 shout (also noises)
- GRAIN: -5 gas … -3 liquid … 0 powder, grain … +5 one solid piece
- FIGHT: -5 game, sport … 0 quarrel … +5 war
- LAND: -5 sea, water … 0 shore, coast … +5 dry land, ground (the plain root means land, country, region)
- BODY: body (no axis)
- SEE: see, look (no axis)
- DO: do, make, act (no axis)
- PLACE: place (no axis)
- TEXT: written language, document (no axis)

## Form marks

Marks go after the part of speech. They are not roots and do not count toward the limit of 3.

Noun roles turn the meaning into a related noun:
- `agent`: the one who does it, or a person of that field (person or thing). `ART(=+5) | o agent` = artist. `TEXT | o agent` = writer, `HAPPEN | o agent` = cause.
- `tool`: the means or instrument. `TEXT | o tool` = pen, `JOIN(=-4) TOUCH(=+4) | o tool` = knife.
- `result`: what comes out of it. `HAPPEN | o result` = consequence, `TEXT | o result` = a text.
- `quality`: the quality or state itself. `GOOD | o quality` = goodness, `CAN | o quality` = ability.

Grammar marks, each with a value from -5 to +5; not written means unspecified:
- T: tense (-2 past, +2 future).
- R: event before (-3) or after (+3) the reference time.
- A: aspect (-5 beginning … +5 completed).
- N: number (+1 few, +3 plural, +5 all).
- M: negation and probability (-5 not, -3 maybe, +4 certainly).
- C: comparison (-3 less, +3 more, +5 most).
- I: intensity (-5 barely … +4 very, +5 utterly).
- D: definiteness (-3 a, +3 the).
- V: voice (-4 passive, +4 deliberate).
- K: make someone do it (-5 prevent … 0 let … +5 force).
- `!`: command.
- `?`: question.

Write the letter and the value together, without `(=`: `MOVE | i T-2` = moved, `SOMEONE | o N+3 D+3` = the people.

## Two words

A noun can be narrowed by a second noun: `X | o LINK Y | o`.
X is the kind, and Y narrows it. Each word has its own limit of 3 roots. LINK is the first of these that fits:
- `FROM`: X is made of Y.
- `FOR`: X is made for Y.
- `LIKE`: X looks like Y.
- `PI`: X is part of Y, or is found in Y.

## Quotes

Only proper names, digits and scientific names of particular species or substances are written in quotes: `"Rome"`, `"17"`, `"Canis"`, `"iodine"`.
Everything else is built from roots.

## Sentences

A sentence is a sequence of words and particles. Every word has its own `| FORM`; a word is written inside its own braces { }.
- `E`: the next word is the direct object of the verb before it.
- `LA [ … ]`: a context or condition clause before the main clause (if, when, although).
- `[ … ]`: a clause used inside another, as its object or modifier.
- `;`: separates independent clauses.
- `AND`: joins two words of the same kind.
- A word with part of speech `i` is the verb; there is no separate predicate particle. An adjective or noun used as the predicate also takes `i`: `PLACE INSIDE(=+5) LIVE | o BIG | i` = the house is big.
CLAUSES: `;` separates independent clauses of a long sentence; `[ ... ]` marks a nested or argument clause. Every word has its own `| FORM`.

WORD BOUNDARIES: every word is written inside its own braces `{ ROOTS | FORM }`; particles, `[ ]` and `;` stand outside braces.

## Practice

Sentences written in this language with their English originals. Study them before you start: see how roots are combined and
which ordinary words they stand for.

{ PART(=+5) FRIEND(=+5) | o quality D+3 } { CARE(=+5) INSIDE(=0) | i T-2 } [ { DO | i T-2 K+3 } E { DO CAN | o result D+3 } ]
= Community esprit de corps has been the protective shell which has made the achievement possible.

"Maris" { SIDE(=+5) TIME(=+1) | i } E { CHANGE VALUE BIG | o D-3 }
= Maris is in line for a big raise.

{ SAME(=-4) TIME(=0) | e D+3 } { BEGIN(=-5) DO | o D+3 } { HAPPEN | i T-2 } { PART(=-2) | e } { RULE(=+4) | o } PI "Washington"
= This time the initiative came, in part at least, from Washington.

{ WANT DO SOMEONE | o agent N+3 D+3 } { GIVE(=+5) | i V-4 M+4 } E { GOOD RULE(=+4) GIVE(=-5) | o } [ { RULE(=+5) | o D+3 } { BEGIN(=-5) DO | i } E { RULE(=+4) | o D+3 } ]
= Peace Corps volunteers are assured a tax benefit under the law creating the agency.

"Moritz" { SAY | i T-2 } [ { FIGHT(=-5) BODY TOUCH | o } { TIME CARE | i I+3 } ]
= Place kicking is largely a matter of timing, Moritz declared.

{ MANY(=0) SOMEONE | o N+3 } { THINK | i M-3 } [ { SOMEONE(=-5) | o N+3 } { DO | o result D+3 } { VALUE(=+5) | i M-5 I+3 } ]
= Perhaps to some their work does not seem particularly vital.

{ PART(=-2) | o N+3 } PI { PART(=+2) LAND | o D+3 } AND { RULE(=+4) | o N+3 } AND { HAPPEN SAME(=-4) | o N+3 } { SAME(=+5) | i N+5 M+4 }
= It makes no difference what part of the world is involved, what form of regime, what particular issue.

{ SAME(=-4) TIME(=0) | e D+3 } { SAME HAPPEN | o N+3 } { SAME(=-5) | i } ; { THINK(=+5) | o result D+3 } { CAN(=-3) | i C+3 I+4 }
= Only this time around the conditions are different and the choice is far harder.

LA [ { SOMEONE | o D+3 } { THINK WANT | o D+3 } { FEEL(=+5) GOOD(=-5) | o quality } { DO | i K+3 } ] ; { DO | o result D+3 } { DO CAN(=-5) | i T-2 I+4 } { SEE CAN | e I+4 }
= But if his purpose was to inspire terror, his action could hardly have miscarried more obviously.

LA [ { PART(=+5) SOMEONE | o D+3 } { SEE CARE | i M-5 } ] ; { THINK | o D+3 } PI { RULE(=+4) | o N+3 } { DO | i V-4 T+2 M+3 } { MOVE(=+5) | e C+3 }
= Without public scrutiny the deliberations of public agencies would no doubt be conducted more speedily.

{ GIVE(=+5) | i T+2 M-3 } E { PLACE SAY | o D-3 } FOR { SOMEONE(=-5) | o N+3 } ; { INSIDE(=+5) | e } { MANY(=+4) | a } { PART(=+5) SOMEONE | o N+3 }
= It would present a forum for them in almost every community.

{ SOMEONE SEX(=+5) | o } { JOIN(=+5) | i T-2 } E { SEE BODY | o tool N+3 D+3 } ; { SAY | o N+3 D+3 } { KNOW CAN(=-5) | a } { MOVE | i T-2 K0 } { GOOD FEEL | e } E { SOMEONE SEX(=+5) | o }
= He closed his eyes and let the unintelligible drift of voices sweep pleasantly over him.

"Chabrier" AND { TEXT ART(=+5) | o agent N+3 } { MOOD(=+5) SAY | i } [ { MOOD(=+5) KNOW(=-5) | a } AND { DO | a } { LIVE | o } ]
= What a silly, artificial way of life, Chabrier and his librettists chuckle.

{ ART | o tool N+3 D+3 } { GIVE(=+5) | i } E { SAME(=+5) GOOD | o quality } AND { SEE CAN | o quality } FOR { ART(=+5) SAY | o D+3 }
= Both techniques give the music purity and clarity.

{ TEXT | o N+3 I+5 } { JOIN(=+5) | i V-4 } { PART(=-2) TEXT | o N+3 } { SIDE(=-5) | e }
= Too many books and articles are just assembled by putting one word after another.

{ SOMEONE SEX(=+5) | o } { WANT | i M-3 } E { SAME(=-5) | a } { SOMEONE SEX(=-5) | o } ; { WANT NEAR(=+5) | i M-3 } E { SOMEONE SEX(=+5) BIG(=-3) | o N+3 }
= He may be interested in another woman, or just like being with the boys.

{ TEXT | o D+3 } { DO TEXT | i V-4 } { MOOD(=+5) FEEL | a } { ART SEE DO | o agent D-3 } ; { SAME | i M+4 K+5 }
= But the book is written around a somewhat dizzy cartoonist, and it has to be that way.

{ SEE HEAT(=+5) | a M-5 } { SEE GRAIN | o N+3 } PI { TIME(=-3) | a } { ART DO | o result D+3 } { GIVE(=0) | i V-4 T-2 } { SEE HEAT(=+5) | a C+3 } { SEE GRAIN | o N+3 D-3 }
= The dark pigments of the early work were superseded by a brighter palette.

{ DO SAME | i ! } E { JOIN(=-5) TOUCH(=+5) | o N+3 } AND { JOIN(=-5) LONG(=-5) | o N+3 } FOR { MANY(=+5) LONG | o N+3 }
= Repeat these drill and tap operations for each of the tappet bars.

LA [ { JOIN(=-5) | i } E { PART(=-2) | o N+3 } ] ; { DO TOUCH(=-5) | i ! } E { INSIDE(=0) | o N+3 D+3 } { TOUCH(=-5) | a } { JOIN(=-5) TOUCH(=+5) | o tool } AND { JOIN(=-5) TOUCH(=-5) GRAIN | o tool }
= When cutting the pieces, dress the ends smooth, and square with a smooth file or sanding disk.

{ LIVE PART(=-2) | o N+3 I+3 } AND { LIVE BIG(=-5) | o N+3 } { SEE CAN(=+5) | i } ; { JOIN(=+5) SEE GRAIN | i V-4 K+5 } { SEE CARE BIG(=-5) | e }
= Many cells, bacteria, and other microorganisms are transparent to visible light and must be stained for microscopic investigation.

{ TIME(=+1) | e } { JOIN MANY(=+5) | i ! } E { PART(=+2) | o D+3 } ; { JOIN(=+5) | i ! } E { CHANGE(=-5) | o tool } FOR { CHANGE GOOD(=-5) THING(=-5) | o }
= Then fill the system and add a rust inhibitor.

{ SOMEONE(=+5) | o N+3 } { CARE(=+5) DO | i K+5 } [ { ABOVE MOVE | o tool D+3 } { BEGIN(=+5) | i A+5 } ] ; { SOMEONE(=+5) | o N+3 } { GIVE(=+5) | i T+2 R+3 } E { MANY(=+5) DO | o D+3 } { FIGHT MOVE(=+5) | o tool D+3 }
= We must make certain that the aircraft is finished before we give the entire job to the missile.

{ LAND(=-5) WANT | o D+3 } { VALUE(=+5) | a C+5 } { PART(=-2) | i D-3 } ; { PLACE | o } FOR { FIGHT(=-5) | o quality }
= Water interest is one of the most valuable factors you can find for a recreation site.

{ MANY(=+3) | e } { SOMEONE(=+5) | o N+3 } { SEE KNOW | i } E { SAME(=-4) | a } { PART(=-2) TEXT | o N+3 } AND { SOMEONE | o N+3 } AND { THING(=+4) | o N+3 } AND { THING(=-5) | o N+3 }
= In most cases we recognize certain words, persons, animals or objects.

"Vesole" { MOVE(=+5) | i T-2 } { FIGHT | o tool N+3 } ; { WANT DO | i T-2 } [ { SIDE(=+5) DO | i } E { FIGHT HEAT(=+5) | o } ]
= Vesole rushed from gun to gun, attempting to direct fire.

{ BEGIN(=-5) | a D+3 } { BIG CHANGE | o D+3 } { GIVE(=+5) | i T-2 } E { PART(=+2) GRAIN CONSUME | o } { SAME(=-5) | e } { SEE HEAT(=+5) | a } { GRAIN CONSUME | o }
= The first major change was that of providing wholewheat bread instead of white bread.

{ THING(=0) CONSUME | o } AND { PLACE THING(=0) | o } { SAME(=-4) | a } { VALUE(=+5) BEGIN(=-5) | i N+3 } E { CONSUME | o } FOR { THING(=+4) | o N+3 }
= Hay and pasture are the other chief sources of livestock feed.

{ BEGIN(=-5) | e } { DO | o agent N+3 D+3 } PI { PLACE HEAT CONSUME | o D+3 } { FRIEND(=+2) | i T-2 } ; { DO | o agent N+3 D+3 } { SAY GIVE | i T-2 } E { SEE HEAT(=+5) | a } { GRAIN CONSUME | o D-3 }
= At first the kitchen help was tolerant, but ordered their own supply of white bread for themselves.

{ SOMEONE(=+3) | o } { DO CAN(=-5) | i } E { THING(=0) CONSUME | o } FOR { THING(=+4) | o N+3 } ; { BIG(=-3) | a } { PART(=-2) LAND(=+5) | o D-3 }
= You could not, of course, raise feed for the livestock on a plot this small.

"Suvorov" { GIVE(=+5) | i T-2 } E { SAME(=-4) | a } { WANT VALUE(=+5) | o } FOR { SOMEONE SEX(=+5) BIG(=-3) | o N+3 } [ { BODY LONG(=-5) | o N+3 } { BIG(=-3) | i } ]
= For those little men with the short whiskers, shaven polls, and top knots Suvorov reserved a special esteem.

{ ART THING(=-5) DO | o agent } { SEE | i T-2 } E { SOMEONE SEX(=+5) | o } { SEE BODY BIG | e } AND { FEEL(=+5) | e } AND { FRIEND(=-5) FEEL(=+5) | e }
= The sculptor looked at him, bugeyed and amazed, angry.

{ SOMEONE(=-5) | o N+3 } { GIVE(=+5) | i } E { KNOW | o result } [ LA [ { TIME(=0) FIGHT(=+5) | i } ] { GIVE TEXT | o } { SEE CARE | i V-4 K+5 } ]
= They also furnish proof that, in modern war, message sending must be monitored.

"Gross" { GIVE(=0) | i T-2 R-3 } E "Marshall" { FRIEND(=+5) | e } ; { SOMEONE(=-5) | o N+3 } { SAY | i T-2 } E { HAPPEN | o D+3 }
= Gross had received Marshall courteously and they were discussing the case.

{ PLACE INSIDE THING(=-5) | o D-3 } FOR { SOMEONE(=-5) | o N+3 } { PLACE LIVE | i T+2 } { GOOD | e }
= For them a box will be lodgment enough.

{ TEXT | o D+3 } FROM { SEE DO ART(=-5) | o N+3 } FOR { CONSUME THING(=0) FEEL | o } AND { SEX | o quality } ; { TEXT | o D+3 } { GIVE SEE | i } E { BIG NEAR(=-5) SOMEONE | o quality }
= Their writing, born of their experiments in marijuana and untrammeled sexuality, reflects the extremity of their existential alienation.

{ SAME(=-5) | a } { PART(=-2) PART(=+5) | o N+3 } { SEE | i V-4 A+5 } { INSIDE(=+5) | e } { PART(=+2) | o D+3 }
= Subgroups of various types have been found within this system.

{ SEE DO ART(=-5) | o D-3 } { DO CAN | i } E { MEASURE CHANGE HAPPEN | o N+3 } { SAME(=-5) | a } { MEASURE(=-5) GOOD HAPPEN | o D+3 }
= A binomial experiment can produce random variables other than the number of successes.

{ ART(=+5) | a } { KNOW TEXT | o N+3 } { GIVE(=+5) | i V-4 T-2 M-3 } { SAME(=+5) | a D+3 } { SEE TEXT | a } { PART(=-2) TEXT | o N+3 D+3 }
= Otherwise, symbolic names may have previously been assigned to these same index words.

{ SOMEONE(=+5) | o N+3 } { THINK | i T-2 R-3 } E { BIG(=+5) | a } { THINK | o result N+3 } [ { FIGHT GOOD(=+5) | o quality } { HAPPEN | e } { BEGIN(=-5) DO | i T+2 } E { PART(=+2) | o D+3 } { INSIDE | e } { PART(=+2) LAND(=+5) | o D+3 } ]
= We had entertained exaggerated ideas about our victory automatically establishing our system throughout the world.

{ HEAT MOVE | o } { MOVE(=-3) | i M-5 } E { CHANGE GOOD(=-5) ART(=-5) | o } PI { CONSUME | o result }
= Radiation does not retard the chemical spoilage of food.

{ SAME | e } { SAY CAN | i V-4 } FOR { ART(=+5) SAY | o D+3 } [ { SOMEONE(=-5) | o N+3 } { INSIDE(=+5) MOVE | i } { BEGIN(=+5) | a } { PLACE | o D+3 } ]
= The same could be said for the song to which they make their entrance in the final scene.

{ THINK | o result D+3 } { SIDE(=-5) | i T-2 } ; { THINK | o result D+3 } { FEEL(=+3) MANY(=+5) | i T-2 } { TIME(=-1) | e } "4" { HEAT(=+5) SEE TIME | o }
= The thought came back, the one nagging at him these past four days.

{ SAME(=-4) | a } LA [ { NEAR(=-5) | i T-2 R-3 } { BIG MEASURE(=-5) TIME | e } ] ; { MANY(=+5) | o } { NEAR(=+5) | e } { JOIN SIDE(=-5) | i T-2 } { INSIDE(=+5) | e } { LIVE | o D+3 }
= Strange how everything here fitted back into his life, even if he had been away so long.

{ TIME(=-1) | e } "Angelina" { CHANGE SIDE | i T-2 } ; "Angelina" { MOVE | i T-2 } { CAN(=+5) GOOD | e } { NEAR(=+3) | e } { PLACE HEAT CONSUME | o D+3 }
= Then Angelina turned and with an easy grace walked toward the kitchen.

"Rousseau" { THINK(=+5) | i K+4 I+4 } E "Voltaire" ; "Voltaire" { THINK(=+5) | i M-3 } [ { HEAT(=+5) CHANGE | i K+3 } E { TEXT | o N+3 } ]
= Rousseau is so persuasive that Voltaire is almost convinced that he should burn his books, too.

{ SOMEONE SEX(=-5) | o } { GOOD SEE | i I+4 } ; { SOMEONE SEX(=-5) | o } { GOOD(=-5) | i M+4 }
= She was so beautiful with her rosy mouth and haughty air that she had to be wicked.

{ SOMEONE SEX(=+5) | o D-3 } { BIG | a } { BIG BODY | a } { FRIEND(=-5) FIGHT(=+3) | a }
= He was a big thick beefy violent man.

{ SEE | o result } FOR { LIVE SOMEONE | o quality } ; { LONG ABOVE HEAT | o D+3 } { CONSUME(=-5) | i T-2 } E { BIG GRAIN(=-5) HEAT(=+5) | o }
= The only evidence of occupation came from the chimney, which was belching out thick smoke.

"Mike" { MOVE(=+5) | i T-2 } E { SIDE(=-5) | o } PI { PLACE LIVE | o N+3 } FROM { LONG(=+5) | o }
= Mike made a dash to the rear of the frame buildings.

{ GOOD | i C+5 T-2 } [ { LIVE(=-5) | i } ; { FIGHT | i } E { FIGHT(=+5) SOMEONE LAND(=-5) | o N+3 } ]
= It was best to die fighting the marines.

"Morgan" { SEE | i T-2 } E "2" { BODY SEE | o N+3 } { BIG TIME | e } ; "Morgan" { THINK(=-5) | i T-2 }
= Morgan watched the two figures for a time, puzzled.

LA [ { FIGHT MOVE | o result D+3 } { DO LIVE(=-5) | i T-2 } E { THING(=+4) MOVE(=+5) | o D+3 } ] ; { SOMEONE SEX(=+5) | o } { CHANGE MOVE | i T-2 } { INSIDE(=-5) | e } { PART(=+5) THING(=0) | o D+3 } { ABOVE | e } { SOMEONE(=+5) | o }
= Although my shot killed his horse, he rolled off the bale on top of me.

{ SOMEONE SEX(=+5) | o } { MOVE(=-5) ABOVE(=-3) | i T-2 } { NEAR | e } { BODY ABOVE | o D+3 } ; { TOUCH(=-5) | e } { DO PLACE | i T-2 } E { FIGHT LONG | o tool D+3 } { INSIDE(=0) | e } { LAND(=+5) | o D+3 }
= He squatted by the head, gently placing the rifle on the ground.

{ SOMEONE(=+5) | o } { MOOD(=+5) FEEL | i T-2 I+4 } ; { SOMEONE(=+5) | o } { SEE | i T-2 K+5 } E { SOMEONE SEX(=-5) | o }
= This took me so funny I had to look at her.

LA [ { SOMEONE(=+5) | o } { SOMEONE(=-5) MANY(=-5) | i T-2 } ] ; { SOMEONE(=+5) | o } { MOVE | i } E { PLACE CARE LIVE | o D+3 } ; { MOOD(=-3) | o quality D+3 } { SIDE(=-5) | i T-2 }
= But once I was alone again, driving to the hospital, the heaviness returned.

{ SOMEONE SEX(=+5) | o } { SAY MOOD(=-3) | i T-2 } { SOMEONE(=+5) | o } [ { SOMEONE(=+5) | o } { SAY | i T+2 M+4 } E { SOMEONE SEX(=-5) | o } ]
= He complained to me once that I must talk to her.

{ GOOD | a } { PLACE | i T-2 } ; { INSIDE(=+5) | e } { MANY(=-5) | a } { GRAIN(=-5) HEAT(=+5) | o }
= It was a nice place, not filled with smoke.

{ SOMEONE SEX(=-5) | o } { CARE(=-5) | i } [ { SOMEONE SEX(=-5) | o } { SAY | o result D+3 } ]
= But she was beyond caring what she said.

{ SOMEONE SEX(=-5) | o } { CHANGE SIDE | i T-2 } ; { SOMEONE SEX(=-5) | o } { MOVE | i T-2 A-5 } { NEAR(=+3) | e } { PLACE LIVE | o D+3 }
= She turned and began to walk toward the house.

