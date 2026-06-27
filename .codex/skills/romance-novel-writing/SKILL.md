---
name: romance-novel-writing
description: Write, continue, revise, inspect, and maintain a Chinese romance novel project organized as a Codex-readable story database. Use when asked to write chapters, generate outlines, update character/skill/plot/foreshadowing libraries, remove AI-like prose, check chapter issues, import existing fiction, or manage the ancient-romance political-intrigue novel in this repository.
---

# Romance Novel Writing

Use this skill to work in this repository's novel system.

## Hard Reset Addendum

The project has been hard-reset at the user's request. Treat old chapters, old drafts, old summaries, old detailed outlines, old item states, and old information-boundary records as deleted. Default to `设定重构模式` unless the user later confirms a new正文 continuity.

Before outlining or drafting, also read:

- `.agent/workflows/联网考据与资料入库判断.md`
- `.codex/skills/novel-research-first/SKILL.md`
- `16_古代生活与典故库/古言权谋写作技法.md`
- `16_古代生活与典故库/古代生活常识总表.md`
- `16_古代生活与典故库/反模板写法清单.md`
- `.codex/skills/novel-historical-craft/SKILL.md`
- `.agent/workflows/写前技法与古代生活检查.md`
- `.agent/workflows/反模板扣分检查.md`

Hard gate: Zhuque and professional plot review now use deduction scoring. Start from 100 and deduct only 5, 8, or 10 points. Every deduction must name the problem, evidence, and revision action. Do not invent scores by instinct. If a flaw exists, deduct. If deducted, fix it or wait for a user-confirmed change.

Hard gate: do not repeat the same seal, ledger, inventory, or record fact unless it now changes the scene. Do not write clue note rows. Do not let the male lead line function as an author summary channel. Student reader must penalize homework-like clues and template structure; novelist must penalize outline logic exposed as prose; social elite must penalize weak procedure, evidence, and any exploitable abnormal detail that no one presses or stops pressing without a visible reason.

Hard gate: research comes before database reading for new outlines, drafts, and failed review loops. First search the web for the chapter's likely historical-life, yamen, shop, medicine, object, allusion, travel, social-procedure, and power-logic needs; decide what enters the story databases; then read the databases and run plot cross-checks. If an outline or draft fails, return to web research before rereading databases and rescoring.

Hard gate: Zhuque reviewers are adversarial. Their goal is to find flaws and keep scores as low as the current text honestly permits. They do not try to pass the chapter.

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
- `.codex/skills/novel-historical-craft/SKILL.md`
- `.codex/skills/novel-research-first/SKILL.md`
- `.codex/skills/novel-perspective-inference/SKILL.md`
- `.codex/skills/novel-volume-plot-architecture/SKILL.md`
- `.agent/workflows/剧情库互证检查.md`

Read only the deeper files needed for the task. For example, load `references/chapter-quality.md` when checking or polishing prose.

## Task Routing

