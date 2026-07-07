# 新架构创作流程

## 一句话原则

先用 `story/` 管故事，再用 `research/` 补真实感，草稿放 `drafts/`，定稿进 `book/`，旧库只在需要时从 `knowledge/legacy-00-17/` 调用。

## 每次创作一章

### 1. 定本章目标

先写清楚本章要让读者看到什么变化：

- 主线推进了什么？
- 女主多知道了什么，或误会了什么？
- 人物关系发生什么细微变化？
- 技能有没有练习、失败、升级或暴露限制？
- 结尾留下什么具体行动或危险？

记录位置：

```text
drafts/vol-01/chXXX/outline.md
```

### 2. 读取当前故事状态

优先看：

```text
story/plot/
story/characters/
story/skills/
story/relationships/
story/items/
story/foreshadowing/
story/style/
```

如果资料不够，再查：

```text
knowledge/legacy-00-17/
```

### 3. 补本章需要的资料

本章需要香药、市井、官署、药理、铺面、文书、衣食住行时，放入：

```text
research/
```

资料进入正文时，只取能改变冲突、选择、危险、关系或证据的一点，不整段讲知识。

### 4. 写细纲和草稿

细纲、试写、不同走向都放：

```text
drafts/vol-01/chXXX/
```

建议结构：

```text
outline.md
draft.md
revise-notes.md
discarded.md
```

### 5. 定稿

确认后的正文放入：

```text
book/vol-01/XXX_章节名.md
```

旧的 `正文/` 可以暂时保留为旧位置，不作为新架构首选出口。

### 6. 回写故事状态

定稿后，把真正发生的内容回写：

- 人物变化 → `story/characters/`
- 技能变化 → `story/skills/`
- 感情变化 → `story/relationships/`
- 物品变化 → `story/items/`
- 伏笔变化 → `story/foreshadowing/`
- 考据沉淀 → `research/`
- 修改记录 → `logs/`

## 写作时的轻流程

不需要每次都做很厚的报告。正常一章可以这样走：

```text
本章目标
→ 3-5 个故事走向选项
→ 选定方向
→ 查当前 story / research，不够再查旧库
→ 写细纲
→ 写草稿
→ 修改口吻和节奏
→ 定稿入 book
→ 回写 story / research / logs
```

## 正文风格提醒

- 不在正文里写“触发了什么规则 / 边界 / 闸门”。
- 不把人物写成执行流程的人。
- 沈令棠的谨慎要柔缓，不要太绝对、生硬。
- 女主技能慢慢长出来，不开局全能。
- 香药不是单独题材，要和药理、旧案、铺面、市井、人情、感情、权谋和背后组织连起来。

