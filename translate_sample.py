# -*- coding: utf-8 -*-
import asyncio
import json
import sys
import io

# Fix encoding for Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from skill import TechTranslatorSkill

async def translate_sample():
    skill = TechTranslatorSkill()

    # 示例科技文章
    article = '''Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed.

Geoffrey Hinton, often called the godfather of deep learning, has made groundbreaking contributions to neural network research. His work at the University of Toronto and later at Google has revolutionized how we understand machine learning.

Silicon Valley continues to be the epicenter of AI innovation. Companies like OpenAI, Google, and Microsoft are racing to develop more powerful large language models. The transformer architecture, introduced by Google researchers in 2017, has become the foundation for most modern AI systems.

Natural language processing enables machines to understand and generate human language. With the advent of GPT-4 and Claude, we are seeing unprecedented capabilities in text generation, translation, and reasoning.'''

    print('=' * 70)
    print('【原文】')
    print('=' * 70)
    print(article)

    print()
    print('=' * 70)
    print('【译文】')
    print('=' * 70)

    # 翻译
    result = await skill.translate(article.strip())
    print(result.translated)

    print()
    print('=' * 70)
    print('【术语提取】')
    print('=' * 70)

    # 创建术语表
    glossary = await skill.create_terminology_glossary(article.strip(), domain='AI')
    print(f'提取到 {glossary["total_terms"]} 个术语:')

    for term in glossary['glossary']:
        print(f'  {term["source"]} --> {term["target"]} ({term["domain"]})')

if __name__ == '__main__':
    asyncio.run(translate_sample())