- Continue or write a chapter: follow `.agent/workflows/一键AI续写章节_v4.0.md`.
- Generate outlines: follow `.agent/workflows/一键生成细纲.md`.
- Before reading databases for a new outline, draft, or failed review loop: use `novel-research-first` and follow `.agent/workflows/联网考据与资料入库判断.md`.
- Select craft and historical-life details before outlining or drafting: follow `.agent/workflows/写前技法与古代生活检查.md` and use `novel-historical-craft`.
- Check repeated record prose, note-like clues, report-summary structure, and other template problems: follow `.agent/workflows/反模板扣分检查.md`.
- Rebuild the plot library, work without current正文, or reorganize all libraries: read `06_大纲细纲库/剧情库总控.md`, `06_大纲细纲库/卷一_设定重构剧情规划.md`, and follow `.agent/workflows/剧情库互证检查.md`.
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
- Before any outline, draft, review, publication, or library rebuild, decide the plot source mode: `设定重构模式`, `正文续写模式`, or `修订融合模式`.
- If the user asks not to read current正文, asks to rebuild the plot library, or says not to derive from existing chapters, enter `设定重构模式`: do not use `正文/`, old chapter summaries, old detailed outlines, old item lifecycles, or old information-boundary chapter facts as hard plot evidence. Use them only as old-draft reference material unless the user confirms them.
- In `设定重构模式`, use `06_大纲细纲库/卷一_设定重构剧情规划.md` as the active volume plan and use `06_大纲细纲库/卷一_动态章节规划.md` only for dynamic pacing decisions and old-draft reference.
- Every plot node must pass `.agent/workflows/剧情库互证检查.md`: people, factions, skills, items, foreshadowing, information boundaries, emotion, POV, and pacing must support each other before outlining, drafting, reviewing, or syncing libraries.
- Before outlining, drafting, reviewing, or publishing a chapter, classify chapter emotion type as `主线`, `主线+感情`, or `感情线`.
- Split story development into three tracked dimensions: main plot (`主线`), main-couple emotional pressure attached to the main plot (`主线感情`), and other emotional relationships (`感情`) such as second leads, family affection, maid / master loyalty, marriage pressure, rivalry, jealousy, debt, and friendship.
- If a chapter is `主线`, emotion scoring does not trigger, but the report must record why emotion is deferred and where it will reconnect.
- If a chapter is `主线+感情` or `感情线`, run emotion-stage checking and Zhuque emotion-specific scoring. Student reader, novelist, and social elite emotion scores must all be at least 90 and all must judge emotional progression as valid / continue.
- Do not label a chapter `主线` to avoid emotion scoring when protection, jealousy, guilt, longing, debt, trust fracture, marriage pressure, or rivalry drives choices.
- Record emotional relationship changes in `15_感情关系库/`, not only in the character relationship library.
- Do not let characters become suddenly omniscient, suddenly foolish, or emotionally inconsistent.
- Do not introduce new skills, objects, factions, or major clues without updating the matching library.
- Do not introduce, reuse, transfer, damage, hide, reveal, or recover important objects without recording their lifecycle: current state, plot function, next chapter of use, recovery window, recovery / upgrade method, defer reason, and overdue risk.
- Every chapter must handle at least one old object or foreshadowing item by advancing, upgrading, recovering, countering, costing something, or explicitly deferring it. Do not keep adding clues without payoff.
- If an object or foreshadowing item remains `推进中 / 待互证` for 3 consecutive chapters without a meaningful change, mark it as overdue risk and recover, upgrade, merge, defer, or record it in pending issues.
- Before outlining, drafting, revising, finalizing, or publishing, run the important-object recovery check and chapter pacing-tightness check when objects, clues, foreshadowing, evidence, pacing, or tightness are involved.
- Chapter pacing must be judged by scene function and clue payoff, not only by word count. Each scene needs a purpose, and the ending hook must change the situation or force the next action.
- Foreshadowing must be carried by plot, not by author notes. Avoid bare clue lists, shorthand clue words, and explanatory clue summaries inside ordinary chapters; use character action, object handling, dialogue testing, scene pressure, mistake, plan, or consequence.
- Any suspicious detail must trigger a visible reaction chain. If a chapter introduces almond-oil scent, damp seals, old seals, ash, missing pages, waist tokens, transfer tags, abnormal ledger pages, or exposed old objects, the text must show who notices it, how it creates pressure or interrogation, how the protagonist answers through action / procedure / skill / cost, why the opposing side stops or changes tactics, and what record, token, witness, or next-chapter pressure remains.
- Only key reveal / break-through chapters may openly string multiple clues together, and even then the chain must come from a character's known information, uncertainty, risk, and next action.
- If a clue paragraph reads like `寺。旧签。页数。高门。` or any note-like keyword row, treat it as a de-AI / foreshadowing-presentation failure unless the user has explicitly approved it for a reveal scene.
- Treat libraries as living records: expand or reframe them as chapters create new logic, but record conflicts and rebuild decisions.
- Treat outlines as adjustable plans:正文 may improve the route, but every meaningful change needs a reason and an affected-file trail.
- Do not treat the old "first 10 chapters" plan or old written chapters as a fixed structure during plot reconstruction. Use `06_大纲细纲库/剧情库总控.md`, `06_大纲细纲库/卷一_设定重构剧情规划.md`, and `06_大纲细纲库/卷一_动态章节规划.md`; let the professional plot creator decide whether the volume needs expansion, merging, or reordering based on plot density, evidence, emotion, counteraction, and payoff.
- Never compress a volume to hit a preset chapter count. If a scene needs observation, testing, misreading, procedure, cost, counteraction, emotional choice, or evidence corroboration, give it chapter space.
- After generating or adopting any outline, run the outline-level gate before drafting正文: information-boundary check, perspective-inference check, chapter-focus check, item recovery check, pacing check, foreshadowing-presentation check, professional plot creator review, and Zhuque three-review in outline / pre-draft mode. Do not draft正文 until the professional plot creator and all three Zhuque reviewers score at least 90 and judge the plot direction as "continue".
- Track romance, evidence, and agency separately when they become complex; do not let one strong plot engine hide weakness in the others.
- A second lead, rival, marriage-pressure figure, family tie, or admirer may enter only with independent identity, goal, pressure, moral boundary, and action cost. The heroine must not be written as a prize.
- Choose POV and focus deliberately. Do not default to only the leads, and do not force every plot engine into every chapter.
- Track who knows what. A character may only act, speak, or narrate from information they saw, heard, inferred from evidence, read in documents, or were told. Reader-only knowledge from short-cut POVs must not leak into another character's POV.
- Track how certain a character can be. A character may suspect, misread, defend against, or test a force, but must not directly name `肃王`、`靖安司`、`刑部`、`谢氏`、`大理寺` or any hidden faction unless the evidence level supports that name. Use visible facts, cautious suspicion, operational caution, or plausible misreading when certainty is not earned.
- Do not write faction-name lists such as `肃王，靖安司，刑部。都不能信。` unless each named force is supported by direct evidence available to the POV character. In most chapters, lower it to observable pressure or defensive action.
- Run the professional plot creator gate for chapter outlines and drafts. If first-volume pacing, clue density, slow reveal, or plot architecture is questioned, run the volume-level audit before continuing and produce a user-confirmed restructure proposal before changing outlines,正文, or library facts.
- Avoid narrator-style explanation that tells the reader what a scene or line "really means"; if the meaning is already visible in action, cut the explanation.
- Let description do plot work: scene, character, atmosphere, procedure, and evidence details should create pressure, reveal clues, shift relationships, or expose power.
- End every chapter with a concrete hook.
- Do not finalize or publish a chapter until the Zhuque three-review gate passes: student reader, novelist, and social elite all score at least 90 and all judge the current plot direction as "continue".
- Do not finalize or publish a `主线+感情` or `感情线` chapter until the Zhuque emotion-specific gate also passes: student reader, novelist, and social elite emotion scores are all at least 90 and all judge emotional progression as valid / continue.
- Zhuque reviewers must score strictly from their assigned roles only: the student reader judges ordinary serialized-reading appeal, the novelist judges structure, prose, characterization, and genre craft, and the social elite judges power logic, human relations, institutional procedure, risk, and evidence credibility.
- Zhuque reviewers must not be influenced by conversation context, previous revision rounds, user expectations, work already spent, or any desire to pass the chapter. If a role-critical flaw remains, that reviewer must score honestly below the pass line or withhold "continue".
- Each Zhuque recheck starts fresh from the current version. Previous suggestions, user conversation, author explanations, and invisible library logic do not count unless they are now written into the chapter.
- Student reader and social elite reviews use reader-visible evidence only: current chapter, already published text, and what a reader can reasonably infer. They cannot use hidden outlines, foreshadowing tables, plot libraries, or conversation context to patch the text. The novelist may use libraries and skills to diagnose craft and propose fixes, but must still judge whether the chapter itself has made the logic readable.
- The novelist must turn craft findings into concrete scene-level advice: add / cut / move actions, dialogue, procedure, counteraction, or consequence. The social elite must actively challenge institutional and power logic, especially when an opposing character stops pressing an exploitable detail. The student reader must challenge whether the detail produces tension, payoff, romance pressure,爽点, or追读欲.
- If any Zhuque reviewer asks to revise the chapter, revise plot content, or recreate the plot, produce a revision proposal for the user first. Do not formally edit正文 or sync libraries until the user confirms the proposal.
- If outline-level Zhuque review asks to revise the outline, revise plot content, or recreate the chapter direction, produce an outline revision proposal for the user first. User confirmation is required before changing the outline, syncing affected libraries, or drafting正文.
- Zhuque-driven revisions may not overturn established settings, fixed scene rules, core character motives, timeline, or already-written facts.
- After every user-confirmed outline revision, rerun information-boundary checks, perspective-inference checks, chapter-focus checks, professional plot creator review, and outline-level Zhuque three-review. Repeat proposal, confirmation, revision, and recheck until the outline gate passes.
- After every user-confirmed revision, rerun poison-point detection, de-AI polishing checks, information-boundary checks, perspective-inference checks, foreshadowing-presentation checks, professional plot creator review, and Zhuque three-review. Repeat proposal, confirmation, revision, and recheck until all gates pass.
- After user-confirmed revisions pass review, sync all affected story libraries and verify they match the revised正文 before continuing.
- After any plot-library rebuild or setting-reconstruction sync, update affected library source-mode notes, run `.agent/workflows/剧情库互证检查.md`, then run `.agent/workflows/规则贯通检查.md`. Do not continue to chapter writing while libraries disagree about source mode, active volume plan, item windows, foreshadowing windows, information boundaries, or emotional stages.
- Every Zhuque review or recheck shown to the user must include the fixed report structure: overall verdict, handling recommendation, preserved boundaries, chapter emotion type, emotion-specific trigger status, professional plot creator score and judgment, student reader score, novelist score, social elite score, emotion scores when triggered, main issues, revision proposal, and what the user must judge next.
- Treat process failures as reusable lessons. If the user points out a missing workflow connection, missed library sync, unclear foreshadowing presentation, skipped emotion gate, item payoff problem, faction naming / perspective inference leak, volume pacing problem, or reviewer leniency risk, run self-iteration and rule-through checks instead of only fixing the current response.
- After adding or changing any skill, workflow, library, template, scoring rule, or hard gate, verify that it is connected to `AGENTS.md`, global rules, this skill, the system overview, chapter writing, outline generation, draft-finalization, perspective-inference checks, professional plot creator review, Zhuque review, publishing, post-chapter inspection, library update norms, templates, and update logs.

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
- `05_重要物品库/重要物品总表.md` lifecycle section and `07_伏笔库/伏笔回收计划.md` when an object or foreshadowing item is introduced, advanced, upgraded, deferred, recovered, left at overdue risk, or used as emotional / evidence / information pressure.
- `08_更新记录/章节更新日志.md`
- `08_更新记录/自我迭代记录.md` when the chapter or user feedback exposed a reusable process, skill, workflow, library-sync, review-format, or rule-through issue.

Then run `.agent/workflows/章节后资料库巡检.md`. If the inspection finds missing sync, conflicting facts, stale summaries, stale relationship / skill / object / foreshadowing / POV / information-boundary / emotion-library records, fix those libraries and rerun the inspection. Only after the inspection is clean may you generate the next outline, write the next chapter, publish, or say the next creative step can begin.

If a conflict cannot be fixed safely, record it in `08_更新记录/待修问题.md`.


