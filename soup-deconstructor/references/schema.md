# 海龟汤 JSON Schema 参考（含末日三问）

## 顶层结构

```json
{
  "soup_id": {
    "title": "标题",
    "difficulty": "简单 | 中等 | 困难",
    "soup_face": "汤面描述（悬疑感，不暴露真相）",
    "truth": "汤底客观真相（精炼完整）",
    "victory_narrative": "通关寄语（文学性，20-30字）",
    "doomsday_three": {
      "normal_world": true,
      "human_protagonist": true,
      "anyone_dead": true
    },
    "core_clues": ["clue_1", "clue_2", "clue_3"],
    "clues": {
      "clue_1": {
        "name": "线索名称",
        "trigger_condition": "玩家猜测了……"
      },
      "clue_2": {
        "name": "线索名称",
        "trigger_condition": "玩家意识到了……"
      },
      "clue_3": {
        "name": "线索名称",
        "trigger_condition": "玩家准确指出了……"
      }
    }
  }
}
```

## 字段说明

### soup_id（顶层键）
- 格式：`{genre}_{3位序号}`，如 `hospital_001`、`mansion_003`
- genre 取汤底关键词或场景词，小写英文
- 序号从 001 起，同一类型按顺序累加

### title
- 中文，5 字以内
- 本身带有悬念感，不要是完整句

### difficulty
- 简单：2–4 个转折点，直觉可猜
- 中等：3–4 个转折点，需一定推理
- 困难：5–6 个转折点，多重反转或高概念

### soup_face
- 玩家第一眼看到的信息
- 必须悬疑，不得出现谜底关键词
- 描述客观事实，无主观情感词

### truth
- 完整、客观、不带修辞
- 包含所有玩家必须推理出的核心信息
- 不冗余，每个信息点对应一个 clue

### victory_narrative
- 20–30 中文字符
- 文学性、氛围感，烘托整个故事的悲剧/诡异基调
- 句末可带感叹号或省略号

### doomsday_three（末日三问）

| 字段 | 类型 | 说明 |
|------|------|------|
| `normal_world` | boolean | `true` = 故事发生在正常现实世界；`false` = 含科幻/奇幻/超自然元素 |
| `human_protagonist` | boolean | `true` = 故事主角是人类；`false` = 主角是动物、物品或非人类存在 |
| `anyone_dead` | boolean | `true` = 故事中有人死亡；`false` = 无人死亡 |

**判定规则：**
- 三个字段必须全部填写，不可省略
- 依据 `truth`（汤底）判定，而非 `soup_face`（汤面）的表象
- 若存在任何超自然/科幻元素，`normal_world` 即为 `false`

### core_clues
- 数组，列出所有 clue_id
- 顺序对应推理链条的先后
- 复杂故事：5–6 个；简单故事：2–4 个

### clue trigger_condition 写法规范

| 类型 | 格式 |
|------|------|
| 事实猜测 | `玩家猜测了……（具体事实）` |
| 意识/发现 | `玩家意识到了……（隐藏设定）` |
| 精准指出 | `玩家准确指出了……（关键身份/地点/动机）` |

**反面示例（禁止）：**
```
"玩家猜对了凶手"           ← 模糊，未指出具体
"玩家发现真相"             ← 空洞，无法判断
"玩家意识到了他没死"       ← 泄露了完整真相
```

**正面示例（合规）：**
```
"玩家猜测了凶手是医生"
"玩家意识到了电梯从未到达顶层"
"玩家准确指出了被害人实际上还活着"
```

---

## 示例（含末日三问）

### 输入
> 男人在电梯里听到广播说"电梯停运"，于是他走出电梯，然后死了。

### 输出
```json
{
  "elevator_001": {
    "title": "停运广播",
    "difficulty": "简单",
    "soup_face": "男人在电梯里听到广播说电梯停运，于是他走出电梯，随后死亡。",
    "truth": "男人住在顶楼。电梯广播停运后，他走楼梯下楼，但在漆黑的楼梯间摔倒身亡。他本可以等电梯修好，或打电话求助，但他选择了走楼梯。",
    "victory_narrative": "一场关于傲慢与急躁的悲剧——他本可以等待，却选择了黑暗中的冒险。",
    "doomsday_three": {
      "normal_world": true,
      "human_protagonist": true,
      "anyone_dead": true
    },
    "core_clues": ["clue_1", "clue_2"],
    "clues": {
      "clue_1": {
        "name": "居住楼层",
        "trigger_condition": "玩家猜测了男人住在顶楼或高层"
      },
      "clue_2": {
        "name": "真实死因",
        "trigger_condition": "玩家意识到了男人死于楼梯间摔倒，而非电梯事故"
      }
    }
  }
}
```
