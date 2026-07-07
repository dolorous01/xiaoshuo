---
name: novel-story-seed-engine
description: Use when generating or reviewing story seeds, plot engines, branch plots, item-clue chains, mainline reconnection, or when a novel outline feels thin, scattered, repetitive, or not compelling.
---

# Novel Story Seed Engine


## Question-Driven Reconstruction Addendum

When the user asks to rewrite, discard old drafts, rebuild the plot, or "start from the plot library", do not begin with web research or a finished seed report. Use this order:

1. Extract the current main plot base from `00/06/09` and necessary active `01/02/03/05/07/14/15/17` libraries.
2. Classify plot elements as direct, indirect, deferred, or discarded.
3. Run the seed engine as questions / options until the user explicitly confirms satisfaction.
4. Only after confirmation, run targeted research: comparable genre mechanisms and factual plausibility.
5. Convert confirmed direction + research into `01-17` library-growth drafts.
6. Run plot cross-check and volume architecture: chapter range, stage content, chapter functions, subplot reconnection, item / foreshadowing recovery, romance pressure, antagonist agency.
7. Ask user confirmation before solidifying library facts.

A seed option must be phrased as a choice the user can judge, not as an already-final plot fact. If the user says the option is not good, continue asking and re-framing until satisfied. If research later invalidates the confirmed option, return to the question loop.

## Core Rule

## Default Story-Direction Options Mode

For normal chapter creation, do not dump the full seed engine first. Convert the seed engine into a user-selectable `故事走向选项包`.

Run full seed tables only when the user requests deep reconstruction, the libraries are empty / thin, the mainline is unclear, options cannot be supported by library facts, or a review fails because of plot-engine weakness.

A story direction option is valid only if it answers:

| Field | Requirement |
| --- | --- |
| Core dramatic question | What immediate problem drives the next chapter / stage |
| Character interaction | What will happen between which characters, not just what clue appears |
| Mainline gain | Which mainline it advances: old case, forbidden medicine, ledger, missing dossier, power game, or romance line |
| Relationship / emotion gain | How trust, suspicion, debt, protection, rivalry, jealousy, or loyalty changes |
| Item / foreshadowing gain | Which item or clue appears, moves, is misread, threatens, or is deferred |
| Motivation support | Why each key person would act this way now |
| Information boundary | What the POV character can know, suspect, misread, or must not name |
| Library update | Which `01-17` libraries would change if chosen |
| Risk | Why this option may bore readers, feel forced, overuse procedure, or break logic |

### Macro Brainstorming vs. Volume/Chapter-Level Confirmation (two-tier layering)

At the whole-book / macro level (candidate factions, locations, characters, item chains, arcs spanning multiple volumes), do not gate every addition behind a question. Proactively and continuously propose rich candidate material — religious/martial factions and their reasons for joining or sacrificing, romance beats, rival/antagonist scenes, daily-life scenes, how the leads ultimately resolve the mystery, a lead taking blame or punishment for the other, a patron figure who wants to keep the protagonist close, whether the protagonist's skill set is too narrow and needs supplementing — and record it as candidate-only material in `story/plot/宏观灵感池.md` (status: 候选 / 已否决 / 已采用待落地 / 已落地). This candidate pool does not require research-first sourcing and is not library-canon.

This macro layer does NOT replace the question-driven confirmation above. The moment a candidate is ready to land in a specific volume or chapter, run the normal `故事走向选项包` / seed-question process against it — the user still selects, mixes, or vetoes before anything becomes a library draft or prose fact. See `.agent/workflows/宏观自由发想与卷级问答分层.md` for the full rule.

Default output:

```md
## Current Plot State
- Stage:
- Published facts:
- Active characters and relationship pressure:
- Active items / foreshadowing:
- Information boundaries:
- Must carry forward:
- Must defer:

## Story Direction Options
| Option | Core dramatic question | Character interaction | Mainline gain | Relationship / emotion gain | Item / foreshadowing gain | Motivation support | Risk | Recommendation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Recommended Route
- First choice:
- Optional mix:
- Do not choose now:

## After User Chooses
- Generate outline.
- Run compact review.
- Draft prose only after unresolved deductions are cleared.
- Feed finalized facts back into libraries.
```


Story seeds are not random plot ideas. They are a sustainable plot engine: story-bible grounding, creative premise, genre promise, story skeleton, character spark, main seed, volume seed, stage seed, chapter seed, branch seeds, item-clue chains, and mainline reconnection must work together.

