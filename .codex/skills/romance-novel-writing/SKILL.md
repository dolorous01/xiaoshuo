---
name: romance-novel-writing
description: Write, continue, revise, inspect, and maintain a Chinese romance novel project organized as a Codex-readable story database. Use when asked to write chapters, generate outlines, update character/skill/plot/foreshadowing libraries, remove AI-like prose, check chapter issues, import existing fiction, or manage the ancient-romance political-intrigue novel in this repository.
---

# Romance Novel Writing

Use this skill to work in this repository's novel system.

## New Architecture Addendum

This repository now uses a book-as-code layout:

- `book/` for finalized chapters.
- `drafts/` for outlines, drafts, discarded branches, and revision notes.
- `story/` for the current active story bible: plot, characters, skills, relationships, factions, locations, items, foreshadowing, style, and world rules.
- `research/` for reusable research: incense-medicine, herbs, marketplace, government, ancient life, and craft.
- `knowledge/legacy-00-17/` for the old `00-17` libraries.

When older instructions mention paths such as `06_大纲细纲库/` or `16_古代生活与典故库/`, interpret them as `knowledge/legacy-00-17/06_大纲细纲库/` and `knowledge/legacy-00-17/16_古代生活与典故库/`.

Use `story/` and `research/` as the active new-architecture layer. Use `knowledge/legacy-00-17/` as a source pool only: old material must be adapted, confirmed, and written into the new layer before becoming current story fact. Final prose must go to `book/`; drafts and outlines go to `drafts/`.

## Hard Reset Addendum

## Compressed Execution Addendum

Default to `轻量创作模式` unless the user asks for full review / strict re-review / rebuild, or the libraries are empty, thin, or contradictory.

Light mode does not skip gates; it compresses output. Use this order:

1. Extract current plot state from the main plot libraries: source mode, stage, facts, active people, relationships, emotions, items, foreshadowing, information boundaries, motivation constraints, direct / indirect / deferred / discarded elements.
2. Produce a question-style `故事走向选项包` with 3-5 options and wait for user choice unless the user says to use the recommendation.
3. After the user confirms the direction, run light research and adoption note: comparable genre mechanisms + factual plausibility +入库判断.
4. Generate or update necessary library-growth drafts and run compact plot cross-check / volume architecture.
5. Generate outline for the confirmed and cross-checked option.
6. Run compact review: overall verdict, professional plot score, attraction four-review scores, Zhuque three-review scores, key deductions, revision actions.
7. Draft prose only after the chosen outline has no unresolved deductions.
8. After finalized prose, feed facts back into `01-17` and run post-chapter inspection.

`故事走向选项包` must be derived from libraries, not random brainstorming. Each option must name the core dramatic problem, main characters, what happens between characters, mainline gain, relationship / emotion gain, item / foreshadowing gain, risk, and which libraries would update.

Expand to full reports only when: any score < 90, any judgment is not continue, any deduction exists, the user requests complete audit, story facts change, libraries conflict, or the user says the plot is not compelling / should be rebuilt.

Even in compact output, keep Zhuque roles separate: student reader, novelist, and social elite each need a score, judgment, and role-specific note.


The project has been hard-reset at the user's request. Treat old chapters, old drafts, old summaries, old detailed outlines, old item states, and old information-boundary records as deleted. Default to `设定重构模式` unless the user later confirms a new正文 continuity.

Before outlining or drafting, also read:

- `.agent/workflows/联网考据与资料入库判断.md`
- `.codex/skills/novel-research-first/SKILL.md`
- `.codex/skills/novel-story-seed-engine/SKILL.md`
- `16_古代生活与典故库/古言权谋写作技法.md`
- `16_古代生活与典故库/古代生活常识总表.md`
- `16_古代生活与典故库/反模板写法清单.md`
- `修复对话工具/对话修复提示词.md`
- `修复对话工具/对话修复提示词.md`
- `.codex/skills/novel-historical-craft/SKILL.md`
- `.agent/workflows/写前技法与古代生活检查.md`
- `.agent/workflows/反模板扣分检查.md`
- `.agent/workflows/正文小说化改写与口吻审查.md`
- `.agent/workflows/剧情吸引力专项评分.md`

Hard gate: Zhuque and professional plot review now use deduction scoring. Start from 100 and deduct only 5, 8, or 10 points. Every deduction must name the problem, evidence, and revision action. Do not invent scores by instinct. If a flaw exists, deduct. If deducted, fix it or wait for a user-confirmed change.

Hard gate: do not repeat the same seal, ledger, inventory, or record fact unless it now changes the scene. Do not write clue note rows. Do not let the male lead line function as an author summary channel. Student reader must penalize homework-like clues and template structure; novelist must penalize outline logic exposed as prose; social elite must penalize weak procedure, evidence, and any exploitable abnormal detail that no one presses or stops pressing without a visible reason.

Hard gate: reconstruction now starts from the current main plot libraries, not from random research. For creative plot work, first extract the active main plot base and ask the user to choose / refine story seed directions until satisfied. After confirmation, search comparable genre-fiction mechanisms and writing craft, then search the chapter's likely historical-life, yamen, shop, medicine, object, allusion, travel, social-procedure, and power-logic needs; decide what enters draft libraries; then run plot cross-checks and volume architecture. Comparable fiction may only provide mechanisms such as hooks, pacing, branch reconnection, item payoff, romance pressure, antagonist counteraction, and reader complaints; never copy plots, characters, settings, names, scenes, chapter structures, or wording. If an outline or draft fails, return to the appropriate upstream step: user question loop for direction problems, research for plausibility problems, library draft for missing facts, or volume architecture for pacing problems.

Hard gate: Zhuque reviewers are adversarial. Their goal is to find flaws and keep scores as low as the current text honestly permits. They do not try to pass the chapter.

Hard gate: Zhuque reviewers must each output role-specific opinions. Never merge student reader, novelist, and social elite into one shared summary. Each role must provide its own score, deductions, evidence, judgment, role-bound critique, and required revision action.

Hard gate: any deduction blocks direct progression until the deducted issue is revised once and then fully re-reviewed. Re-review is not a checklist against old deductions. Treat the revised current version as a fresh text, clear prior suggestions and author explanations, restart from 100, check whether old deductions disappeared, and actively look for new flaws. This applies even when all scores remain >= 90 and all judgments say continue. A chapter, outline, or draft may proceed only when the full fresh re-review has no unresolved deductions, or a remaining issue is explicitly converted into a user-confirmed future drafting constraint.

