# 科技翻译 Claude Code Skill v2.0

![Version](https://img.shields.io/badge/Version-2.0.0-blue)
![Language](https://img.shields.io/badge/Language-English--Chinese-green)

专业的英汉/汉英科技翻译技能 v2.0，支持：
- **英译汉 (EN->ZH)**：学术论文、技术文档、产品手册等英文内容翻译成中文
- **汉译英 (ZH->EN)**：中文技术内容翻译成学术英文

## v2.0 新功能

### 双向翻译支持
- **自动语言检测**：智能识别输入语言，自动选择翻译方向
- **手动指定方向**：可显式指定翻译方向 (`en-zh` 或 `zh-en`)
- **独立术语库**：分别维护 EN->ZH 和 ZH->EN 两套术语表
- **学术英文优化**：汉译英时使用学术写作风格（正式语态、学术连接词）

## 功能特性

### 1. 术语管理 (Terminology Management)

#### 双向术语库
- **EN->ZH 术语**：英文 → 中文标准译法
  - "machine learning" → "机器学习"
  - "neural network" → "神经网络"
  - "attention mechanism" → "注意力机制"
- **ZH->EN 术语**：中文 → 英文标准表达
  - "机器学习" → "machine learning"
  - "深度学习" → "deep learning"
  - "持续集成" → "continuous integration"

#### 术语优先级
- 翻译时优先使用术语库中的标准译法
- 支持加载用户自定义术语表（JSON 格式）
- 自动检测全文术语使用的一致性

### 2. 复杂句子处理 (Complex Sentence Processing)

#### EN->ZH 处理
- 长句分解：自动识别并分解长难句
- 被动语态转换：英文被动语态转换为中文主动语态
- 从句识别：正确处理定语从句、状语从句等复杂结构

#### ZH->EN 处理 (学术英文优化)
- 学术连接词转换：
  - "此外" → "Furthermore"
  - "因此" → "Therefore"
  - "然而" → "However"
- 被动语态优先：学术英文倾向使用被动语态
- 正式表达：使用学术写作风格的正式用语

### 3. 隐喻与文化适配 (Metaphor & Cultural Adaptation)

#### 双向隐喻处理
- **EN->ZH**：
  - "data pipeline" → "数据管道"
  - "knowledge graph" → "知识图谱"
  - "bottleneck" → "瓶颈"
- **ZH->EN**：
  - "知识图谱" → "knowledge graph"
  - "瓶颈" → "bottleneck"
  - "生态系统" → "ecosystem"

### 4. 专有名词处理 (Proper Noun Handling)

#### 人名翻译
- 优先使用约定俗成的译名
- 无标准译名时使用拼音音译
- 示例：
  - EN->ZH: "Geoffrey Hinton" → "杰弗里·辛顿"
  - ZH->EN: "吴恩达" → "Andrew Ng" (pinyin)

#### 地名翻译
- 使用官方或约定俗成的标准译名
- 示例：
  - EN->ZH: "Silicon Valley" → "硅谷"
  - ZH->EN: "北京" → "Beijing"

#### 组织机构翻译
- 使用官方中/英文名称
- 示例：
  - EN->ZH: "Stanford University" → "斯坦福大学"
  - ZH->EN: "麻省理工学院" → "MIT"

### 5. MCP 网络搜索集成 (MCP Web Search Integration)

当术语库中没有某术语时，可使用 MCP Tavily 进行网络搜索：

```python
# EN->ZH 搜索
search_queries = [
    "{term} 中文翻译",
    "{term} standard Chinese translation",
    "{term} 中文 术语"
]

# ZH->EN 搜索
search_queries = [
    "{term} English translation",
    "{term} standard English term",
    "{term} academic English expression"
]
```

### 6. 质量保障系统 (Quality Assurance)

- **术语一致性检查**：确保同一术语在全文译法一致
- **流畅性检查**：检查译文是否符合目标语言表达习惯
- **完整性检查**：确保所有内容都已翻译
- **评分系统**：生成翻译质量评分报告（中英文建议）

## 安装与使用

### 方式一：作为 Claude Code Skill 使用

1. 将整个 `tech-translation-skill` 文件夹复制到 Claude Code 的 skills 目录
2. 在 Claude Code 中直接调用

```markdown
# 英译汉
Use the tech-translator skill to translate this technical document from English to Chinese.

# 汉译英
Use the tech-translator skill to translate this Chinese research paper to academic English.

# 自动检测
Use tech-translator to translate this document.
```

### 方式二：作为 Python 模块使用

```python
import asyncio
from skill import TechTranslatorSkill

async def main():
    skill = TechTranslatorSkill()

    # 【英译汉】翻译文本
    result_enzh = await skill.translate(
        "Machine learning is transforming the technology industry.",
        direction="en-zh"
    )
    print("EN->ZH:", result_enzh.translated)

    # 【汉译英】翻译文本
    result_zhen = await skill.translate(
        "机器学习正在改变技术产业。",
        direction="zh-en"
    )
    print("ZH->EN:", result_zhen.translated)

    # 【自动检测】翻译
    result_auto = await skill.translate(
        "深度学习是机器学习的重要分支。",
        direction="auto"  # 自动检测为中文，使用汉译英
    )
    print("Auto:", result_auto.translated)

    # 创建术语表
    glossary = await skill.create_terminology_glossary(
        "Machine learning is a subset of AI.",
        domain="AI",
        direction="en-zh"
    )
    print(json.dumps(glossary, ensure_ascii=False))

    # 质量检查
    report = await skill.check_quality(
        source_text,
        translated_text,
        direction="en-zh"
    )
    print(report)

asyncio.run(main())
```

## 术语表示例

### 双向术语 JSON 格式

```json
{
  "terminology_en_zh": {
    "machine learning": "机器学习",
    "deep learning": "深度学习",
    "neural network": "神经网络"
  },
  "terminology_zh_en": {
    "机器学习": "machine learning",
    "深度学习": "deep learning",
    "神经网络": "neural network"
  },
  "person_names": {
    "Geoffrey Hinton": "杰弗里·辛顿"
  },
  "person_names_zh_en": {
    "杰弗里·辛顿": "Geoffrey Hinton"
  },
  "place_names": {
    "Silicon Valley": "硅谷"
  },
  "place_names_zh_en": {
    "硅谷": "Silicon Valley"
  },
  "organizations": {
    "Google": "谷歌"
  },
  "organizations_zh_en": {
    "谷歌": "Google"
  }
}
```

### CSV 格式

```csv
direction,source_term,target_term,domain,notes
en-zh,machine learning,机器学习,AI,Standard term
zh-en,机器学习,machine learning,AI,Standard term
en-zh,Geoffrey Hinton,杰弗里·辛顿,AI,Conventional name
```

## 配置文件

修改 `skill.yaml` 来自定义技能行为：

```yaml
translation_directions:
  en-zh:
    name: "英译汉 (English to Chinese)"
    description: "Translate from English to Simplified Chinese"
    default_style: "formal_chinese"
  zh-en:
    name: "汉译英 (Chinese to English)"
    description: "Translate from Simplified Chinese to English"
    default_style: "academic_english"

rules:
  translation_mode: "accurate"  # accurate/fluent/balanced
  auto_detect_language: true

  # 学术写作规则 (ZH->EN 专用)
  academic_writing_rules:
    use_formal_language: true
    prefer_passive_voice: true
    use_hedging_language: true

mcp_config:
  tavily:
    enabled: true
    use_cases_en_zh:
      - "搜索术语的中文标准译法"
    use_cases_zh_en:
      - "搜索术语的标准英文表达"
```

## 支持的领域

- 人工智能 & 机器学习
- 软件工程 & DevOps
- 云计算 & 云原生
- 数据科学与大数据
- 计算机科学
- 学术论文写作
- 技术文档本地化

## 翻译质量报告示例

```markdown
## 翻译质量报告

### 翻译方向: EN->ZH
### 整体评分: 91.7/100

| 评估项 | 得分 |
|--------|------|
| 术语一致性 | 95/100 |
| 流畅性 | 88/100 |
| 准确性 | 92/100 |

### 建议
1. 建议检查术语使用的一致性
2. 建议优化部分长句结构
```

## 与大语言模型的集成

本技能设计为与 MiniMax M2.1 或类似的大语言模型配合使用：

```python
async def _translate_sentence(self, sentence: str, analysis: Dict, direction: str) -> str:
    """
    使用 LLM 翻译单个句子（支持双向）
    """
    if direction == "en-zh":
        prompt = f"""
        Translate the following technical sentence from English to Chinese.
        Keep the following in mind:
        - Use standard Chinese technical terminology
        - Keep the sentence fluent and natural in Chinese
        - Maintain the original meaning and technical accuracy

        Sentence: {sentence}

        Translation:
        """
    else:  # zh-en
        prompt = f"""
        Translate the following technical sentence from Chinese to academic English.
        Keep the following in mind:
        - Use formal academic English expressions
        - Prefer passive voice when appropriate
        - Use academic connectors (Furthermore, Therefore, However, etc.)
        - Maintain the original meaning and technical accuracy

        Sentence: {sentence}

        Translation:
        """

    # 调用 LLM (MiniMax M2.1 或其他)
    translation = await llm.generate(prompt)
    return translation.strip()
```

## 最佳实践

1. **提供上下文**：翻译时提供相关背景信息，有助于生成更准确的译文

2. **指定翻译方向**：对于混合语言内容，建议显式指定翻译方向

3. **使用术语表**：对于专业文档，提前加载领域术语表可显著提高翻译质量

4. **分段处理**：长文档建议分段处理，每段 200-500 字为宜

5. **人工审校**：对于重要文档，建议进行人工审校

6. **汉译英注意事项**：
   - 使用学术连接词
   - 适当使用被动语态
   - 保持正式语气

## 文件结构

```
tech-translation-skill/
├── skill.json          # Skill 元数据 (v2.0 双向支持)
├── skill.yaml          # Skill 配置和规则 (双向术语)
├── skill.py            # 主要实现代码 (双向翻译逻辑)
├── README.md           # 本文档
└── examples/           # 使用示例
    ├── basic_usage.py
    └── mcp_integration.py
```

## 版本历史

### v2.0.0 (2025-01-02)
- ✨ **新增双向翻译支持**：英译汉 + 汉译英
- ✨ **自动语言检测**：智能识别输入语言
- ✨ **独立术语库**：分别维护两套术语表
- ✨ **学术英文优化**：汉译英时使用学术写作风格
- ✨ **学术连接词**：自动转换中文连接词为英文
- ✨ **双向专有名词**：支持人名、地名、机构名的双向翻译
- ✨ **方向感知质量检查**：生成中英文建议

### v1.0.0 (2025-01-02)
- 初始版本发布
- 支持基础英译汉功能
- 集成术语管理
- 支持 MCP 网络搜索
- 质量保障系统

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request 来改进这个技能！

## 参考资料

- [OmegaT - 开源计算机辅助翻译工具](https://omegat.org/)
- [Argos Translate - 离线翻译引擎](https://github.com/argosopentech/argos-translate)
- [LibreTranslate - 自托管翻译 API](https://libretranslate.com/)
- [OpenNMT - 神经机器翻译工具包](https://opennmt.net/)
