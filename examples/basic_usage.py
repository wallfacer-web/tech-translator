#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
科技翻译技能 - 基础使用示例
"""

import asyncio
import json
from skill import TechTranslatorSkill


async def basic_translation():
    """基础翻译示例"""
    print("=" * 60)
    print("基础翻译示例")
    print("=" * 60)

    skill = TechTranslatorSkill()

    # 测试文本
    test_cases = [
        "Machine learning is a subset of artificial intelligence.",
        "Deep learning has revolutionized the field of computer vision.",
        "Neural networks are inspired by the human brain.",
        "Natural language processing enables machines to understand human language.",
        "The transformer architecture has become the foundation for large language models."
    ]

    for text in test_cases:
        result = await skill.translate(text)
        print(f"\n原文: {text}")
        print(f"译文: {result.translated}")
        print(f"置信度: {result.confidence:.2f}")


async def terminology_translation():
    """术语管理翻译示例"""
    print("\n" + "=" * 60)
    print("术语管理翻译示例")
    print("=" * 60)

    skill = TechTranslatorSkill()

    # 自定义术语表
    custom_terminology = {
        "terminology": {
            "foundation model": "基础模型",
            "emergent ability": "涌现能力",
            "chain of thought": "思维链",
            "few-shot learning": "少样本学习"
        }
    }

    text = "Foundation models exhibit emergent abilities that enable chain of thought reasoning."

    result = await skill.translate(text, terminology=custom_terminology)

    print(f"\n原文: {text}")
    print(f"译文: {result.translated}")

    # 创建术语表
    glossary = await skill.create_terminology_glossary(text, domain="AI")
    print(f"\n提取的术语:")
    print(json.dumps(glossary, ensure_ascii=False, indent=2))


async def proper_noun_translation():
    """专有名词翻译示例"""
    print("\n" + "=" * 60)
    print("专有名词翻译示例")
    print("=" * 60)

    skill = TechTranslatorSkill()

    test_cases = [
        "Geoffrey Hinton is a pioneer in deep learning.",
        "OpenAI developed ChatGPT based on GPT technology.",
        "Silicon Valley is the heart of the tech industry.",
        "Stanford University collaborates with Google on AI research."
    ]

    for text in test_cases:
        result = await skill.translate(text)
        print(f"\n原文: {text}")
        print(f"译文: {result.translated}")


async def quality_check_example():
    """质量检查示例"""
    print("\n" + "=" * 60)
    print("质量检查示例")
    print("=" * 60)

    skill = TechTranslatorSkill()

    source = "Machine learning is a subset of artificial intelligence. It uses statistical techniques to enable computers to learn from data."

    # 模拟翻译结果
    translation = "机器学习是人工智能的一个子集。它使用统计技术使计算机能够从数据中学习。"

    # 质量检查
    report = await skill.check_quality(source, translation)

    print(f"\n原文:\n{source}")
    print(f"\n译文:\n{translation}")
    print(f"\n质量报告:")
    print(f"  术语一致性: {report['terminology_score']:.1f}/100")
    print(f"  流畅性: {report['fluency_score']:.1f}/100")
    print(f"  完整性: {report['completeness_score']:.1f}/100")
    print(f"  综合得分: {report['overall_score']:.1f}/100")
    print(f"\n建议:")
    for rec in report['recommendations']:
        print(f"  - {rec}")


async def online_terminology_lookup():
    """在线术语查询示例"""
    print("\n" + "=" * 60)
    print("在线术语查询示例")
    print("=" * 60)

    skill = TechTranslatorSkill()

    # 查询未知术语
    unknown_terms = [
        "retrieval-augmented generation",
        "constitutional AI",
        "sparse attention"
    ]

    for term in unknown_terms:
        result = await skill.lookup_term_online(term)
        print(f"\n术语: {term}")
        print(f"搜索查询: {result['queries']}")
        print(f"状态: {result['status']}")


async def export_terminology():
    """导出术语表示例"""
    print("\n" + "=" * 60)
    print("导出术语表示例")
    print("=" * 60)

    skill = TechTranslatorSkill()

    # 导出术语表
    glossary_json = skill.terminology_db.export_to_json()

    print("\n术语表 (JSON格式):")
    print(glossary_json[:500] + "..." if len(glossary_json) > 500 else glossary_json)


async def main():
    """主函数"""
    print("\n科技翻译技能 - 使用示例")
    print("=" * 60)

    # 运行所有示例
    await basic_translation()
    await terminology_translation()
    await proper_noun_translation()
    await quality_check_example()
    await online_terminology_lookup()
    await export_terminology()

    print("\n" + "=" * 60)
    print("所有示例运行完成!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