Hard gate: do not run plot cross-checks against empty libraries as if they were evidence. When `01-17` libraries are empty or thin, first run `.agent/workflows/故事种子生成与资料库生长.md`: complete the creative-premise / story-spark stage, generate story seed directions, infer which libraries need draft facts, cross-check those drafts, ask for user confirmation when facts change, then solidify the libraries before outlining.

Hard gate: before story seeds, build / refresh the story bible from `06_大纲细纲库/00_全书剧情主线.md` plus `01-17` libraries. The whole-book plot may be reverse-generated from character background, place function, item lifecycle, foreshadowing windows, information boundaries, emotion pressure, motivation chains, and historical-life craft files. If character origin, current resource type, money type, place function, item window, or background reveal boundary is thin, draft and confirm story-bible additions before outlining. Do not write Shen Lingtang and Qingdai as empty-purse poverty; their current fact is travel expenses spent and remaining silver reserved as business capital for shelter + livelihood + identity cover.

Hard gate: story-bible additions must land in the prose. Updating the libraries is not enough when the user asks to fix a chapter's background or motivation. Before claiming a chapter is fixed, verify that the current text itself lets an ordinary reader see where the characters came from, why they must act now, why another route is closed, what usable skill / resource makes this place plausible, and what they lose if the choice fails. Keep functional labels such as `身份壳`, `经营壳`, `藏身 + 谋生`, `能住能开门`, and `地点功能` in libraries / outlines only; in正文 convert them into scene pressure, dialogue, action, cost, and next choice.

Hard gate: story seeds are not random opening ideas. When generating a new volume, stage, chapter, or rebuilding the plot library, use `novel-story-seed-engine` inside `.agent/workflows/故事种子生成与资料库生长.md`: first run story-bible grounding from `06_大纲细纲库/00_全书剧情主线.md` and `01-17` libraries, extracting character origin, public identity, current resources, money type, place function, item / foreshadowing windows, forward plot connection, and prose reveal boundary; then complete the creative-premise stage, including who wants what, why now, what loss failure creates, genre promise, selling point, five-part skeleton, character sparks, small-to-large trigger, and language / chapter-action constraints; then analyze type plot engines, generate whole-book / volume / stage / chapter main seeds, generate branch seeds, build mainline reconnection tables, and build item-foreshadowing link tables. Do not proceed if the story bible is thin, the core sentence is vague, the five-part skeleton has no turn / crisis / cost / hook, characters have resume data but no spark, branch seeds cannot reconnect to the mainline, or key items lack lifecycle and recovery windows.

Hard gate: after a chapter is finalized, run `.agent/workflows/资料库草案固化与正文回流.md` so正文 facts feed back into `01-17`. Libraries must grow from story decisions and finalized text, not stay as static skeletons.

Hard gate: run the three story-value gates before outline review, after draft review, before Zhuque scoring, and before publishing: `主剧情价值闸门`, `重复信息回收闸门`, and `读者观看性优先审查`. A procedural, evidentiary, or information-boundary detail is allowed only if it advances main plot, romance pressure, character relationship, power counteraction, evidence chain, danger escalation, meaningful cost, or the next concrete choice.

Hard gate: the same pressure or information type may appear at most twice. First use establishes pressure. Second use must escalate, reverse, cost something, or change a decision. Third use must be recovered, merged, deleted, transformed into a new conflict, or recorded as a pending issue. Repetition such as `不开张 / 街坊口舌 / 未入斗未售 / 谁押 / 只写看见 / 可见事实 / 候验未回` is a failure unless it now changes the story.

Hard gate: reader watchability outranks procedural neatness. If a chapter is procedure-correct but story-boring, form-like, or obsessed with small correctness while losing main plot, danger, emotion, scene flow, or追读欲, deduct 8-10 and rewrite the scene. Student reader must punish this hardest; novelist must judge whether each detail earns page space; social elite must still challenge logic without letting micro-procedure swallow story value.

Hard gate: trivial-detail admission. Do not write small explanatory details merely to prove the situation is reasonable or to explain a character's motive. Details like `客栈问来处`, `熟人作保`, `街坊会记住她问了什么`, `价钱不像京城价`, or `雨越大买卖越不能跑` may enter正文 only if they immediately change a choice, create danger or leverage, become a case / power clue, affect a relationship, or have a planned recovery window. If a detail only says "why this is logical", cut it, compress it into one visible action, or keep it in the library / outline instead of正文. Student reader deducts for dragging and boredom; novelist deducts for author-explained motivation; social elite allows only details that create real risk, evidence, leverage, or human pressure.

Hard gate: specialized-knowledge reuse. Incense, medicine, official procedure, shop procedure, documents, and craft knowledge belong first in topic libraries as reusable pools. In正文, use only the detail that changes the current scene. Do not repeat the same knowledge explanation across chapters or scenes. For example, after using `rain / closed windows / heavy incense / elderly user`, later incense scenes must shift to another function such as furnace handling, customer purpose, storage, scent fading, wrong-use risk, item transfer, shop reputation, or emotional / relationship pressure. If the knowledge is merely proving expertise, store it in the library and keep it out of正文.

Hard gate: dialogue scene staging. If a passage is carried by three or more consecutive dialogue exchanges, check whether the scene is becoming static. Add or revise with action only when the action changes risk, pace, relationship, information, or the next choice: moving a furnace, blocking a hand, passing a broom, almost knocking a basket, stepping back, opening a window, lowering a voice, or a bystander interrupting. Do not add empty gestures as decoration.

Hard gate: misleading-abnormal-detail admission. Visual differences that do not match the surrounding scene are treated by readers as clues, not neutral atmosphere. Details such as `未上漆的新牌`, `新换门闩`, `颜色比门板浅`, `钉眼`, `刮痕`, `灰痕`, repair marks, fresh paint, old-new color contrast, abnormal ash, or odd wear may enter正文 only when they have a clear story function, next-use chapter, and recovery / defer window. If they will not later expose a case detail, invite questioning, create leverage, mislead a character, change a choice, or be recovered, delete them or rewrite them as ordinary setting texture. Student reader deducts for false-clue frustration; novelist deducts for non-load-bearing detail; social elite deducts when an exploitable abnormality appears and nobody reacts or later uses it.

Hard gate: old-object conflict admission. Old goods, old boxes, old tags, old ledgers, old cabinets, and leftover shop stock do not become chapter engines just because the item lifecycle needs movement. Before making an old object the core conflict, pass the normal-reader motive test: what does the protagonist actually know now, why would she handle it now, and what visible human action turns it from background unease into a problem. In early chapters, if she only has unease, cheap rent, urgent shelter needs, and incomplete clues, write discomfort, attention, misreading, or a small changed action, not prophetic refusal, inspection, or risk-proofing. The object should escalate across the volume through people looking for it, stealing it, using it to cause trouble, framing with it, threatening with it, or forcing a public choice.