Before generating outlines, analyze what kind of story fuel this novel needs. In reconstruction mode, first extract the main plot base and ask the user to choose / refine seed directions until satisfied; then search comparable popular genre fiction and reader / editor discussions for mechanisms, plus factual plausibility material, and adapt only the mechanism to this project's own setting. Learn structure mechanisms from popular genre fiction, but do not copy specific plots. After the user-confirmed seed direction and research, run library-growth drafts and plot cross-checks before outlining.

Comparable-fiction research can inform:

- Opening hooks and first-chapter promises.
- Mystery, power, romance, marketplace, action, antagonist, and item-foreshadowing engines.
- Branch-plot pacing and how subplots reconnect to the mainline.
- Why readers keep reading or drop a story.
- Scene techniques, slow reveal, emotional pressure, and payoff timing.

It must not import characters, concrete plot beats, faction names, item designs, chapter sequence, or prose wording.

## Stage -1: Story-Bible Grounding

The story bible is a living navigation layer grown from the project libraries, not a one-time outline. Before a chapter seed, reverse-read `01-17`: characters supply origin and motives, places supply scene function, items and foreshadowing supply lifecycles and recovery windows, information libraries supply what each character can know, emotion libraries supply pressure, and motivation libraries explain normal-person actions. If these cannot explain why the characters are here now and what the next plot pressure is, stop and draft library-growth proposals first.


Before creating seed questions, extract a usable story bible from the whole-book plot file and `01-17` libraries. If the story bible is thin, turn missing pieces into user-facing options and library-growth draft questions before generating chapter seeds.

Required extraction:

| Area | Must answer | Fail signal |
| --- | --- | --- |
| Character origin | Where the characters come from, why they are here now, what public identity they use | The chapter starts with people in a place for no readable reason |
| Current resources | Whether money / object / document is travel expense, business capital, evidence, token, bribe, or identity cover | The draft treats business capital as a "last coin" poverty cliché |
| Place function | What the location does in the larger plot: shelter, business shell, evidence access, official pressure, romance pressure, counteraction | The place is only scenery or plausibility filler |
| Background reveal boundary | Which background can appear now, which must stay in library, which will be revealed later through memory, mistake, object, or pressure | The opening explains the whole old case or worldbuilding |
| Item / foreshadowing window | First function, current holder, next use, recovery window | Items appear because the database wants them, not because the scene needs them |
| Forward plot | Which volume stage this chapter advances and what next action it opens | The chapter only closes a small procedure |

Background rules:

- A detailed library is not permission to dump exposition into prose.
- Money must be typed before use: travel expense, business capital, evidence, token, payment, or leverage.
- "Travel expenses spent, remaining silver as business capital" is different from "penniless / last coin / empty purse." Do not convert resource pressure into poverty template unless the plot truly requires it.
- If character background is needed but not scene-critical, schedule it for later memory, dialogue misread, object trigger, or consequence.

## Stage -0.5: Story-Bible-to-Prose Bridge

Library grounding is not complete until it has a prose bridge. Before an outline or draft, translate each necessary background fact into reader-visible scene pressure:

| Library fact | Do not put in prose as | Prose carrier |
| --- | --- | --- |
| Origin / public identity | "she needed an identity cover" | someone asks origin, a register name is used, a companion hesitates, a false name creates risk |
| Why now | "she needed shelter / livelihood" | an inn keeps asking, money is being spent, another route requires a guarantor, an opponent is waiting |
| Place function | "business shell / hiding place" | the character asks about goods, back room, price, customers, ledgers, exits, or what she can actually do there |
| Resource pressure | "poor / last coin" | business capital being converted into a risky choice; spending it changes future options |
| Background reveal boundary | "she cannot trust old people" | she avoids a name, changes the subject, gives a partial answer, or saves the full reason for later |

Chinese prose should avoid direct functional labels such as `身份壳`, `经营壳`, `藏身 + 谋生`, `能住能开门`, or `地点功能`. Keep them in the library / outline; in the chapter, show the pressure through action, dialogue, hesitation, misread, object handling, cost, and next choice.

## Stage 0: Creative Premise

Every seed pass must first answer the story's smallest living question:

`Who wants what, why now, and what will be lost if they fail?`

This is not a slogan. It is a hard gate. If this sentence is weak, all later seeds will become paperwork.

Required checks:

