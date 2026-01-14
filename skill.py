#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Claude Code Skill: 科技翻译 (Tech Translator)
Bidirectional English-Chinese Scientific/Technical Translation

This skill provides comprehensive translation capabilities for scientific and
technical content in both directions:
- English to Chinese (EN->ZH / 英译汉)
- Chinese to English (ZH->EN / 汉译英)

Features:
- Bidirectional terminology management with glossary support
- Complex sentence analysis and processing
- Metaphor and cultural adaptation
- Proper noun handling (person names, place names, organizations)
- MCP web search integration for terminology lookup
- Quality assurance with automated checking
- Academic English style for ZH->EN translation

Author: Translation Team
Version: 2.0.0
"""

import json
import re
import asyncio
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from enum import Enum
import yaml


class TranslationMode(Enum):
    ACCURATE = "accurate"
    FLUENT = "fluent"
    BALANCED = "balanced"


class TranslationDirection(Enum):
    EN_TO_ZH = "en-zh"
    ZH_TO_EN = "zh-en"
    AUTO = "auto"


class ConfidenceLevel(Enum):
    HIGH = 0.9
    MEDIUM = 0.7
    LOW = 0.5
    UNKNOWN = 0.0


@dataclass
class TranslationSegment:
    """A segment of text to be translated."""
    source: str
    translated: str = ""
    segment_type: str = "text"
    terminology_used: List[Dict] = field(default_factory=list)
    confidence: float = 0.0
    needs_review: bool = False
    flagged_issues: List[str] = field(default_factory=list)


@dataclass
class TermEntry:
    """A terminology entry."""
    source_term: str
    target_term: str
    domain: str = ""
    part_of_speech: str = ""
    notes: str = ""
    confidence: float = 1.0
    approved: bool = True


@dataclass
class ProperNounEntry:
    """A proper noun entry."""
    source: str
    target: str
    noun_type: str  # person, place, organization, brand, product
    pinyin: str = ""  # Optional pinyin for names


class TerminologyDatabase:
    """Manage terminology glossary with bidirectional support."""

    def __init__(self):
        # Bidirectional terminology storage
        # en_zh: English -> Chinese
        # zh_en: Chinese -> English
        self.terms_en_zh: Dict[str, TermEntry] = {}
        self.terms_zh_en: Dict[str, TermEntry] = {}
        self.proper_nouns_en_zh: Dict[str, ProperNounEntry] = {}
        self.proper_nouns_zh_en: Dict[str, ProperNounEntry] = {}

    def load_from_dict(self, data: Dict[str, Any], direction: str = "en-zh"):
        """Load terminology from dictionary.

        Args:
            data: Dictionary containing terminology data
            direction: Translation direction ("en-zh" or "zh-en")
        """
        if direction == "en-zh":
            # Load EN->ZH terminology
            for source, target in data.get("terminology_en_zh", data.get("terminology", {})).items():
                self.terms_en_zh[source.lower()] = TermEntry(
                    source_term=source,
                    target_term=target,
                    domain="general"
                )

            # Load person names (EN->ZH)
            for source, target in data.get("person_names", {}).items():
                self.proper_nouns_en_zh[source] = ProperNounEntry(
                    source=source,
                    target=target,
                    noun_type="person"
                )

            # Load place names (EN->ZH)
            for source, target in data.get("place_names", {}).items():
                self.proper_nouns_en_zh[source] = ProperNounEntry(
                    source=source,
                    target=target,
                    noun_type="place"
                )

            # Load organizations (EN->ZH)
            for source, target in data.get("organizations", {}).items():
                self.proper_nouns_en_zh[source] = ProperNounEntry(
                    source=source,
                    target=target,
                    noun_type="organization"
                )

            # Load brands and products (EN->ZH)
            for source, target in data.get("brands_products", {}).items():
                self.proper_nouns_en_zh[source] = ProperNounEntry(
                    source=source,
                    target=target,
                    noun_type="brand"
                )

        elif direction == "zh-en":
            # Load ZH->EN terminology
            for source, target in data.get("terminology_zh_en", {}).items():
                self.terms_zh_en[source] = TermEntry(
                    source_term=source,
                    target_term=target,
                    domain="general"
                )

            # Load person names (ZH->EN - pinyin)
            for source, target in data.get("person_names_zh_en", {}).items():
                self.proper_nouns_zh_en[source] = ProperNounEntry(
                    source=source,
                    target=target,
                    noun_type="person"
                )

            # Load place names (ZH->EN)
            for source, target in data.get("place_names_zh_en", {}).items():
                self.proper_nouns_zh_en[source] = ProperNounEntry(
                    source=source,
                    target=target,
                    noun_type="place"
                )

            # Load organizations (ZH->EN)
            for source, target in data.get("organizations_zh_en", {}).items():
                self.proper_nouns_zh_en[source] = ProperNounEntry(
                    source=source,
                    target=target,
                    noun_type="organization"
                )

    def lookup_term(self, term: str, direction: str = "en-zh") -> Optional[TermEntry]:
        """Look up a term in the glossary.

        Args:
            term: Term to look up
            direction: Translation direction
        """
        if direction == "en-zh":
            return self.terms_en_zh.get(term.lower())
        else:
            return self.terms_zh_en.get(term)

    def lookup_proper_noun(self, noun: str, direction: str = "en-zh") -> Optional[ProperNounEntry]:
        """Look up a proper noun.

        Args:
            noun: Proper noun to look up
            direction: Translation direction
        """
        if direction == "en-zh":
            return self.proper_nouns_en_zh.get(noun)
        else:
            return self.proper_nouns_zh_en.get(noun)

    def add_term(self, term: TermEntry, direction: str = "en-zh"):
        """Add a new term to the glossary.

        Args:
            term: Term entry to add
            direction: Translation direction
        """
        if direction == "en-zh":
            self.terms_en_zh[term.source_term.lower()] = term
        else:
            self.terms_zh_en[term.source_term] = term

    def export_to_json(self, direction: str = "en-zh") -> str:
        """Export glossary to JSON format.

        Args:
            direction: Translation direction
        """
        terms = self.terms_en_zh if direction == "en-zh" else self.terms_zh_en
        return json.dumps({
            "terms": {
                k: {
                    "source": v.source_term,
                    "target": v.target_term,
                    "domain": v.domain
                }
                for k, v in terms.items()
            }
        }, ensure_ascii=False, indent=2)


class MetaphorProcessor:
    """Handle metaphors and cultural adaptations bidirectionally."""

    def __init__(self):
        # EN->ZH metaphors
        self.metaphors_en_zh = {
            "time is money": "时间就是金钱",
            "data pipeline": "数据管道",
            "knowledge graph": "知识图谱",
            "neural network": "神经网络",
            "deep learning": "深度学习",
            "machine learning": "机器学习",
            "cloud computing": "云计算",
            "big data": "大数据",
            "digital transformation": "数字化转型",
            "information highway": "信息高速公路",
            "firewall": "防火墙",
            "virus": "病毒",
            "debug": "调试",
            "hack": "黑客",
            "blueprint": "蓝图",
            "backbone": "骨干网",
            "ecosystem": "生态系统",
            "leapfrog": "跨越式发展",
            "bottleneck": "瓶颈",
            "low-hanging fruit": "低垂的果实",
            "pain points": "痛点",
            "use cases": "用例",
            "best practices": "最佳实践",
            "deep dive": "深度剖析",
            "ramp up": "快速入门"
        }

        # ZH->EN metaphors (reverse mapping with cultural adaptation)
        self.metaphors_zh_en = {
            "时间就是金钱": "time is money",
            "数据管道": "data pipeline",
            "知识图谱": "knowledge graph",
            "神经网络": "neural network",
            "深度学习": "deep learning",
            "机器学习": "machine learning",
            "云计算": "cloud computing",
            "大数据": "big data",
            "数字化转型": "digital transformation",
            "信息高速公路": "information superhighway",
            "防火墙": "firewall",
            "蓝图": "blueprint",
            "生态系统": "ecosystem",
            "瓶颈": "bottleneck",
            "痛点": "pain points",
            "最佳实践": "best practices",
            "深度剖析": "in-depth analysis"
        }

    def detect_metaphor(self, text: str, direction: str = "en-zh") -> List[Tuple[str, str]]:
        """Detect metaphors in text.

        Args:
            text: Text to analyze
            direction: Translation direction
        """
        metaphors = self.metaphors_en_zh if direction == "en-zh" else self.metaphors_zh_en
        detected = []
        for source, target in metaphors.items():
            if source.lower() in text.lower():
                detected.append((source, target))
        return detected

    def translate_with_metaphor_handling(self, text: str, direction: str = "en-zh") -> str:
        """Translate text with proper metaphor handling.

        Args:
            text: Text to translate
            direction: Translation direction
        """
        metaphors = self.metaphors_en_zh if direction == "en-zh" else self.metaphors_zh_en
        result = text
        for source, target in metaphors.items():
            pattern = re.compile(re.escape(source), re.IGNORECASE)
            result = pattern.sub(target, result)
        return result


class ProperNounHandler:
    """Handle proper nouns bidirectionally with transliteration support."""

    def __init__(self):
        self.pinyin_map = {}  # Character to pinyin mapping

        # EN->ZH translations
        self.known_en_zh = {
            # Organizations
            "Google": "谷歌",
            "Microsoft": "微软",
            "Apple": "苹果公司",
            "Amazon": "亚马逊",
            "Meta": "Meta公司",
            "OpenAI": "OpenAI公司",
            "DeepMind": "DeepMind公司",
            "Stanford University": "斯坦福大学",
            "MIT": "麻省理工学院",
            "Harvard University": "哈佛大学",
            "University of Toronto": "多伦多大学",
            # Places
            "Silicon Valley": "硅谷",
            "San Francisco": "旧金山",
            "New York": "纽约",
            "Los Angeles": "洛杉矶",
            "Seattle": "西雅图",
            "Boston": "波士顿",
            "Pittsburgh": "匹兹堡",
            "London": "伦敦",
            "Tokyo": "东京",
            "Beijing": "北京",
            "Shanghai": "上海",
            "Shenzhen": "深圳",
            "Hong Kong": "香港",
            "Taiwan": "台湾",
            "Toronto": "多伦多"
        }

        # ZH->EN translations
        self.known_zh_en = {
            # Organizations
            "谷歌": "Google",
            "微软": "Microsoft",
            "苹果公司": "Apple",
            "亚马逊": "Amazon",
            "Meta公司": "Meta",
            "OpenAI公司": "OpenAI",
            "斯坦福大学": "Stanford University",
            "麻省理工学院": "MIT",
            "哈佛大学": "Harvard University",
            "多伦多大学": "University of Toronto",
            # Places
            "硅谷": "Silicon Valley",
            "旧金山": "San Francisco",
            "纽约": "New York",
            "洛杉矶": "Los Angeles",
            "西雅图": "Seattle",
            "波士顿": "Boston",
            "伦敦": "London",
            "东京": "Tokyo",
            "北京": "Beijing",
            "上海": "Shanghai",
            "深圳": "Shenzhen",
            "香港": "Hong Kong",
            "台湾": "Taiwan"
        }

    def translate_person_name(self, name: str, direction: str = "en-zh") -> str:
        """Translate a person name using pinyin.

        Args:
            name: Name to translate
            direction: Translation direction
        """
        if direction == "en-zh":
            # For English names, use conventional Chinese translation
            known_names = {
                "Alan Turing": "艾伦·图灵",
                "Geoffrey Hinton": "杰弗里·辛顿",
                "Yann LeCun": "杨立昆",
                "Andrew Ng": "吴恩达",
                "Sam Altman": "萨姆·奥尔特曼",
                "Elon Musk": "埃隆·马斯克",
                "Jeff Bezos": "杰夫·贝佐斯",
                "Bill Gates": "比尔·盖茨",
                "Steve Jobs": "史蒂夫·乔布斯",
                "Mark Zuckerberg": "马克·扎克伯格"
            }
            if name in known_names:
                return known_names[name]
            return self._to_pinyin(name)
        else:
            # For Chinese names, convert to pinyin
            return self._to_pinyin(name)

    def _to_pinyin(self, text: str) -> str:
        """Convert Chinese text to pinyin representation.

        In production, use pypinyin library for accurate conversion.
        This is a simplified placeholder.
        """
        # Basic pinyin conversion placeholder
        # In production, use: import pypinyin; pypinyin.pinyin(text)
        return text

    def handle_proper_noun(self, noun: str, noun_type: str, direction: str = "en-zh") -> Tuple[str, bool]:
        """
        Handle a proper noun bidirectionally.

        Args:
            noun: Proper noun to translate
            noun_type: Type of proper noun (person, place, organization, brand)
            direction: Translation direction

        Returns:
            Tuple of (translated_noun, was_modified)
        """
        if direction == "en-zh":
            if noun in self.known_en_zh:
                return self.known_en_zh[noun], True
        else:
            if noun in self.known_zh_en:
                return self.known_zh_en[noun], True

        return noun, False


class SentenceProcessor:
    """Process complex sentences bidirectionally for translation."""

    def __init__(self):
        self.passive_indicators = [
            "is", "are", "was", "were", "been", "being",
            "is being", "are being", "was being", "were being"
        ]

        # Academic connectors for ZH->EN translation
        self.academic_connectors = {
            "此外": "Furthermore",
            "另外": "Additionally",
            "Moreover": "Moreover",
            "然而": "However",
            "但是": "However",
            "相反": "In contrast",
            "因此": "Therefore",
            "所以": "Thus",
            "导致": "Consequently",
            "由于": "Due to",
            "因为": "Because",
            "首先": "First",
            "其次": "Second",
            "最后": "Finally",
            "总之": "In conclusion",
            "综上所述": "In summary"
        }

    def split_into_sentences(self, text: str) -> List[str]:
        """Split text into sentences."""
        sentences = re.split(r'(?<=[.!?])\s+', text)
        return [s.strip() for s in sentences if s.strip()]

    def analyze_sentence_structure(self, sentence: str, direction: str = "en-zh") -> Dict[str, Any]:
        """Analyze the structure of a sentence.

        Args:
            sentence: Sentence to analyze
            direction: Translation direction
        """
        analysis = {
            "has_passive": self._detect_passive(sentence),
            "has_long_clause": self._detect_long_clause(sentence),
            "conjunctions": self._find_conjunctions(sentence),
            "estimated_length": len(sentence.split()),
            "direction": direction
        }

        if direction == "zh-en":
            analysis["has_academic_connectors"] = self._detect_academic_connectors(sentence)

        return analysis

    def _detect_passive(self, sentence: str) -> bool:
        """Detect if sentence uses passive voice."""
        sentence_lower = sentence.lower()
        for indicator in self.passive_indicators:
            if f" {indicator} " in sentence_lower or sentence_lower.endswith(f" {indicator}"):
                return True
        return False

    def _detect_long_clause(self, sentence: str) -> bool:
        """Detect if sentence has long subordinate clauses."""
        comma_count = sentence.count(',')
        relative_pronouns = ["which", "that", "who", "whom", "whose"]
        has_relative = any(f" {p} " in sentence.lower() for p in relative_pronouns)
        return comma_count > 2 or (comma_count > 0 and has_relative)

    def _find_conjunctions(self, sentence: str) -> List[str]:
        """Find conjunctions in sentence."""
        conjunctions = [
            "and", "but", "or", "nor", "for", "yet", "so",
            "however", "therefore", "although", "because", "since",
            "while", "when", "where", "how", "why"
        ]
        found = []
        sentence_lower = sentence.lower()
        for c in conjunctions:
            if f" {c} " in sentence_lower:
                found.append(c)
        return found

    def _detect_academic_connectors(self, sentence: str) -> List[str]:
        """Detect Chinese academic connectors in text (for ZH->EN)."""
        found = []
        for cn_connector in self.academic_connectors:
            if cn_connector in sentence:
                found.append(cn_connector)
        return found

    def should_use_passive_voice(self, direction: str = "en-zh") -> bool:
        """Determine if passive voice should be used in translation.

        For ZH->EN academic writing, passive voice is preferred.
        """
        return direction == "zh-en"


class TechTranslatorSkill:
    """
    Main class for the Tech Translation Skill.

    This skill provides comprehensive bidirectional translation
    capabilities for scientific and technical content:
    - English to Chinese (EN->ZH / 英译汉)
    - Chinese to English (ZH->EN / 汉译英)
    """

    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.mode = TranslationMode(self.config.get("translation_mode", "accurate"))
        self.direction = TranslationDirection(self.config.get("direction", "auto"))
        self.terminology_db = TerminologyDatabase()
        self.metaphor_processor = MetaphorProcessor()
        self.proper_noun_handler = ProperNounHandler()
        self.sentence_processor = SentenceProcessor()

        # Load default terminology (both directions)
        self._load_default_terminology()

    def _load_default_terminology(self):
        """Load default terminology from embedded data (bidirectional)."""
        # EN->ZH terminology
        default_terms_en_zh = {
            "terminology_en_zh": {
                "machine learning": "机器学习",
                "deep learning": "深度学习",
                "neural network": "神经网络",
                "reinforcement learning": "强化学习",
                "natural language processing": "自然语言处理",
                "large language model": "大语言模型",
                "transformer": "Transformer模型",
                "attention mechanism": "注意力机制",
                "fine-tuning": "微调",
                "artificial intelligence": "人工智能",
                "software engineering": "软件工程",
                "cloud computing": "云计算",
                "big data": "大数据",
                "data mining": "数据挖掘",
                "API": "API",
                "microservices": "微服务",
                "DevOps": "DevOps",
                "continuous integration": "持续集成",
                "continuous deployment": "持续部署",
                "backend": "后端",
                "frontend": "前端",
                "algorithm": "算法",
                "database": "数据库"
            },
            "person_names": {
                "Alan Turing": "艾伦·图灵",
                "Geoffrey Hinton": "杰弗里·辛顿",
                "Yann LeCun": "杨立昆",
                "Andrew Ng": "吴恩达",
                "Sam Altman": "萨姆·奥尔特曼"
            },
            "place_names": {
                "Silicon Valley": "硅谷",
                "San Francisco": "旧金山",
                "New York": "纽约",
                "London": "伦敦",
                "Tokyo": "东京",
                "Beijing": "北京",
                "Shanghai": "上海",
                "Shenzhen": "深圳"
            },
            "organizations": {
                "Google": "谷歌",
                "Microsoft": "微软",
                "Apple": "苹果公司",
                "Amazon": "亚马逊",
                "OpenAI": "OpenAI公司",
                "DeepMind": "DeepMind公司",
                "Stanford University": "斯坦福大学",
                "MIT": "麻省理工学院"
            },
            "brands_products": {
                "ChatGPT": "ChatGPT",
                "GPT-4": "GPT-4",
                "Claude": "Claude",
                "TensorFlow": "TensorFlow",
                "PyTorch": "PyTorch",
                "Docker": "Docker",
                "Kubernetes": "Kubernetes"
            }
        }

        # ZH->EN terminology
        default_terms_zh_en = {
            "terminology_zh_en": {
                "机器学习": "machine learning",
                "深度学习": "deep learning",
                "神经网络": "neural network",
                "强化学习": "reinforcement learning",
                "自然语言处理": "natural language processing",
                "大语言模型": "large language model",
                "注意力机制": "attention mechanism",
                "微调": "fine-tuning",
                "人工智能": "artificial intelligence",
                "软件工程": "software engineering",
                "云计算": "cloud computing",
                "大数据": "big data",
                "数据挖掘": "data mining",
                "微服务": "microservices",
                "持续集成": "continuous integration",
                "持续部署": "continuous deployment",
                "后端": "backend",
                "前端": "frontend",
                "算法": "algorithm",
                "数据库": "database"
            }
        }

        # Load both directions
        self.terminology_db.load_from_dict(default_terms_en_zh, direction="en-zh")
        self.terminology_db.load_from_dict(default_terms_zh_en, direction="zh-en")

    def _detect_language(self, text: str) -> str:
        """Detect the language of the input text.

        Returns:
            "en" if English is dominant, "zh" if Chinese is dominant
        """
        # Simple heuristic: count Chinese characters vs ASCII
        chinese_chars = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
        total_chars = len(text)

        if total_chars == 0:
            return "en"

        chinese_ratio = chinese_chars / total_chars
        return "zh" if chinese_ratio > 0.3 else "en"

    def _get_translation_direction(self, text: str, direction: Optional[str]) -> str:
        """Determine the translation direction.

        Args:
            text: Text to translate
            direction: Explicit direction if provided

        Returns:
            Translation direction string ("en-zh" or "zh-en")
        """
        if direction:
            return direction

        # Auto-detect
        detected = self._detect_language(text)
        return "zh-en" if detected == "zh" else "en-zh"

    async def translate(
        self,
        text: str,
        context: Optional[str] = None,
        terminology: Optional[Dict] = None,
        direction: Optional[str] = None
    ) -> TranslationSegment:
        """
        Translate text bidirectionally (EN<->ZH).

        Args:
            text: Text to translate
            context: Additional context for translation
            terminology: Additional terminology to use
            direction: Translation direction ("en-zh", "zh-en", or "auto")

        Returns:
            TranslationSegment with translated text and metadata
        """
        # Determine translation direction
        actual_direction = self._get_translation_direction(text, direction)
        direction_label = "EN->ZH" if actual_direction == "en-zh" else "ZH->EN"

        # Load additional terminology if provided
        if terminology:
            self.terminology_db.load_from_dict(terminology, direction=actual_direction)

        # Process text
        result = text

        # Handle proper nouns first (based on direction)
        result = self._handle_proper_nouns(result, actual_direction)

        # Handle metaphors
        result = self.metaphor_processor.translate_with_metaphor_handling(result, actual_direction)

        # Process sentences
        sentences = self.sentence_processor.split_into_sentences(result)
        translated_sentences = []

        for sentence in sentences:
            # Analyze sentence structure
            analysis = self.sentence_processor.analyze_sentence_structure(sentence, actual_direction)

            # Translate the sentence (in real implementation, call LLM)
            translated = await self._translate_sentence(sentence, analysis, actual_direction)

            # Apply terminology
            translated = self._apply_terminology(translated, actual_direction)

            translated_sentences.append(translated)

        final_translation = " ".join(translated_sentences)

        # Create result
        segment = TranslationSegment(
            source=text,
            translated=final_translation,
            segment_type="text",
            terminology_used=[],
            confidence=0.85,
            needs_review=False,
            flagged_issues=[]
        )

        return segment

    async def _translate_sentence(
        self,
        sentence: str,
        analysis: Dict[str, Any],
        direction: str = "en-zh"
    ) -> str:
        """
        Translate a single sentence.

        In real implementation, this would call an LLM with the
        sentence and analysis to generate the translation.

        Args:
            sentence: Sentence to translate
            analysis: Sentence analysis results
            direction: Translation direction
        """
        # Placeholder: In production, call MiniMax M2.1 or other LLM
        # Mark based on direction
        if direction == "en-zh":
            return f"[ZH] {sentence}"  # Mark as Chinese translation
        else:
            return f"[EN] {sentence}"  # Mark as English translation

    def _handle_proper_nouns(self, text: str, direction: str = "en-zh") -> str:
        """Replace known proper nouns in text.

        Args:
            text: Text to process
            direction: Translation direction
        """
        proper_nouns = self.terminology_db.proper_nouns_en_zh if direction == "en-zh" else self.terminology_db.proper_nouns_zh_en
        for pn, entry in proper_nouns.items():
            # Simple replacement (in production, use more sophisticated matching)
            if pn in text:
                text = text.replace(pn, entry.target)
        return text

    def _apply_terminology(self, text: str, direction: str = "en-zh") -> str:
        """Apply terminology glossary to text.

        Args:
            text: Text to process
            direction: Translation direction
        """
        result = text
        terms = self.terminology_db.terms_en_zh if direction == "en-zh" else self.terminology_db.terms_zh_en
        for term, entry in terms.items():
            term_lower = term.lower() if direction == "en-zh" else term
            if term_lower in text.lower():
                # Use word boundaries for EN->ZH, direct match for ZH->EN
                if direction == "en-zh":
                    result = re.sub(
                        r'\b' + re.escape(term) + r'\b',
                        entry.target_term,
                        result,
                        flags=re.IGNORECASE
                    )
                else:
                    result = result.replace(term, entry.target_term)
        return result

    async def lookup_term_online(
        self,
        term: str,
        direction: str = "en-zh"
    ) -> Dict[str, Any]:
        """
        Look up a term online using MCP.

        This method integrates with MCP web search to find
        standard translations for unknown terms.

        Args:
            term: Term to look up
            direction: Translation direction
        """
        # Generate bidirectional search queries
        if direction == "en-zh":
            search_queries = [
                f"{term} 中文翻译",
                f"{term} standard Chinese translation",
                f"{term} 中文 术语"
            ]
        else:
            search_queries = [
                f"{term} English translation",
                f"{term} standard English term",
                f"{term} academic English expression"
            ]

        return {
            "term": term,
            "direction": direction,
            "queries": search_queries,
            "status": "ready_for_search",
            "note": "Use MCP Tavily to search for standard translations"
        }

    async def create_terminology_glossary(
        self,
        text: str,
        domain: str = "general",
        direction: str = "auto"
    ) -> Dict[str, Any]:
        """
        Create a terminology glossary from text.

        Extracts key terms and creates a glossary structure.

        Args:
            text: Source text to extract terms from
            domain: Domain context
            direction: Translation direction (auto-detected if "auto")
        """
        # Determine actual direction
        actual_direction = direction
        if direction == "auto":
            detected = self._detect_language(text)
            actual_direction = "zh-en" if detected == "zh" else "en-zh"

        # In production, use NLP to extract terms
        extracted_terms = []

        # Look for known terms in the appropriate dictionary
        terms = self.terminology_db.terms_en_zh if actual_direction == "en-zh" else self.terminology_db.terms_zh_en
        for term, entry in terms.items():
            search_term = term.lower() if actual_direction == "en-zh" else term
            if search_term in text.lower():
                extracted_terms.append({
                    "source": entry.source_term,
                    "target": entry.target_term,
                    "domain": entry.domain or domain
                })

        return {
            "glossary": extracted_terms,
            "total_terms": len(extracted_terms),
            "domain": domain,
            "direction": actual_direction
        }

    async def check_quality(
        self,
        source: str,
        translation: str,
        direction: str = "auto"
    ) -> Dict[str, Any]:
        """
        Check the quality of a translation.

        Args:
            source: Original source text
            translation: Translated text
            direction: Translation direction ("en-zh", "zh-en", or "auto")

        Returns:
            Quality report with scores and recommendations
        """
        # Determine direction
        actual_direction = self._get_translation_direction(source, direction)

        # Terminology consistency check
        term_score = self._check_terminology_consistency(source, translation, actual_direction)

        # Fluency check (placeholder)
        fluency_score = 85.0

        # Completeness check
        completeness_score = self._check_completeness(source, translation)

        # Overall score
        overall = (term_score + fluency_score + completeness_score) / 3

        # Generate direction-specific recommendations
        recommendations = self._generate_recommendations(term_score, fluency_score, actual_direction)

        return {
            "terminology_score": term_score,
            "fluency_score": fluency_score,
            "completeness_score": completeness_score,
            "overall_score": overall,
            "direction": actual_direction,
            "recommendations": recommendations
        }

    def _check_terminology_consistency(
        self,
        source: str,
        translation: str,
        direction: str = "en-zh"
    ) -> float:
        """Check terminology consistency.

        Args:
            source: Original source text
            translation: Translated text
            direction: Translation direction
        """
        # Count how many glossary terms are correctly translated
        matched = 0
        total = 0

        terms = self.terminology_db.terms_en_zh if direction == "en-zh" else self.terminology_db.terms_zh_en
        for term, entry in terms.items():
            search_term = term.lower() if direction == "en-zh" else term
            if search_term in source.lower():
                total += 1
                if entry.target_term in translation:
                    matched += 1

        return (matched / total * 100) if total > 0 else 100.0

    def _check_completeness(self, source: str, translation: str) -> float:
        """Check if all content was translated."""
        source_len = len(source.split())
        trans_len = len(translation.split())

        if trans_len >= source_len * 0.9:
            return 100.0
        elif trans_len >= source_len * 0.7:
            return 75.0
        else:
            return 50.0

    def _generate_recommendations(
        self,
        term_score: float,
        fluency_score: float,
        direction: str = "en-zh"
    ) -> List[str]:
        """Generate improvement recommendations.

        Args:
            term_score: Terminology consistency score
            fluency_score: Fluency score
            direction: Translation direction
        """
        recommendations = []

        if direction == "en-zh":
            if term_score < 90:
                recommendations.append("建议检查术语使用的一致性")

            if fluency_score < 80:
                recommendations.append("建议优化句子结构，使其更符合中文习惯")
        else:
            if term_score < 90:
                recommendations.append("Check terminology consistency")

            if fluency_score < 80:
                recommendations.append("Consider using more academic English expressions")

        if not recommendations:
            recommendations.append("翻译质量良好 / Translation quality is good")

        return recommendations


# Main entry point
async def main():
    """Main function for testing bidirectional translation."""
    skill = TechTranslatorSkill()

    print("=" * 60)
    print("科技翻译 Skill v2.0 - 双向翻译测试")
    print("Tech Translator Skill v2.0 - Bidirectional Translation Test")
    print("=" * 60)

    # Test EN->ZH translation
    print("\n【Test 1: English to Chinese (英译汉)】")
    en_text = "Machine learning is a subset of artificial intelligence."

    result_enzh = await skill.translate(en_text, direction="en-zh")

    print("Source (原文):", result_enzh.source)
    print("Translation (译文):", result_enzh.translated)
    print("Confidence:", result_enzh.confidence)

    # Test ZH->EN translation
    print("\n【Test 2: Chinese to English (汉译英)】")
    zh_text = "机器学习是人工智能的一个子领域。"

    result_zhen = await skill.translate(zh_text, direction="zh-en")

    print("Source (原文):", result_zhen.source)
    print("Translation (译文):", result_zhen.translated)
    print("Confidence:", result_zhen.confidence)

    # Test auto-detection
    print("\n【Test 3: Auto-detection (自动检测)】")
    auto_text = "深度学习是机器学习的一个重要分支。"

    result_auto = await skill.translate(auto_text, direction="auto")

    print("Source (原文):", result_auto.source)
    print("Translation (译文):", result_auto.translated)
    print("Confidence:", result_auto.confidence)

    # Create glossary
    print("\n【Test 4: Terminology Extraction (术语提取)】")
    glossary = await skill.create_terminology_glossary(en_text, domain="AI")
    print("Extracted terms:", json.dumps(glossary, ensure_ascii=False, indent=2))

    # Quality check
    print("\n【Test 5: Quality Check (质量检查)】")
    quality = await skill.check_quality(en_text, result_enzh.translated, direction="en-zh")
    print("Quality Report:", json.dumps(quality, ensure_ascii=False, indent=2))

    print("\n" + "=" * 60)
    print("测试完成 / Test Complete")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