Hard gate: ancient terms must have a modern reader entry point. In正文, the first appearance of a document, office term, trade role, or procedure must be understandable by function before or as the term appears. Prefer functional wording such as `进城凭纸`, `随货清单`, `随车留底`, `租铺担保人`, `租铺担保纸`, `候验记录`. Keep terms like `路引`, `货票`, `牙人`, `赁契`, `押记`, `副联`, or `候验副页` mainly as database index names; if正文 keeps one, explain through action or immediate context what it does, who is responsible, and what risk it creates. Do not stack unfamiliar terms and expect the reader to infer them from the library.

Hard gate: remove contract-tone / liability-clause prose. When a scene involves signing, handover, old goods, custody, risk, guarantors, or who is responsible, do not write repeated terms such as `担责 / 责任 / 谁担 / 写清 / 清点 / 出了差错找谁 / 旧账 / 条款`. Do not let characters sound like they are negotiating a contract or checklist. Keep one reader-entry phrase if needed, then turn the risk into actions: pushing the paper back, pressing the box, sealing a cabinet, bystanders stopping their talk, the opponent avoiding responsibility, or a concrete consequence.

Hard gate: every outline and draft must pass `.agent/workflows/剧情吸引力专项评分.md`. This adds four focused reviewers: `连载追读编辑`, `类型爽点策划`, `冲突升级导演`, and `情绪钩子读者`. All four start from 100, deduct only 5 / 8 / 10, and must reach >=90 with judgment "continue". Their job is to catch "logical but not compelling" story: weak hook, weak payoff, repeated small procedure, no active choice, no danger, no emotional pull, or unclear modern-reader entry for terms. Any deduction must be revised once and rechecked before drafting, finalizing, publishing, or moving to the next chapter.

Hard gate: every outline, draft, revision, and review must pass `.agent/workflows/人物动机链检查.md`; finalized facts must update `17_人物动机库/`. Characters must act from visible goals, fears, interests, information, resources, limits, and risk calculations. If a character changes direction, stops pressing, gives a clue, leaves, lies, covers an object, refuses to touch something, or chooses the next target, the text must make the normal-person logic readable. If not, mark the chapter as `修改章节` or `修改剧情内容`; do not patch with clever dialogue.

Hard gate: suspicion must not become conclusion too early. When a character only has weak signals such as a fast answer, avoided gaze, odd smell, neighbor hesitation, rushed handover, or a physical unease, do not write conclusion lines like `他说谎`, `他急着脱手`, `这人有问题`, or `这铺子不干净`. Keep the prose at the earned level: visible action, "说不上来" unease, bodily reaction, a paused question, a changed small action, or cautious guarding. Upgrade to explicit judgment only after the scene provides evidence readers can see.

Hard gate: character expression is not a cage. Restraint does not mean coldness, and caution does not mean no response. Do not over-apply the suspicion-boundary rule into deadpan silence, door-bolt actions, or emotional blankness. Shen Lingtang may comfort Qingdai, protect her, soften briefly, or assign a concrete safety action; keep it short, steady, specific, and in character. Deduct when a character becomes robotic because a fixed expression template is treated as a mandatory reaction.

Hard gate: restrained voice must not become slogan-short dialogue. A controlled character may still speak in full natural sentences, use light particles or address terms, explain half a step, and respond emotionally when the relationship calls for it. Do not compress dialogue into two-word commands or abstract verdicts such as `少挑。但不能错。` / `先稳住。` / `看铺。`. Restraint means measured judgment and controlled information, not AI-summary speech.

Hard gate: cautious voice must not become absolute, blunt, or command-heavy. When the scene is not in immediate danger, avoid defaulting to `先别问`, `不能查`, `别动`, `别信他`, `这人有问题`, or similar hard stops. Rewrite caution as softer thinking and next-step language: `我先想想`, `等我把这几处对一对`, `现在问未必问得出真话`, `这话可以听，只是还要从别处印一印`. Short hard commands are reserved for moments of exposure, injury, interruption, chase, or urgent danger.

Hard gate: no formulaic conditional scolding. Do not write dialogue like `if you want X, then do Y properly`, `if you are late, what is ruined is my shop / reputation / rule`, or `if you want to earn this money, obey the rule`. These lines sound like authorial scolding slogans. Convert them into situation-specific speech, action, relationship pressure, or a concrete consequence visible in the scene.

Hard gate: no mechanical antithesis dialogue. Avoid fixed patterns such as `I only do X, not Y`, `only care about X, don't care about Y`, or `not here for X, here for Y` when they merely draw a boundary or summarize plot. These patterns often read like AI templates. Use natural speech, action, context, or relationship pressure instead.

Hard gate: everyday survival logic must be said in normal human terms. Do not write twisted schedule lines such as `we still have one daylight` or `tell him to come in the daytime` when the issue is night danger versus later shop trouble. Distinguish immediate bodily risk (two women wandering at night with bundles, patrols, drunk men, exposure) from later plot risk (a stranger has recognized the shop door and may return). If the reader cannot tell why staying or leaving is safer, revise the action and dialogue before scoring.

Hard gate: chapter endings must not use fixed lyrical-object templates. Do not end scenes by mechanically pairing `character nods / goes silent / sits back` with `object + lamplight / candle / rain / scent / ash / cold metal` to create artificial weight, such as a token giving off scent under the lamp. An ending may use an object only if it changes the next action, creates a concrete decision, triggers a reaction, or forces a new risk. Prefer endings that land on a live choice, next-morning action, relationship response, antagonist pressure, or an irreversible consequence.

## Repository Contract

Before writing or revising chapters, read:

- `AGENTS.md`
- `.agent/workflows/全局创作规范.md`
- `00_核心设定/智能体工作流总览.md`
- `00_核心设定/项目目录总览.md`
- `00_核心设定/故事总设定.md`
- `01_人物列表库/人物总表.md`
- `01_人物列表库/人物关系变化.md`
- `02_势力设定库/势力总表.md`
- `03_地图库/地点总表.md`
- `04_等级划分库/官职品级.md`
- `04_等级划分库/权谋风险等级.md`
- `04_等级划分库/人物能力阶段.md`
- `10_技能库/00_技能总表.md`
- `05_重要物品库/重要物品总表.md`
- `06_大纲细纲库/剧情库总控.md`
- `06_大纲细纲库/00_全书剧情主线.md`
- `06_大纲细纲库/卷一_设定重构剧情规划.md`
- `06_大纲细纲库/卷一_动态章节规划.md`
- `06_大纲细纲库/剧情走向推演记录.md`
- `07_伏笔库/伏笔总表.md`
- `07_伏笔库/伏笔回收计划.md`
- `08_更新记录/资料库更新规范.md`
- `08_更新记录/自我迭代记录.md`
- `09_剧情摘要库/卷一摘要.md`
- `12_专项复盘库/专项复盘总表.md`
- `13_叙事视角库/视角总表.md`
- `14_掌握信息库/掌握信息总表.md`
- `14_掌握信息库/章节信息边界记录.md`
- `15_感情关系库/感情库总表.md`
- `15_感情关系库/感情关系矩阵.md`
- `15_感情关系库/主线感情推进记录.md`
- `15_感情关系库/情感事件日志.md`
- `15_感情关系库/感情冲突与竞争关系.md`
- `15_感情关系库/感情评分记录.md`
- `16_古代生活与典故库/古言权谋写作技法.md`
- `16_古代生活与典故库/古代生活常识总表.md`
- `16_古代生活与典故库/反模板写法清单.md`
- `17_人物动机库/人物动机总表.md`
- `17_人物动机库/章节动机链记录.md`
- `17_人物动机库/动机冲突与停手理由.md`
- `.codex/skills/novel-historical-craft/SKILL.md`
- `.codex/skills/novel-story-seed-engine/SKILL.md`
- `.codex/skills/novel-research-first/SKILL.md`
- `.codex/skills/novel-perspective-inference/SKILL.md`
- `.codex/skills/novel-volume-plot-architecture/SKILL.md`
- `.agent/workflows/剧情库互证检查.md`
- `.agent/workflows/人物动机链检查.md`
- `.agent/workflows/故事种子生成与资料库生长.md`
- `.agent/workflows/故事走向选项生成.md`
- `.agent/workflows/资料库草案固化与正文回流.md`

Read only the deeper files needed for the task. For example, load `references/chapter-quality.md` when checking or polishing prose.

## Task Routing

- If the user has not chosen a specific plot direction, first follow `.agent/workflows/故事走向选项生成.md`; wait for the user choice or explicit permission to use the recommendation before outlining or drafting.
- Continue or write a chapter: follow `.agent/workflows/一键AI续写章节_v4.0.md`.
- Generate outlines: follow `.agent/workflows/一键生成细纲.md`.
- For rebuild / rewrite / plot-library work: first follow `.agent/workflows/剧情重构完整链路.md`, extract the main plot base, and run question-style story seeds until user confirmation; then use `novel-research-first` and follow `.agent/workflows/联网考据与资料入库判断.md`.
- If the libraries are empty or thin, or if the whole-book plot / character background / place function / resource state is thin, run `.agent/workflows/故事种子生成与资料库生长.md` and use `novel-story-seed-engine` in question-driven mode before research, library-growth drafts, and plot cross-checking. Use story-bible grounding, the creative-premise stage, type plot engines, main seeds, branch seeds, mainline reconnection, item-foreshadowing chains, and draft library facts instead of pretending the empty library can prove the outline.
- After user confirms library drafts or after正文 is finalized, run `.agent/workflows/资料库草案固化与正文回流.md` to solidify draft facts and feed正文 facts back into `01-17`.
- Select craft and historical-life details before outlining or drafting: follow `.agent/workflows/写前技法与古代生活检查.md` and use `novel-historical-craft`.
- Before outline review, after draft review, before Zhuque scoring, and when the user says a plot does not fit normal logic, follow `.agent/workflows/人物动机链检查.md`; check each key character's goal, fear, benefit, cost, available resources, forbidden actions, stop reason, turn reason, and next-step motive.
- Before drafting or polishing, convert ancient institutional terms into reader-readable functional wording on first use, then remove contract-tone / liability-clause repetition; check this in `.agent/workflows/正文小说化改写与口吻审查.md` and Zhuque review.
- Before outlining dialogue-heavy scenes or drafting正文, check `修复对话工具/对话修复提示词.md` and run a natural character-expression check from motive, relationship, pressure, and known information; do not use a fixed expression template to constrain sentence style or make restrained characters silent.
- Before drafting or polishing suspicious beats, run the `疑感不越界闸门`: weak clues may create unease, questions, hesitation, or a protective action, but may not become a character's confirmed conclusion.
- Before drafting or polishing dialogue / reaction beats, run the `人物自然表达 / 人物温度闸门`: no fixed expression template may decide whether a character speaks. Restrained characters can still explain enough to be understood, reassure, protect, or respond warmly when the relationship and scene pressure call for it.
- Before drafting or polishing setting description, run the `误导性异常细节闸门`: fresh signs, new bolts, color differences, nail holes, scratches, ash marks, or repair traces are allowed only if they are load-bearing clues with next-use / recovery windows; otherwise normalize or delete them.
- Before drafting or polishing an ending, run the `结尾收束反模板闸门`: the ending must change action, pressure, relationship, or the next scene. Do not rely on lamplight / rain / scent / object close-ups to simulate a hook when nothing actually changes.
- Before outline review, after draft review, before Zhuque scoring, and before publishing, follow `.agent/workflows/章节节奏紧凑检查.md` specifically for the three gates: main-story value, repeated-information recovery, and reader watchability.
- Before outline-level Zhuque review, after draft review, and before publishing, follow `.agent/workflows/剧情吸引力专项评分.md`; do not proceed when the story is correct but not compelling.
- Check repeated record prose, note-like clues, report-summary structure, contract-tone / liability-clause prose, and other template problems: follow `.agent/workflows/反模板扣分检查.md`.
- When drafting, rewriting, de-AI polishing, or revising existing正文, follow `.agent/workflows/正文小说化改写与口吻审查.md`: preserve confirmed plot facts but rewrite the expression into scene, action, dialogue, object pressure, and character choice. A chapter that is logically correct but reads like an outline or process note fails.
- Rebuild the plot library, work without current正文, or reorganize all libraries: follow `.agent/workflows/剧情重构完整链路.md`; read `06_大纲细纲库/剧情库总控.md`, `06_大纲细纲库/卷一_设定重构剧情规划.md`, extract the main plot base, run question-driven seeds, then follow `.agent/workflows/剧情库互证检查.md` with volume architecture.
- Plan fresh next-plot directions: follow `.agent/workflows/剧情走向推演.md` and read `references/plot-innovation.md`.
- Choose POV and chapter focus: follow `.agent/workflows/叙事视角与焦点选择.md` and read `references/pov-and-focus.md`.
- Check character knowledge and information boundaries: follow `.agent/workflows/掌握信息与信息边界检查.md`.
- Check character POV inference, faction naming, suspicion certainty, or "character knows too much" issues: use `novel-perspective-inference` and follow `.agent/workflows/角色视角与推断边界检查.md`.
- Review or reshape chapter / volume plot architecture, pacing, clue density, reveal timing, or first-volume expansion: use `novel-volume-plot-architecture` and follow `.agent/workflows/卷级剧情创作家审核.md`.
- Plan, write, revise, or review emotional arcs, chapter emotion type, love rivals, family affection, relationship pressure, or emotion scoring: use `novel-emotion-arc` and follow `.agent/workflows/感情线阶段检查.md`.
- Plan, write, revise, review, or sync important objects, evidence items, clue payoff, foreshadowing recovery, pacing tightness, clue overload, or dangling items: use `novel-item-pacing` and follow `.agent/workflows/重要物品回收检查.md` plus `.agent/workflows/章节节奏紧凑检查.md`.
- Write, revise, or review foreshadowing presentation, clue lists, character inference, reveal timing, author-explained clues, or reader confusion around clues: use `novel-foreshadowing-craft` and follow `.agent/workflows/伏笔呈现与读者理解检查.md`.
- Dynamically update or rebuild story libraries: follow `.agent/workflows/剧情推进与资料库重构.md` and read `references/library-evolution.md`.
- Draft, evaluate, revise, and then formalize a chapter: follow `.agent/workflows/草稿定稿闭环.md`.
- For every new chapter, continuation, or major revision, run `.agent/workflows/朱雀三审评分.md` before finalizing.
- Check romance progression: follow `.agent/workflows/感情线阶段检查.md`, read `references/romance-arc.md`, and update `15_感情关系库/`.
- Check old-case evidence logic: follow `.agent/workflows/旧案证据链检查.md` and read `references/case-evidence.md`.
- Check supporting-character and antagonist agency: follow `.agent/workflows/配角与反派能动性检查.md` and read `references/character-agency.md`.
- Check whether a chapter is overloaded or uses the wrong POV: follow `.agent/workflows/章节取舍检查.md`.
- Check chapter problems: follow `.agent/workflows/一键毒点检测修改.md`.
- Remove AI-like prose: follow `.agent/workflows/一键去AI化.md` and `references/chapter-quality.md`.
- Control scene, character, atmosphere, procedure/evidence description, or narrator-style explanation: use `novel-description-control`.
- Prepare a chapter for release: follow `.agent/workflows/一键章节发布.md`.
- Import existing chapters: follow `.agent/workflows/一键导入已有小说.md`.
- Count words or run a quick scan: use `.agent/check_chapter.py`.
- If user feedback, repeated review failures, missing library sync, disconnected rules, workflow confusion, or system restructuring appears: follow `.agent/workflows/自我迭代复盘.md`, then `.agent/workflows/规则贯通检查.md`, and update `08_更新记录/自我迭代记录.md`.

