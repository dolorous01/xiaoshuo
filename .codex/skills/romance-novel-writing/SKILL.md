---
name: romance-novel-writing
description: Write, continue, revise, inspect, and maintain a Chinese romance novel project organized as a Codex-readable story database. Use when asked to write chapters, generate outlines, update character/skill/plot/foreshadowing libraries, remove AI-like prose, check chapter issues, import existing fiction, or manage the ancient-romance political-intrigue novel in this repository.
---

# Romance Novel Writing

Use this skill to work in this repository's novel system.

## Repository Contract

Before writing or revising chapters, read:

- `AGENTS.md`
- `.agent/workflows/全局创作规范.md`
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
- `06_大纲细纲库/00_全书剧情主线.md`
- `06_大纲细纲库/剧情走向推演记录.md`
- `07_伏笔库/伏笔总表.md`
- `08_更新记录/资料库更新规范.md`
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

Read only the deeper files needed for the task. For example, load `references/chapter-quality.md` when checking or polishing prose.

## Task Routing

- Continue or write a chapter: follow `.agent/workflows/一键AI续写章节_v4.0.md`.
- Generate outlines: follow `.agent/workflows/一键生成细纲.md`.
- Plan fresh next-plot directions: follow `.agent/workflows/剧情走向推演.md` and read `references/plot-innovation.md`.
- Choose POV and chapter focus: follow `.agent/workflows/叙事视角与焦点选择.md` and read `references/pov-and-focus.md`.
- Check character knowledge and information boundaries: follow `.agent/workflows/掌握信息与信息边界检查.md`.
- Plan, write, revise, or review emotional arcs, chapter emotion type, love rivals, family affection, relationship pressure, or emotion scoring: use `novel-emotion-arc` and follow `.agent/workflows/感情线阶段检查.md`.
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

## Writing Rules

- Keep the novel as ancient romance plus political intrigue, revenge, and case reversal.
- Treat love, case clues, political pressure, and character growth as one connected engine.
- Before outlining, drafting, reviewing, or publishing a chapter, classify chapter emotion type as `主线`, `主线+感情`, or `感情线`.
- Split story development into three tracked dimensions: main plot (`主线`), main-couple emotional pressure attached to the main plot (`主线感情`), and other emotional relationships (`感情`) such as second leads, family affection, maid / master loyalty, marriage pressure, rivalry, jealousy, debt, and friendship.
- If a chapter is `主线`, emotion scoring does not trigger, but the report must record why emotion is deferred and where it will reconnect.
- If a chapter is `主线+感情` or `感情线`, run emotion-stage checking and Zhuque emotion-specific scoring. Student reader, novelist, and social elite emotion scores must all be at least 90 and all must judge emotional progression as valid / continue.
- Do not label a chapter `主线` to avoid emotion scoring when protection, jealousy, guilt, longing, debt, trust fracture, marriage pressure, or rivalry drives choices.
- Record emotional relationship changes in `15_感情关系库/`, not only in the character relationship library.
- Do not let characters become suddenly omniscient, suddenly foolish, or emotionally inconsistent.
- Do not introduce new skills, objects, factions, or major clues without updating the matching library.
- Treat libraries as living records: expand or reframe them as chapters create new logic, but record conflicts and rebuild decisions.
- Treat outlines as adjustable plans:正文 may improve the route, but every meaningful change needs a reason and an affected-file trail.
- After generating or adopting any outline, run the outline-level gate before drafting正文: information-boundary check, chapter-focus check, and Zhuque three-review in outline / pre-draft mode. Do not draft正文 until all three reviewers score at least 90 and judge the plot direction as "continue".
- Track romance, evidence, and agency separately when they become complex; do not let one strong plot engine hide weakness in the others.
- A second lead, rival, marriage-pressure figure, family tie, or admirer may enter only with independent identity, goal, pressure, moral boundary, and action cost. The heroine must not be written as a prize.
- Choose POV and focus deliberately. Do not default to only the leads, and do not force every plot engine into every chapter.
- Track who knows what. A character may only act, speak, or narrate from information they saw, heard, inferred from evidence, read in documents, or were told. Reader-only knowledge from short-cut POVs must not leak into another character's POV.
- Avoid narrator-style explanation that tells the reader what a scene or line "really means"; if the meaning is already visible in action, cut the explanation.
- Let description do plot work: scene, character, atmosphere, procedure, and evidence details should create pressure, reveal clues, shift relationships, or expose power.
- End every chapter with a concrete hook.
- Do not finalize or publish a chapter until the Zhuque three-review gate passes: student reader, novelist, and social elite all score at least 90 and all judge the current plot direction as "continue".
- Do not finalize or publish a `主线+感情` or `感情线` chapter until the Zhuque emotion-specific gate also passes: student reader, novelist, and social elite emotion scores are all at least 90 and all judge emotional progression as valid / continue.
- Zhuque reviewers must score strictly from their assigned roles only: the student reader judges ordinary serialized-reading appeal, the novelist judges structure, prose, characterization, and genre craft, and the social elite judges power logic, human relations, institutional procedure, risk, and evidence credibility.
- Zhuque reviewers must not be influenced by conversation context, previous revision rounds, user expectations, work already spent, or any desire to pass the chapter. If a role-critical flaw remains, that reviewer must score honestly below the pass line or withhold "continue".
- If any Zhuque reviewer asks to revise the chapter, revise plot content, or recreate the plot, produce a revision proposal for the user first. Do not formally edit正文 or sync libraries until the user confirms the proposal.
- If outline-level Zhuque review asks to revise the outline, revise plot content, or recreate the chapter direction, produce an outline revision proposal for the user first. User confirmation is required before changing the outline, syncing affected libraries, or drafting正文.
- Zhuque-driven revisions may not overturn established settings, fixed scene rules, core character motives, timeline, or already-written facts.
- After every user-confirmed outline revision, rerun information-boundary checks, chapter-focus checks, and outline-level Zhuque three-review. Repeat proposal, confirmation, revision, and recheck until the outline gate passes.
- After every user-confirmed revision, rerun poison-point detection, de-AI polishing checks, information-boundary checks, and Zhuque three-review. Repeat proposal, confirmation, revision, and recheck until all gates pass.
- After user-confirmed revisions pass review, sync all affected story libraries and verify they match the revised正文 before continuing.
- Every Zhuque review or recheck shown to the user must include the fixed report structure: overall verdict, handling recommendation, preserved boundaries, chapter emotion type, emotion-specific trigger status, student reader score, novelist score, social elite score, emotion scores when triggered, main issues, revision proposal, and what the user must judge next.