| Check | Must Answer | Fail Signal |
| --- | --- | --- |
| Core sentence | Who wants what, why now, what loss if they fail | "A woman enters the capital and solves a case" with no urgency or cost |
| Genre and selling point | Which readers this serves, what promise is fresh in ancient-romance intrigue | The story is only "reasonable", with no hook, pressure, or emotional lure |
| Five-part skeleton | Opening action, first turn, midpoint crisis, showdown / collapse, closing turn | Only clue order exists; no reversals or rising stakes |
| Character spark | Desire, flaw, contrast, verbal habit, soft spot, likely mistake, growth pressure | Character cards read like resumes or roles |
| Small-to-large trigger | Which small person, object, shop event, rumor, case mark, or social pressure opens the big background | The chapter begins from abstract setting explanation |
| Chapter action unit | What one visible action starts the chapter and what unfinished trouble ends it | The chapter only explains or prepares |
| Language discipline | Dialogue pushes relationship or reveals stance; cut redundant adjectives and turn "is..." explanation into verbs | The prose sounds like outline, contract, checklist, or author explanation |

The five-part skeleton should be rough and functional, not decorative:

| Part | Function |
| --- | --- |
| Opening action | Let the protagonist do something under pressure immediately |
| First turn | A choice, cost, or opponent action changes the route |
| Midpoint crisis | Evidence, emotion, danger, or power pressure becomes worse than expected |
| Showdown / collapse | The old plan breaks; the lead must pay or reveal something |
| Closing turn | Resolve one local pressure and open a sharper next problem |

Character spark must avoid resume-style data. Use:

- Desire.
- Flaw.
- Contrast.
- One verbal habit or pressure phrase.
- Soft spot.
- One likely mistake under pressure.
- Growth pressure.

Dialogue and prose rules at the seed stage:

- Dialogue must either push a relationship or expose a stance. If it does neither, cut it or turn it into action.
- Every chapter seed must state what mainline value changes. If it does not move the main plot, relationship pressure, evidence chain, power pressure, danger, cost, or next choice, delete or merge it.
- Do a "cut-word pass" before the outline: remove decorative adjectives, replace static "is / seems / means" explanation with action, object pressure, silence, or consequence.

## Type Engines

For this project, seed generation must judge these engines:

| Engine | Function | Must Avoid |
| --- | --- | --- |
| Main Mystery | old case, forbidden medicine, missing dossier pages, relief-silver ledger, witness / object corroboration | solving too early or explaining like a file |
| Power Game | imperial power, Jing'an Office, Ministry of Justice, aristocratic clans, local old-case interests | power without cost or opponents handing clues over |
| Romance Pressure | suspicion, misread, forced cooperation, protection, debt, trust fracture | emotion that does not change choices |
| Marketplace Survival | incense-medicine shop, drug market, brokers, neighbors, ledgers, goods, reputation | shop trivia that does not affect plot |
| Action Crisis | pursuit, night search, rescue, hiding evidence, fire, shop raid, witness escort | action only for noise |
| Supporting / Antagonist Agency | every helper, clerk, broker, witness, rival, and opponent has motive and risk | tool characters |
| Item / Foreshadowing | jade, medical-incense notes, forbidden drug, ledger, missing page, old seal, packet, token | items without lifecycle or payoff |

## Seed Levels

Every seed pass must produce or verify:

| Level | Required Question |
| --- | --- |
| Whole-book main seed | What case is overturned, why must the leads collide, what truth is the final pull? |
| Volume main seed | What does this volume prove, damage, reveal, or emotionally change? |
| Stage seed | What function does this stage serve in the volume? |
| Chapter main seed | What single dramatic question drives this chapter? |
| Branch / secondary seeds | What conflict do they create, which mainline do they return to, and by when? |

Branch seeds may be mystery, romance, action, marketplace, official procedure, supporting-character growth, antagonist counteraction, or item-foreshadowing. A branch seed that cannot reconnect to a mainline must be deleted, merged, or deferred.

## Mainline Reconnection

Every branch, subplot, object beat, romance beat, action beat, and supporting-character scene must reconnect to at least one:

- Shen family old case.
- Forbidden medicine / incense-medicine line.
- Relief-silver hidden ledger.
- Missing dossier page.
- Aristocratic clan / Ministry of Justice / Jing'an Office / imperial power game.
- Main-couple movement from mutual suspicion to cooperation.

If a seed is only atmosphere, decoration, or "interesting worldbuilding", it does not enter the formal plot library.