## Writing Rules

- Keep the novel as ancient romance plus political intrigue, revenge, and case reversal.
- Treat love, case clues, political pressure, and character growth as one connected engine.
- Treat story seeds as the source engine for the plot library: each seed pass must first perform story-bible grounding from the whole-book plot and `01-17` libraries; define character origin, public identity, current resources, money type, place function, item / foreshadowing windows, forward plot connection, and prose reveal boundary; then define the creative premise, genre promise, five-part skeleton, character sparks, small-to-large trigger, and language / chapter-action constraints; then define the whole-book main seed, volume seed, stage seed, chapter seed, branch seed pool, mainline reconnection table, and item / foreshadowing link table before outlining.
- Before any outline, draft, review, publication, or library rebuild, decide the plot source mode: `设定重构模式`, `正文续写模式`, or `修订融合模式`.
- If the user asks not to read current正文, asks to rebuild the plot library, or says not to derive from existing chapters, enter `设定重构模式`: do not use `正文/`, old chapter summaries, old detailed outlines, old item lifecycles, or old information-boundary chapter facts as hard plot evidence. Use them only as old-draft reference material unless the user confirms them.
- In `设定重构模式`, use `06_大纲细纲库/卷一_设定重构剧情规划.md` as the active volume plan and use `06_大纲细纲库/卷一_动态章节规划.md` only for dynamic pacing decisions and old-draft reference.
- Every plot node must pass `.agent/workflows/剧情库互证检查.md`: people, factions, skills, items, foreshadowing, information boundaries, emotion, POV, motivation chain, and pacing must support each other before outlining, drafting, reviewing, or syncing libraries.
- Every scene, detail, object beat, institutional procedure, shop gossip, witness line, and short-cut POV must pass the main-story value gate. If it cannot answer "what story value changes because this is on the page?", cut it, merge it, demote it to one phrase, or rewrite it so it creates pressure, cost, reversal, choice, emotion, evidence, danger, or counteraction.
- Before plot cross-checking, judge library maturity: `空库`, `薄库`, or `可互证库`. `空库 / 薄库` cannot be used as proof; generate story seeds, draft the missing library facts, and confirm / solidify them first.
- Before any story seed, outline, draft, or major revision, type the protagonist's current resources: travel expenses already spent, business capital, evidence, token, payment, leverage, or identity shell. Do not convert limited business capital into a poverty cliché. For this project, Shen Lingtang and Qingdai have spent much of their travel money reaching the capital, and the remaining silver must serve as business capital; write this as a survival / business choice, not as an empty-purse template.
- Before generating a chapter seed, ask: where did the current characters come from, why are they in this place, what public identity are they using, what does this place do for the volume, and which background facts must stay in the library until a later memory, object trigger, mistake, or consequence can reveal them.
- Story seed generation must include multiple plot engines rather than a single procedural route: mystery, power game, romance pressure, marketplace survival, action crisis, supporting / antagonist agency, and item / foreshadowing. If the current seed only has one type of plot fuel, revise it before outlining.
- Every branch seed, subplot, action beat, romance beat, marketplace beat, supporting-character beat, and item beat must reconnect to at least one mainline: Shen family old case, forbidden medicine / incense-medicine, relief-silver ledger, missing dossier page, aristocratic / Ministry of Justice / Jing'an Office / imperial power game, or the main couple's movement from suspicion to cooperation.
- Before outlining, drafting, reviewing, or publishing a chapter, classify chapter emotion type as `主线`, `主线+感情`, or `感情线`.
- Split story development into three tracked dimensions: main plot (`主线`), main-couple emotional pressure attached to the main plot (`主线感情`), and other emotional relationships (`感情`) such as second leads, family affection, maid / master loyalty, marriage pressure, rivalry, jealousy, debt, and friendship.
- If a chapter is `主线`, emotion scoring does not trigger, but the report must record why emotion is deferred and where it will reconnect.
- If a chapter is `主线+感情` or `感情线`, run emotion-stage checking and Zhuque emotion-specific scoring. Student reader, novelist, and social elite emotion scores must all be at least 90 and all must judge emotional progression as valid / continue.
- Do not label a chapter `主线` to avoid emotion scoring when protection, jealousy, guilt, longing, debt, trust fracture, marriage pressure, or rivalry drives choices.
- Record emotional relationship changes in `15_感情关系库/`, not only in the character relationship library.
- Do not let characters become suddenly omniscient, suddenly foolish, or emotionally inconsistent.
- Do not let a character convert vague unease into a neat verdict. Lines such as `胡柏没说实话` or `他急着把钥匙交出去` fail unless the character has direct evidence. Prefer "说不上来", "像哪里不对", a glance back, a pause, a tightened grip, or a small changed action.
- Do not let characters act as puppets for the plot. Each key action, lie, retreat, clue-giving, refusal, cover-up, or next-step decision must be supported by motive, fear, benefit, cost, information, and risk. If the motive chain is missing, rewrite the scene logic before polishing prose.
- Do not introduce new skills, objects, factions, or major clues without updating the matching library.
- Do not introduce, reuse, transfer, damage, hide, reveal, or recover important objects without recording their lifecycle: current state, plot function, next chapter of use, recovery window, recovery / upgrade method, defer reason, and overdue risk.
- Do not keep repeating the same procedural or defensive information after it has done its job. On second use, it must change function; on third use, it must be recovered or removed from the active surface. Repetition is not "谨慎铺垫" unless the reader receives new conflict, new cost, or new choice.
- Do not pad正文 with plausibility crumbs. A detail that only explains "why she must rent today", "why the broker is anxious", "why she cannot ask more", or "why the price is suspicious" but does not change the scene is not story value. Show one pressure carrier, then move to choice, conflict, or consequence.
- Do not keep re-explaining the same incense / medicine / craft logic after it has done its job. The next use must change function, scene, object, risk, or relationship; otherwise move the knowledge to the library and cut it from正文.
- Do not let long dialogue stand still. Break it with scene actions only when the action changes what the characters can do, how they see each other, what risk is exposed, or what choice comes next.
- Do not claim background is fixed because the library was updated. If the reader still cannot tell from the chapter why the character came here, why now, why not another route, and what fails if she chooses wrong, revise the prose. Translate story-bible facts into visible pressure carriers: a question, a blocked option, a cost, a usable skill, an opponent's timing, a companion's fear, or the next action.
- Do not make responsibility logic sound like a contract. If the scene needs the reader to understand risk, show who avoids touching the object, who folds the paper away, who watches, who gets angry, and what becomes harder after the choice. Clause-like dialogue should be rewritten into shorter pressure lines and visible actions.
- Every chapter must handle at least one old object or foreshadowing item by advancing, upgrading, recovering, countering, costing something, or explicitly deferring it. Do not keep adding clues without payoff.
- If an object or foreshadowing item remains `推进中 / 待互证` for 3 consecutive chapters without a meaningful change, mark it as overdue risk and recover, upgrade, merge, defer, or record it in pending issues.
- Before outlining, drafting, revising, finalizing, or publishing, run the important-object recovery check and chapter pacing-tightness check when objects, clues, foreshadowing, evidence, pacing, or tightness are involved.
- Chapter pacing must be judged by scene function and clue payoff, not only by word count. Each scene needs a purpose, and the ending hook must change the situation or force the next action.
- Chapter endings are part of pacing. If the last paragraph is only a poetic object close-up, a sensory echo, or a character silently sitting with a token, and does not force a next action or emotional / plot turn, rewrite it.
- Chapter pacing must also be judged by reader watchability: tight, smooth, dramatic, and worth reading as a novel. Passing logic checks is not enough. If the chapter feels like paperwork, a checklist, or repeated procedural caution, it fails until rewritten as active scenes.
- Foreshadowing must be carried by plot, not by author notes. Avoid bare clue lists, shorthand clue words, and explanatory clue summaries inside ordinary chapters; use character action, object handling, dialogue testing, scene pressure, mistake, plan, or consequence.
- Any suspicious detail must trigger a visible reaction chain. If a chapter introduces almond-oil scent, damp seals, old seals, ash, missing pages, waist tokens, transfer tags, abnormal ledger pages, or exposed old objects, the text must show who notices it, how it creates pressure or interrogation, how the protagonist answers through action / procedure / skill / cost, why the opposing side stops or changes tactics, and what record, token, witness, or next-chapter pressure remains.
- Only key reveal / break-through chapters may openly string multiple clues together, and even then the chain must come from a character's known information, uncertainty, risk, and next action.
- If a clue paragraph reads like `寺。旧签。页数。高门。` or any note-like keyword row, treat it as a de-AI / foreshadowing-presentation failure unless the user has explicitly approved it for a reveal scene.
- Treat libraries as living records: expand or reframe them as chapters create new logic, but record conflicts and rebuild decisions.
- Treat outlines as adjustable plans:正文 may improve the route, but every meaningful change needs a reason and an affected-file trail.
- Do not treat the old "first 10 chapters" plan or old written chapters as a fixed structure during plot reconstruction. Use `06_大纲细纲库/剧情库总控.md`, `06_大纲细纲库/卷一_设定重构剧情规划.md`, and `06_大纲细纲库/卷一_动态章节规划.md`; let the professional plot creator decide whether the volume needs expansion, merging, or reordering based on plot density, evidence, emotion, counteraction, and payoff.
- Never compress a volume to hit a preset chapter count. If a scene needs observation, testing, misreading, procedure, cost, counteraction, emotional choice, or evidence corroboration, give it chapter space.
- After generating or adopting any outline, run the outline-level gate before drafting正文: information-boundary check, perspective-inference check, chapter-focus check, item recovery check, pacing check, foreshadowing-presentation check, professional plot creator review, and Zhuque three-review in outline / pre-draft mode. Do not draft正文 until the professional plot creator and all three Zhuque reviewers score at least 90 and judge the plot direction as "continue".
- The outline-level gate also includes the attraction four-review: serial follow-up editor, genre payoff planner, conflict escalation director, and emotional-hook reader. Do not draft正文 until all four score at least 90, judge "continue", and have no unresolved deductions.
- Track romance, evidence, and agency separately when they become complex; do not let one strong plot engine hide weakness in the others.
- A second lead, rival, marriage-pressure figure, family tie, or admirer may enter only with independent identity, goal, pressure, moral boundary, and action cost. The heroine must not be written as a prize.
- Choose POV and focus deliberately. Do not default to only the leads, and do not force every plot engine into every chapter.
- Track who knows what. A character may only act, speak, or narrate from information they saw, heard, inferred from evidence, read in documents, or were told. Reader-only knowledge from short-cut POVs must not leak into another character's POV.
- Track how certain a character can be. A character may suspect, misread, defend against, or test a force, but must not directly name `肃王`、`靖安司`、`刑部`、`谢氏`、`大理寺` or any hidden faction unless the evidence level supports that name. Use visible facts, cautious suspicion, operational caution, or plausible misreading when certainty is not earned.
- Do not write faction-name lists such as `肃王，靖安司，刑部。都不能信。` unless each named force is supported by direct evidence available to the POV character. In most chapters, lower it to observable pressure or defensive action.
- Run the professional plot creator gate for chapter outlines and drafts. If first-volume pacing, clue density, slow reveal, or plot architecture is questioned, run the volume-level audit before continuing and produce a user-confirmed restructure proposal before changing outlines,正文, or library facts.
- Avoid narrator-style explanation that tells the reader what a scene or line "really means"; if the meaning is already visible in action, cut the explanation.
- Dialogue must match the speaker's role, pressure, knowledge boundary, and temperament. Do not use dialogue as an author note, force characters to list clues / factions, or let supporting characters explain what the POV character cannot know.
- Natural character expression is a hard gate. A line must grow from the speaker's motive, relationship, pressure, known information, fear, and immediate goal, not from a fixed expression template. Shen Lingtang may be restrained, but she must still respond like a living person: she can explain enough for Qingdai to understand, comfort her, make a practical arrangement, or share a small plan. Qingdai reacts loyally and anxiously but cannot analyze court politics; Xiao Huaijin cannot become an author-summary receiver; clerks, guards, brokers, servants, and shop people need visible motives such as avoiding responsibility, testing, profiting, protecting reputation, or obeying orders.
- Do not over-compress dialogue for the sake of restraint. Characters may use natural breath, light tone words, brief explanations, and emotional texture. If a line reads like a checklist item, slogan, command fragment, or AI synopsis, rewrite it into normal speech while preserving information boundaries.
- Do not write caution as a string of absolute prohibitions. Shen Lingtang can be careful without sounding harsh: let her pause, compare, ask for time, propose a quieter route, or give Qingdai a small next task. Prefer `我先想想 / 对一对 / 换个法子试 / 这话先放一放` over blunt `别问 / 不能查 / 别动`, unless the scene is actively dangerous.
- Do not use formulaic scolding structures such as `想就把...` / `迟了坏的是...` / `要赚就守...`. If a character needs to warn someone, make it local and human: who is waiting, who loses face, who changes action, what happens next.
- Do not use mechanical contrast structures such as `只...不...` / `不是...是...` / `只管...别管...` as a shortcut for character intention. If a character needs to set a boundary, let the situation, action, or a more natural sentence carry it.
- Character motivation is a hard gate. Shen Lingtang's next step must come from survival, identity concealment, evidence safety, Qingdai's safety, and lowest-risk pursuit; Qingdai's lines must come from immediate fear, money, safety, and loyalty; Hu Bai must protect commission, reputation, and distance from Luo's old objects; shop elders and witnesses must protect themselves before helping. If a line or action ignores these motives, revise it.
- After drafting, major rewriting, de-AI polishing, or before Zhuque review, run the prose-novelization and voice gate. If the text reads like a plot execution draft, source note, workflow, or author explanation, revise before scoring.
- Let description do plot work: scene, character, atmosphere, procedure, and evidence details should create pressure, reveal clues, shift relationships, or expose power.
- Let only load-bearing details stay on the page. Before keeping a small life / procedure / motive detail, ask whether removing it changes the scene's decision, danger, clue, leverage, relationship, or next action. If not, delete it.
- Let only recoverable abnormalities look abnormal. If a visual detail stands out from its surroundings, readers will expect payoff. Either give it a lifecycle in `05` / `07` and a next-use window, or write it as ordinary background instead of a suspicious difference.
- Let terminology do reader work. The database may store precise ancient terms, but the正文 should introduce them through function, pressure, and action so a modern reader does not need a glossary before feeling the scene.
- End every chapter with a concrete hook.
- End every chapter with a concrete hook, not a fixed atmosphere tag. The final beat should be a decision, movement, threat, cost, relationship shift, or irreversible next step; object / scent / light imagery can support it but cannot replace it.
- Do not finalize or publish a chapter until the Zhuque three-review gate passes: student reader, novelist, and social elite all score at least 90 and all judge the current plot direction as "continue".
- Do not finalize or publish a chapter until the attraction four-review also passes. A chapter that passes logic, evidence, and Zhuque but lacks追读欲,爽点, conflict escalation, emotional hook, or modern-reader access to terms must be revised before finalization.
- Do not enter the next creative stage while any Zhuque or professional plot deduction remains unhandled. If the score is 95 because of one risk, revise that risk before proceeding, then show the revision record and a fresh full re-review result that also searches for new issues.
- Do not finalize or publish a `主线+感情` or `感情线` chapter until the Zhuque emotion-specific gate also passes: student reader, novelist, and social elite emotion scores are all at least 90 and all judge emotional progression as valid / continue.
- Zhuque reviewers must score strictly from their assigned roles only: the student reader judges ordinary serialized-reading appeal, the novelist judges structure, prose, characterization, natural character expression, and genre craft, and the social elite judges power logic, human relations, institutional procedure, risk, and evidence credibility.
- Zhuque reviewers must not be merged or summarized together. The report must keep separate sections for student reader, novelist, and social elite, and each section must include that role's own opinion, deduction logic, and revision action.
- Zhuque reviewers must not be influenced by conversation context, previous revision rounds, user expectations, work already spent, or any desire to pass the chapter. If a role-critical flaw remains, that reviewer must score honestly below the pass line or withhold "continue".
- Each Zhuque recheck starts fresh from the current version. Previous suggestions, user conversation, author explanations, and invisible library logic do not count unless they are now written into the chapter. A recheck must not only verify old fixes; it must reread the whole current outline / draft / chapter and deduct for any newly visible role-relevant problem.
- Student reader and social elite reviews use reader-visible evidence only: current chapter, already published text, and what a reader can reasonably infer. They cannot use hidden outlines, foreshadowing tables, plot libraries, or conversation context to patch the text. The novelist may use libraries and skills to diagnose craft and propose fixes, but must still judge whether the chapter itself has made the logic readable.
- The novelist must turn craft findings into concrete scene-level advice: add / cut / move actions, dialogue, procedure, counteraction, or consequence. The social elite must actively challenge institutional and power logic, especially when an opposing character stops pressing an exploitable detail. The student reader must challenge whether the detail produces tension, payoff, romance pressure,爽点, or追读欲.
- Zhuque and the professional plot creator must explicitly score the three gates. Student reader deducts hard for boring repeated micro-procedure, contract-like responsibility talk, and "correct but not fun"; novelist deducts for details that do not earn page space, expose outline mechanics, or sound like clauses; social elite deducts for illogical procedure but must also identify when procedural correctness has crowded out story value.
- If any Zhuque reviewer asks to revise the chapter, revise plot content, or recreate the plot, produce a revision proposal for the user first. Do not formally edit正文 or sync libraries until the user confirms the proposal.
- If outline-level Zhuque review asks to revise the outline, revise plot content, or recreate the chapter direction, produce an outline revision proposal for the user first. User confirmation is required before changing the outline, syncing affected libraries, or drafting正文.
- Zhuque-driven revisions may not overturn established settings, fixed scene rules, core character motives, timeline, or already-written facts.
- After every user-confirmed outline revision, rerun information-boundary checks, perspective-inference checks, chapter-focus checks, professional plot creator review, and outline-level Zhuque three-review as full fresh reviews of the current version. Repeat proposal, confirmation, revision, and recheck until the outline gate passes with no old or new unresolved deductions.
- After every user-confirmed revision, rerun poison-point detection, de-AI polishing checks, information-boundary checks, perspective-inference checks, foreshadowing-presentation checks, professional plot creator review, and Zhuque three-review as full fresh reviews of the current version. Repeat proposal, confirmation, revision, and recheck until all gates pass with no old or new unresolved deductions.
- After user-confirmed revisions pass review, sync all affected story libraries and verify they match the revised正文 before continuing.
- After every finalized chapter, feed正文 facts back into `01-17`: new people, faction actions, place rules, item lifecycle, foreshadowing, skills, emotion shifts, POV, information boundaries, ancient-life details, motivation chains, and plot summaries. Every new fact needs a next-use or review window.
- After any plot-library rebuild or setting-reconstruction sync, update affected library source-mode notes, run `.agent/workflows/剧情库互证检查.md`, then run `.agent/workflows/规则贯通检查.md`. Do not continue to chapter writing while libraries disagree about source mode, active volume plan, item windows, foreshadowing windows, information boundaries, or emotional stages.
- Every Zhuque review or recheck shown to the user must include the fixed report structure: overall verdict, handling recommendation, preserved boundaries, chapter emotion type, emotion-specific trigger status, professional plot creator score and judgment, attraction four-review scores (`连载追读编辑 / 类型爽点策划 / 冲突升级导演 / 情绪钩子读者`), student reader score, novelist score, social elite score, emotion scores when triggered, main issues, revision proposal, and what the user must judge next.
- Treat process failures as reusable lessons. If the user points out a missing workflow connection, missed library sync, unclear foreshadowing presentation, skipped emotion gate, item payoff problem, faction naming / perspective inference leak, volume pacing problem, or reviewer leniency risk, run self-iteration and rule-through checks instead of only fixing the current response.
- After adding or changing any skill, workflow, library, template, scoring rule, or hard gate, verify that it is connected to `AGENTS.md`, global rules, this skill, the system overview, chapter writing, outline generation, draft-finalization, prose-novelization and voice review, perspective-inference checks, professional plot creator review, Zhuque review, publishing, post-chapter inspection, library update norms, templates, and update logs.

