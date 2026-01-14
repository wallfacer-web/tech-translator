#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
科技翻译技能 - MCP集成示例
展示如何使用MCP Tavily进行在线术语查询
"""

import asyncio
import json
from skill import TechTranslatorSkill


class MCPEnabledTranslator:
    """支持MCP集成的翻译器"""

    def __init__(self):
        self.skill = TechTranslatorSkill()
        self.mcp_enabled = True

    async def translate_with_mcp_lookup(
        self,
        text: str,
        context: str = ""
    ) -> dict:
        """
        翻译时自动进行MCP查询

        当遇到未知术语时，自动使用MCP Tavily进行搜索
        """
        print("=" * 60)
        print("MCP集成翻译示例")
        print("=" * 60)

        # Step 1: 基本翻译
        result = await self.skill.translate(text, context=context)

        # Step 2: 检查是否有需要MCP查询的术语
        unknown_terms = await self._identify_unknown_terms(text)

        if unknown_terms:
            print(f"\n发现 {len(unknown_terms)} 个未知术语:")
            for term in unknown_terms:
                print(f"  - {term}")

            # Step 3: 使用MCP进行查询
            print("\n使用MCP进行在线查询...")
            mcp_results = await self._mcp_lookup_terms(unknown_terms)

            # Step 4: 应用查询结果
            for term, translation in mcp_results.items():
                if translation:
                    print(f"  {term} -> {translation}")

            return {
                "original_translation": result.translated,
                "mcp_lookups": mcp_results,
                "final_translation": self._apply_mcp_results(
                    result.translated,
                    mcp_results
                )
            }

        return {
            "original_translation": result.translated,
            "mcp_lookups": {},
            "final_translation": result.translated
        }

    async def _identify_unknown_terms(self, text: str) -> list:
        """识别未知术语"""
        # 在实际实现中，这会检查术语库
        # 这里使用一些示例术语
        potential_unknown = [
            "retrieval-augmented generation",
            "constitutional AI",
            "mixture of experts",
            "sparse transformer"
        ]

        found = []
        for term in potential_unknown:
            if term in text.lower():
                if not self.skill.terminology_db.lookup_term(term):
                    found.append(term)

        return found

    async def _mcp_lookup_terms(self, terms: list) -> dict:
        """
        使用MCP进行术语查询

        在实际实现中，这里会调用MCP Tavily进行网络搜索
        """
        results = {}

        for term in terms:
            # 模拟MCP搜索结果
            # 实际实现中会调用：
            # mcp_client.call_tool('tavily-search', query=f"{term} 中文翻译")

            search_results = {
                "retrieval-augmented generation": "检索增强生成",
                "constitutional AI": "宪法AI",
                "mixture of experts": "混合专家模型",
                "sparse transformer": "稀疏Transformer"
            }

            results[term] = search_results.get(term, None)

        return results

    def _apply_mcp_results(self, translation: str, mcp_results: dict) -> str:
        """应用MCP查询结果"""
        result = translation
        for term, translation_result in mcp_results.items():
            if translation_result:
                result = result.replace(
                    f"[ZH] {term}",
                    translation_result
                )
        return result


async def demonstrate_mcp_flow():
    """演示完整的MCP流程"""
    print("\n" + "=" * 60)
    print("MCP工作流演示")
    print("=" * 60)

    translator = MCPEnabledTranslator()

    # 测试文本
    test_text = """
    Retrieval-augmented generation (RAG) is a technique that combines
    retrieval-based methods with generative models. Constitutional AI
    is an approach to aligning AI systems with human intentions.
    The mixture of experts architecture allows for more efficient
    computation by selectively activating different network components.
    """

    result = await translator.translate_with_mcp_lookup(test_text)

    print(f"\n原文:\n{test_text}")
    print(f"\n原始翻译:\n{result['original_translation']}")
    print(f"\nMCP查询结果:")
    for term, translation in result['mcp_lookups'].items():
        print(f"  {term} -> {translation}")

    print(f"\n最终翻译:\n{result['final_translation']}")


async def main():
    """主函数"""
    print("\n科技翻译技能 - MCP集成示例")
    print("=" * 60)
    print("注意: 此示例需要配置MCP Tavily服务器才能真正执行网络搜索")
    print("=" * 60)

    await demonstrate_mcp_flow()


if __name__ == "__main__":
    asyncio.run(main())
