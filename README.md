# chinese_separable_word_recognition_langsc
# 基于 Lang-SC 语言结构分析框架的汉语离合词识别系统

离合词：汉语里，“洗澡”可以说成“洗个澡”，“帮忙”可以说成“帮个忙”——这种“动词”和“宾语”可以被拆开、插入其他成分的特殊双音节词，称为离合词。其核心结构可抽象为 **V + 插入成分 + N**。

本系统基于 Lang-SC（Language Structure Computing）框架，整合 GPF 结构分析、BCC 语料检索、统计挖掘与词汇数据库查询四大能力，实现对汉语离合词的自动识别、模式统计与交互式分析。

---

## 项目结构

```
language-structure-project/
├── a1_structure.py            # 结构分析 Agent：基于 GPF 进行分词、词性标注和离合词模式识别
├─ ─ a2_bcc.py                  # 语料检索 Agent：在 BCC 语料库中检索离合词使用实例
├── a3_stats.py                # 统计分析 Agent：批量处理语料，统计离合词频率与构词模式
├── a4_jss.py                  # 词汇数据库 Agent：离合词词典查询与验证
├── separable_stats.jsonl      # 运行 a3_stats.py 后生成，统计分析输出（JSONL 格式）
└── corpus/                    # 语料库文件（因版权不随仓分发）
    ├── corpus1.txt             
    └── corpus2.txt             
```

---

## 环境依赖

- **Python 3.x**
- **LangSC 框架**（已预装在 BCC 语料库平台中，无需额外安装）
- **BCC 语料库**（北京语言大学现代汉语语料库，本系统直接调用其接口进行语料检索）
- 标准库：`json`、`re`、`collections`

> **说明**：LangSC（Language Structure Computing）是 BCC 语料库配套的语言结构分析框架，由北京语言大学开发，已集成在 BCC 语料库平台中。本系统基于该框架的 GPF 分词与词性标注能力构建离合词识别规则。

---

## 模块说明

### 1. 结构分析 Agent (`a1_structure.py`)

核心类：`StructureAnalyzer`

基于 LangSC 的 GPF 模块，对输入句子进行分词和词性标注，通过规则匹配识别离合词结构。

**识别规则**：
1. 定位句中动词（POS 标签：`v` / `vv`）
2. 在动词后寻找插入成分（"个""了""次""遍"，POS：`q` / `mq` / `u`）
3. 在插入成分后寻找名词或形容词（POS：`n` / `a`）
4. 匹配模式：**V + Insertion + N/A** → 还原为离合词

**运行方式**：

```bash
python a1_structure.py
```

```
=== Sentence Structure Analyzer ===
Enter 'quit' to exit
--------------------------------------------------
Enter sentence to analyze: 他洗了个热水澡

Analysis Result:
Sentence: 他洗了个热水澡
Tokens:  他/r  洗/v  个/q  热水澡/n

 Found separable pattern(s):
   Full word: 洗澡
   Parts: ['洗', '个', '澡']
--------------------------------------------------
Enter sentence to analyze: quit
Exiting analyzer...
```

---

### 2. 语料检索 Agent (`a2_bcc.py`)

核心类：`BCCSearcher`

加载 BCC 语料库文本，提供关键词和模式检索功能，查找离合词的真实使用实例。

**主要方法**：

| 方法 | 说明 |
|------|------|
| `search(keyword, max_results)` | 按关键词检索，返回匹配句子列表 |
| `search_patterns(patterns, max_results)` | 按多个模式批量检索 |
| `interactive_search()` | 交互式检索，支持动态输入 |

**运行方式**：

```bash
python a2_bcc.py
```

```
=== BCC Corpus Search ===
Enter 'quit' or 'exit' to quit
Enter 'stats' to show corpus statistics
----------------------------------------
Enter keyword to search: 洗澡

Found 10 results for '洗澡':
1. 我每天都洗澡。
2. 他洗了个热水澡，感觉很舒服。
3. 洗澡可以促进血液循环。
4. 她洗了三次澡，终于把感冒洗好了。
5. ...
----------------------------------------
Enter keyword to search: quit
Exiting search...
```

---

### 3. 统计分析 Agent (`a3_stats.py`)

核心类：`StatsAnalyzer`

批量处理语料库，自动提取离合词并统计频率和构词模式，输出 JSONL 格式报告。

**统计维度**：
- 离合词总出现次数
- 构词模式分布（如"洗+个+澡""洗+了+澡"等）
- 典型例句（每个词最多保留 10 条）

**运行方式**：

