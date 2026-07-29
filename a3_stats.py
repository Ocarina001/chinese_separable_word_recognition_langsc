
# a3_stats.py - Statistics Analysis Agent
# Analyzes separable word frequency and patterns, outputs JSONL

from LangSC import GPF
import json
from collections import defaultdict

class StatsAnalyzer:
    def __init__(self):
        self.gpf = GPF("segment")
        self.separable_stats = defaultdict(lambda: {
            'total_count': 0,
            'patterns': defaultdict(int),
            'example_sentences': []
        })
    
    def parse_sentence(self, sentence):
        """Parse sentence with POS tagging"""
        try:
            result = self.gpf.Parse(sentence, Structure="POS")
            return json.loads(result)
        except Exception:
            return None
    
    def extract_separable(self, sentence):
        """
        Extract separable words from sentence
        :param sentence: input sentence
        :return: list of separable word info
        """
        parsed = self.parse_sentence(sentence)
        if not parsed:
            return []
        
        separable_list = []
        tokens = []
        
        # 安全解析所有词
        for item in parsed:
            if '/' in item:
                word, pos = item.split('/', 1)
                tokens.append((word, pos))
            else:
                tokens.append((item, ''))
        
        # 找动词 + 插入成分 + 名词/形容词
        for i in range(len(tokens)):
            w1, pos1 = tokens[i]
            if pos1 not in ['v', 'vv', 'vi']:
                continue
            
            for j in range(i + 1, len(tokens)):
                w2, pos2 = tokens[j]
                if w2 not in ['个', '了', '次', '遍', '几', '两'] and pos2 not in ['q', 'mq', 'u']:
                    continue
                
                for k in range(j + 1, len(tokens)):
                    w3, pos3 = tokens[k]
                    if pos3 in ['n', 'ng', 'nr', 'ns', 'a', 'ad', 'an']:
                        separable_word = w1 + w3
                        pattern = f"{w1}+{w2}+{w3}"
                        separable_list.append({
                            'word': separable_word,
                            'pattern': pattern,
                            'parts': [w1, w2, w3]
                        })
        
        return separable_list
    
    def process_corpus(self, corpus_paths):
        """
        Process corpus files
        :param corpus_paths: list of corpus file paths
        """
        print(f"Processing corpus files...")
        total_lines = 0
        
        for path in corpus_paths:
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            total_lines += 1
                            separable_list = self.extract_separable(line)
                            for item in separable_list:
                                word = item['word']
                                pattern = item['pattern']
                                
                                self.separable_stats[word]['total_count'] += 1
                                self.separable_stats[word]['patterns'][pattern] += 1
                                if len(self.separable_stats[word]['example_sentences']) < 10:
                                    self.separable_stats[word]['example_sentences'].append(line[:100])
                            
                            if total_lines % 1000 == 0:
                                print(f"Processed {total_lines} lines...", end='\r')
            except Exception as e:
                print(f"Failed to process corpus {path}: {e}")
        
        print(f"\nCorpus processing complete! Total lines: {total_lines}")
    
    def export_jsonl(self, output_path):
        """
        Export statistics to JSONL format
        :param output_path: output file path
        """
        with open(output_path, 'w', encoding='utf-8') as f:
            for word, stats in self.separable_stats.items():
                record = {
                    'word': word,
                    'total_count': stats['total_count'],
                    'patterns': dict(stats['patterns']),
                    'example_sentences': stats['example_sentences']
                }
                f.write(json.dumps(record, ensure_ascii=False) + '\n')
        
        print(f"Statistics exported to {output_path}")

if __name__ == "__main__":
    # 语料库路径
    corpus_paths = [
        "d:\\语言结构计算大作业\\final(1)\\final\\corpus\\corpus1.txt",
        "d:\\语言结构计算大作业\\final(1)\\final\\corpus\\corpus2.txt"
    ]
    
    # 输出文件路径
    output_path = "separable_stats.jsonl"
    
    # 创建分析器并运行
    analyzer = StatsAnalyzer()
    analyzer.process_corpus(corpus_paths)
    analyzer.export_jsonl(output_path)
    
    print(f"\n✅ Done! Statistics saved to {output_path}")
