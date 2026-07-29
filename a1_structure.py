# a1_structure.py - Structure Analysis Agent
from LangSC import GPF
import json
import re

class StructureAnalyzer:
    def __init__(self):
        self.gpf = GPF("segment")

    def parse_sentence(self, sentence):
        try:
            result = self.gpf.Parse(sentence, Structure="POS")
            return json.loads(result)
        except Exception as e:
            print(f"Parse failed: {sentence}")
            return None

    #  修复：能识别非连续结构
    def identify_separable_patterns(self, sentence):
        parsed = self.parse_sentence(sentence)
        if not parsed:
            return []

        words = []
        pos_list = []
        for token in parsed:
            if "/" in token:
                w, p = token.split("/", 1)
                words.append(w)
                pos_list.append(p)
            else:
                words.append(token)
                pos_list.append("")

        patterns = []
        n = len(words)

        # 遍历所有动词
        for i in range(n):
            if pos_list[i] not in ["v", "vv"]:
                continue

            # 动词后面找插入词
            for j in range(i + 1, n):
                if words[j] not in ["个", "了", "次", "遍"] and pos_list[j] not in ["q", "mq", "u"]:
                    continue

                # 插入词后面找名词/形容词
                for k in range(j + 1, n):
                    if pos_list[k] in ["n", "a"]:
                        patterns.append({
                            "pattern": "v+insert+n/a",
                            "parts": [words[i], words[j], words[k]],
                            "full_word": words[i] + words[k],
                            "position": (i, j, k)
                        })
                        return patterns
        return patterns

    def analyze_structure(self, sentence):
        parsed = self.parse_sentence(sentence)
        if not parsed:
            return None

        return {
            "sentence": sentence,
            "tokens": parsed,
            "separable_patterns": self.identify_separable_patterns(sentence)
        }

    # 过滤非中文，彻底去掉路径乱码
    def has_chinese(self, text):
        return bool(re.search(r'[\u4e00-\u9fff]', text))

    def interactive_analyze(self):
        print("=== Sentence Structure Analyzer ===")
        print("Enter 'quit' to exit")
        print("-" * 50)

        while True:
            sentence = input("Enter sentence to analyze: ").strip()

            if sentence.lower() == "quit":
                print("Exiting analyzer...")
                break

            # 只处理中文，拒绝乱码
            if not self.has_chinese(sentence):
                print("⚠️ Please input Chinese sentence\n")
                continue

            result = self.analyze_structure(sentence)

            print("\nAnalysis Result:")
            print(f"Sentence: {result['sentence']}")
         
            print(f"Tokens: {'  '.join(result['tokens'])}")

            if result['separable_patterns']:
                print(f"\n Found separable pattern(s):")
                for p in result['separable_patterns']:
                    print(f"   Full word: {p['full_word']}")
                    print(f"   Parts: {p['parts']}")
            else:
                print("\n❌ No separable patterns found.")

            print("-" * 50)

if __name__ == "__main__":
    analyzer = StructureAnalyzer()
    analyzer.interactive_analyze()