## Required Post-Chapter Updates

This is a hard blocking rule, not a reminder: after a chapter is finalized into `正文/` or after any substantial revision to an existing正文 chapter, immediately update the story libraries and run the post-chapter library inspection before doing anything that advances the next chapter. Do not answer "next step is the next outline/chapter" until this sync and inspection are complete or explicitly reported as blocked.

After writing, finalizing, or substantially revising a chapter, update:

- `09_剧情摘要库/卷一摘要.md`
- `01_人物列表库/人物关系变化.md`
- `10_技能库/00_技能总表.md`
- `10_技能库/技能成长记录.md`
- `05_重要物品库/重要物品总表.md`
- `07_伏笔库/伏笔总表.md`
- `07_伏笔库/伏笔回收计划.md`
- `06_大纲细纲库/剧情走向推演记录.md`
- `08_更新记录/重构决策记录.md`
- `12_专项复盘库/` when romance stage, evidence logic, supporting-character agency, or antagonist agency changes.
- `13_叙事视角库/` when POV, focus, or deliberate omissions change.
- `14_掌握信息库/` when key information is gained, hidden, exposed, misread, transferred, when inference certainty / faction naming permission changes, or when an information leak is fixed.
- `15_感情关系库/` when chapter emotion type is recorded, emotion is deferred, emotional relationships change, second leads / rivals / family pressure / marriage pressure / loyalty conflict appear, or emotion-specific scoring is triggered.
- `17_人物动机库/` when key characters act, change targets, stop pressing, give clues, refuse to touch objects, lie, cover, retreat, or transfer risk.
- `05_重要物品库/重要物品总表.md` lifecycle section and `07_伏笔库/伏笔回收计划.md` when an object or foreshadowing item is introduced, advanced, upgraded, deferred, recovered, left at overdue risk, or used as emotional / evidence / information pressure.
- `08_更新记录/章节更新日志.md`
- `08_更新记录/自我迭代记录.md` when the chapter or user feedback exposed a reusable process, skill, workflow, library-sync, review-format, or rule-through issue.

Then run `.agent/workflows/章节后资料库巡检.md`. If the inspection finds missing sync, conflicting facts, stale summaries, stale relationship / skill / object / foreshadowing / POV / information-boundary / emotion-library records, fix those libraries and rerun the inspection. Only after the inspection is clean may you generate the next outline, write the next chapter, publish, or say the next creative step can begin.

If a conflict cannot be fixed safely, record it in `08_更新记录/待修问题.md`.


