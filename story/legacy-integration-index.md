# 旧库融入索引

旧库已迁入：

```text
knowledge/legacy-00-17/
```

## 新架构下的调用顺序

1. 先看 `story/`：当前确认采用的设定、剧情、人物、技能、关系、伏笔。
2. 再看 `research/`：本轮需要的香药、药理、市井、官署、生活资料。
3. 若当前资料不足，再查 `knowledge/legacy-00-17/`。
4. 从旧库取出的内容，需要经过本轮剧情适配后，才能写入 `story/` 或 `research/`。
5. 正文只写场景、动作、对话、选择和后果，不把资料库术语直接搬进去。

## 旧库路径快捷表

| 想找内容 | 先看新目录 | 不够时查旧库 |
| --- | --- | --- |
| 全书主线 / 卷纲 | `story/plot/` | `knowledge/legacy-00-17/06_大纲细纲库/`、`09_剧情摘要库/` |
| 人物设定 | `story/characters/` | `knowledge/legacy-00-17/01_人物列表库/` |
| 人物动机 | `story/characters/`、`story/plot/` | `knowledge/legacy-00-17/17_人物动机库/` |
| 技能成长 | `story/skills/` | `knowledge/legacy-00-17/10_技能库/` |
| 感情关系 | `story/relationships/` | `knowledge/legacy-00-17/15_感情关系库/` |
| 势力 / 权谋 | `story/factions/` | `knowledge/legacy-00-17/02_势力设定库/`、`04_等级划分库/` |
| 地点 | `story/locations/` | `knowledge/legacy-00-17/03_地图库/` |
| 物品 | `story/items/` | `knowledge/legacy-00-17/05_重要物品库/` |
| 伏笔 | `story/foreshadowing/` | `knowledge/legacy-00-17/07_伏笔库/` |
| 信息边界 | `story/plot/`、`story/style/` | `knowledge/legacy-00-17/14_掌握信息库/`、`13_叙事视角库/` |
| 香药 / 市井 / 官署 / 古代生活 | `research/` | `knowledge/legacy-00-17/16_古代生活与典故库/` |
| 旧审核 / 旧复盘 | `logs/reviews/` | `knowledge/legacy-00-17/12_专项复盘库/`、`08_更新记录/` |

## 融入方式

旧库内容进入新架构时，不做整段搬运，采用“小块确认”：

- 只取本卷或本章用得上的部分。
- 改成当前故事需要的表达。
- 记录它进入了哪个新文件。
- 不让正文出现资料库腔、流程腔或边界提示。

