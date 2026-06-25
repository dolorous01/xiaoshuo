# Narration Filter

## Purpose

Remove narrator lines that explain the scene for the reader. Keep action, object, silence, dialogue, and consequence.

## High-Risk Patterns

Flag these unless they are natural character dialogue:

- `这说明...`
- `也就是说...`
- `显然...`
- `她意识到...`
- `他明白...`
- `事情并不简单`
- `空气中弥漫着紧张`
- `不是X，是Y`
- `这并非...而是...`
- `真正的目的...`
- `命运的齿轮...`
- Any sentence that only tells the reader what to think about the previous line.

## Fix Options

| Bad function | Better replacement |
| --- | --- |
| Explain motive | Show the next move the character chooses |
| Explain emotion | Show hand, breath, silence, object handling, changed address |
| Explain clue meaning | Add the physical clue and let a character react |
| Explain danger | Show blocked exits, watched names, delayed documents, changed witness |
| Explain relationship | Show one character leaving room, offering cover, or refusing to expose the other |

## Examples

Cut:

```text
不是偷证，是递信。也许还是逼她出门。
```

Replace with:

```text
库签还在原处，黑灰却压在签角。
青黛在门外低声道：“姑娘，门缝下有张纸。”
```

Cut:

```text
这说明萧怀瑾并不是真的想抓她，而是在试探她。
```

Replace with:

```text
萧怀瑾没有让人搜她的袖，只把供纸推回案边。
“苏姑娘可以不认。”他说，“但下一回，未必还有人替你关门。”
```

Cut:

```text
她意识到自己已经被卷入更大的阴谋。
```

Replace with:

```text
沈令棠把纸条折成两折，塞进药斗最底层。
药斗上写着“白芷”，她的指尖在那两个字上停了片刻。
```

## Final Pass

Before calling a chapter polished, scan for:

- explanation after dialogue
- summary after a strong image
- repeated "she realized / he understood" structure
- abstract emotional labels where behavior would work
- neat contrast sentences that sound like author commentary

If the sentence can be removed and the reader still understands the scene, remove it.