## Item-Plot Chain

Every key item or clue needs:

- Name.
- First appearance.
- Current holder.
- Who knows it exists.
- Who misreads it.
- What it can prove.
- What it cannot yet prove.
- Danger it creates.
- Next use.
- Latest recovery window.
- Mainline it reconnects to.
- Emotional impact.
- How an opponent can exploit or reverse it.

An item cannot lie in the database after one appearance. It must change a choice, evidence chain, power leverage, emotional pressure, information boundary, or next action.

## Full Required Output（深度重构 / 空库薄库模式）

```md
## Story-Bible Grounding Stage

| Area | Current canon / library fact | Missing piece | This round's draft fix | Enters which library | Needs confirmation |
| --- | --- | --- | --- | --- | --- |
| Character origin / public identity |  |  |  |  |  |
| Current resources / money type |  |  |  |  |  |
| Place function |  |  |  |  |  |
| Item / foreshadowing window |  |  |  |  |  |
| Forward plot connection |  |  |  |  |  |
| Prose reveal boundary |  |  |  |  |  |

## Creative Premise Stage

- Core sentence:
- Genre / subject:
- Target reader promise:
- Fresh selling point:
- Small-to-large trigger:

## Five-Part Story Skeleton

| Part | Action / pressure | Turn or cost | Reader promise |
| --- | --- | --- | --- |
| Opening action |  |  |  |
| First turn |  |  |  |
| Midpoint crisis |  |  |  |
| Showdown / collapse |  |  |  |
| Closing turn |  |  |  |

## Character Spark Table

| Character | Desire | Flaw | Contrast | Verbal habit / pressure phrase | Soft spot | Likely mistake | Growth pressure |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Language and Chapter-Action Constraint

- Dialogue must push relationship or reveal stance:
- Redundant adjectives / explanation to cut:
- Mainline value every chapter must change:
- Unfinished trouble / next hook:
- Story-bible facts that must become scene pressure:
- Functional labels forbidden in prose:

## Type Plot Engine Analysis

| Engine | Needed | Suggested Share | Use | Risk |
| --- | --- | --- | --- | --- |

## Main Seeds

- Whole-book main seed:
- Volume main seed:
- Current stage seed:
- Chapter main seed:

## Branch Seed Pool

| Branch seed | Type | Conflict | Characters | Item / clue | Mainline reconnection | Recovery window | Risk |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Mainline Reconnection Table

| Branch / seed | Mainline | Reconnection method | Latest chapter | If it cannot reconnect |
| --- | --- | --- | --- | --- |

## Item / Foreshadowing Link Table

| Item / clue | First function | Misread | Next use | Recovery window | Mainline |
| --- | --- | --- | --- | --- | --- |

## Library Growth Draft

| Library | Needed addition | Why needed | Changes story fact | Needs user confirmation |
| --- | --- | --- | --- | --- |
```

## Hard Blocks

Fail and regenerate when:

- The core sentence cannot answer who wants what, why now, and what loss failure creates.
- Story-bible grounding is missing, or character origin / current resources / place function / item windows are too thin to support a chapter.
- Story-bible facts remain only in libraries / outlines and are not converted into reader-visible scene pressure before drafting.
- The outline or draft uses functional labels such as "identity cover", "business shell", "shelter + livelihood", or their Chinese equivalents as prose explanation instead of showing who asks, who blocks, what choice fails, what skill helps, and what loss follows.
- The seed converts limited business capital into a poverty cliché such as "last coin", "empty purse", or "penniless" when the story fact is actually travel expenses spent and remaining silver reserved for business.
- Background that belongs in the library is planned as direct exposition instead of being staged through action, memory, misread, object, or consequence.
- The genre promise and selling point are generic or not visible to readers.
- The five-part skeleton has no turn, cost, crisis, collapse, or closing hook.
- Characters have resume data but no desire, flaw, contrast, soft spot, likely mistake, or growth pressure.
- Dialogue / prose constraints are missing, causing the outline to become explanation, contract tone, or a clue checklist.
- The main seed is vague.
- Branch seeds are rich but scattered.
- A branch cannot reconnect to a mainline.
- A key item has no lifecycle, next use, or recovery window.
- The story has only procedure or only clue delivery, without mystery, power, emotion, action, marketplace pressure, and antagonist agency in a usable mix.
- The outline sounds logical but not like a serialized novel a reader wants to follow.