## Required Post-Chapter Updates

This is a hard blocking rule, not a reminder: after a chapter is finalized into `正文/` or after any substantial revision to an existing正文 chapter, immediately update the story libraries and run the post-chapter library inspection before doing anything that advances the next chapter. Do not answer "next step is the next outline/chapter" until this sync and inspection are complete or explicitly reported as blocked.

After writing, finalizing, or substantially revising a chapter, update:

- `09_剧情摘要库/卷一摘要.md`
- `01_人物列表库/人物关系变化.md`
- `10_技能库/00_技能总表.md`
- `10_技能库/技能成长记录.md`
- `05_重要物品库/重要物品总表.md`
- `07_伏笔库/伏笔总表.md`
- `06_大纲细纲库/剧情走向推演记录.md`
- `08_更新记录/重构决策记录.md`
- `12_专项复盘库/` when romance stage, evidence logic, supporting-character agency, or antagonist agency changes.
- `13_叙事视角库/` when POV, focus, or deliberate omissions change.
- `14_掌握信息库/` when key information is gained, hidden, exposed, misread, transferred, or when an information leak is fixed.
- `15_感情关系库/` when chapter emotion type is recorded, emotion is deferred, emotional relationships change, second leads / rivals / family pressure / marriage pressure / loyalty conflict appear, or emotion-specific scoring is triggered.
- `08_更新记录/章节更新日志.md`

Then run `.agent/workflows/章节后资料库巡检.md`. If the inspection finds missing sync, conflicting facts, stale summaries, stale relationship / skill / object / foreshadowing / POV / information-boundary / emotion-library records, fix those libraries and rerun the inspection. Only after the inspection is clean may you generate the next outline, write the next chapter, publish, or say the next creative step can begin.

If a conflict cannot be fixed safely, record it in `08_更新记录/待修问题.md`.