```bash
python a3_stats.py
```

```
Processing corpus files...
Processed 1000 lines...
Processed 2000 lines...
...

Corpus processing complete! Total lines: 5230
Statistics exported to separable_stats.jsonl

✅ Done! Statistics saved to separable_stats.jsonl
```

---

### 4. 词汇数据库 Agent (`a4_jss.py`)

核心类：`JSSSearcher`

内置 20+ 常用离合词词典（见面、帮忙、操心、鞠躬、洗澡、睡觉、结婚、散步、聊天、跳舞、唱歌、吃饭、喝水、看书、写字、开车、打电话、看电视、听音乐、洗衣服等），提供词汇知识查询与验证。

**查询命令**：

| 命令 | 说明 | 示例 |
|------|------|------|
| `lookup <word>` | 查询离合词详情（词义、结构、频率、例句） | `lookup 洗澡` |
| `list` | 列出所有离合词 | `list` |
| `high` | 高频离合词列表 | `high` |
| `medium` | 中频离合词列表 | `medium` |
| `check <word>` | 验证某词是否为离合词 | `check 见面` |

**运行方式**：

```bash
python a4_jss.py
```

```
=== JSS Lexical Database Search ===
Commands:
  lookup <word>   - Look up word information
  list            - List all separable words
  high            - Show high frequency words
  medium          - Show medium frequency words
  check <word>    - Check if a word is separable
  quit            - Exit
--------------------------------------------------
Enter command: lookup 洗澡

📖 Word: 洗澡
🔍 Meaning: 用水洗身体
📐 Structure: verb-object
📊 Frequency: high
💡 Examples:
   1. 我每天都洗澡。
   2. 他洗了个热水澡。
   3. 她洗了三次澡。
--------------------------------------------------
Enter command: check 见面
✅ '见面' is a separable word

--------------------------------------------------
Enter command: quit
Exiting...
```

---

## 典型应用流程

```
输入句子
    │
    ▼
┌──────────────────┐
│ a1_structure.py   │  结构分析：分词 + 词性标注 + 模式匹配
│ 识别离合词模式     │  输出：{"full_word": "洗澡", "parts": ["洗","个","澡"]}
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ a2_bcc.py         │  语料检索：在 BCC 语料库中查找更多用例
│ 检索真实用例       │  输出：包含"洗澡"的句子列表
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ a3_stats.py       │  统计分析：批量处理整个语料库
│ 生成统计报告       │  输出：separable_stats.jsonl
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ a4_jss.py         │  词汇验证：查询词典确认词汇属性
│ 词汇知识查询       │  输出：词义、结构、频率、例句
└──────────────────┘
```

**示例场景**：分析"我跟他见过两次面"

1. `a1_structure.py` → 识别出 "见 + 两次 + 面"，还原为 **见面**
2. `a2_bcc.py` → 在语料库中检索"见面"的其他用例
3. `a3_stats.py` → 统计"见面"在语料库中的出现频率
4. `a4_jss.py` → 确认"见面"为高频动宾结构离合词

---

## 输出数据格式

`separable_stats.jsonl` 每行一个 JSON 对象：

```json
{
  "word": "洗澡",
  "total_count": 156,
  "patterns": {
    "洗+个+澡": 80,
    "洗+了+澡": 45,
    "洗+次+澡": 31
  },
  "example_sentences": [
    "他洗了个热水澡。",
    "我每天都洗澡。",
    "请你洗个澡再吃饭。"
  ]
}
```

---

## 设计理念

本系统遵循 Lang-SC 框架的核心思想：

1. **结构为核** —— 以“结构”作为自然语言与程序语言的共同内核，通过分词和词性标注（GPF）将非结构化文本转化为可分析的结构化数据（Token 序列），离合词识别基于对序列位置的定位和判断

2. **组合与聚合** —— 利用**组合关系**（动词后紧跟插入成分、再跟名词的位置序列）和**聚合关系**（词性类别，如 `v`、`q`、`n` 的标签集合）识别离合词模式，对应 `a1_structure.py` 中的规则匹配逻辑

3. **三平面分析** —— 
   - **形式平面**：识别 `V + Insertion + N` 的句法结构（`a1`）
   - **内容平面**：将“洗+个+澡”还原为离合词“洗澡”（`a4`）
   - **功能平面**：统计离合词在真实语料中的使用频率与分布（`a3`）

4. **多 Agent 协作** —— 四个独立智能体分工明确，协同完成“结构识别 → 语料检索 → 批量统计 → 词汇验证”的完整分析流水线
