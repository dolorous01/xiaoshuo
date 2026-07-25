# 网文场景旁白与文风修订 Skill 来源

日期：2026-07-25

## 研究目标

为多智能体逐场景创作建立两份独立正文 Skill。剧情控制智能体从正式正文提取剧情流转；旁白负责写成中文网文场景；文风编辑负责把候选修成自然正文。两者不加载项目既有正式小说 Skill。

## 公开来源与采用机制

- `https://github.com/howells/fiction`：采用场景中的人物目标、阻力、变化，动作与反应顺序，以及“表达模式看密度、不把单次使用当错误”的编辑原则。
- `https://github.com/wgwtest/novel-writing`：采用分层上下文、近场正文优先、保护对白与具体质感、正式正文高于摘要的原则。
- `https://github.com/deland78/claude-writing-skills`：采用场景欲望、压力升级、局部转折、动作或物件触发微量背景，以及文风编辑与剧情编辑分工。
- `https://github.com/worldwonderer/oh-story-claudecode`：参考中文网文的可读性、动态场景、对白自然度和去报告腔方法；未采用其中禁词与数量门禁。
- `https://fanqienovel.com/writer/zone/article/7494160067952902169`：采用一件事可以跨章延续、章节不必当章结清的连载思路；不采用章章强卡点。
- `https://m.write.qq.com/portal/article/detail?CAID=18883665008418901`：采用“剧情干不能只润色句子，应通过人物特点、互动和故事层次补足”的判断。
- `https://reedsy.com/live/pacing-anna-bierhaus` 与 `https://reedsy.com/blog/guide/how-to-write-dialogue`：采用适时晚入早出、对白与动作节拍配合、不是每句都添加动作标签的原则。
- `https://www.chinawriter.com.cn/n1/2022/0921/c404027-32531050.html`：采用网文可同时容纳动态场景、生活铺陈和快慢节奏，不把“快”误解为只写短句。

## 明确舍弃

- 固定感官数量、对白比例、句长和段长。
- 固定压缩百分比、每若干字一句重句。
- 禁词表和单词命中即修改。
- 每句对白必须推进主线。
- 每章必须悬念收尾。
- 把“只……不……”“不是……而是……”机械列为禁句；只在它们形成职责口号、合同条款或作者总结时修改。

## 本地成果

- `.codex/skills/webnovel-scene-narrator/`
- `.codex/skills/webnovel-prose-editor/`
