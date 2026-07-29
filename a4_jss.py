
# a4_jss.py - JSS Lexical Database Search Agent
# Searches Chinese lexical semantic database for separable words

class JSSSearcher:
    def __init__(self):
        # Common separable words dictionary
        self.separable_dict = {
            '见面': {'meaning': '彼此相见', 'structure': 'verb-object', 'frequency': 'high'},
            '帮忙': {'meaning': '帮助别人做事', 'structure': 'verb-object', 'frequency': 'high'},
            '操心': {'meaning': '费心考虑', 'structure': 'verb-object', 'frequency': 'high'},
            '鞠躬': {'meaning': '一种礼节', 'structure': 'verb-object', 'frequency': 'medium'},
            '洗澡': {'meaning': '用水洗身体', 'structure': 'verb-object', 'frequency': 'high'},
            '睡觉': {'meaning': '进入睡眠状态', 'structure': 'verb-object', 'frequency': 'high'},
            '结婚': {'meaning': '男女结合为夫妻', 'structure': 'verb-object', 'frequency': 'high'},
            '散步': {'meaning': '随便走走', 'structure': 'verb-object', 'frequency': 'medium'},
            '聊天': {'meaning': '闲谈', 'structure': 'verb-object', 'frequency': 'high'},
            '跳舞': {'meaning': '伴随音乐跳舞', 'structure': 'verb-object', 'frequency': 'medium'},
            '唱歌': {'meaning': '发出歌声', 'structure': 'verb-object', 'frequency': 'medium'},
            '吃饭': {'meaning': '进食', 'structure': 'verb-object', 'frequency': 'high'},
            '喝水': {'meaning': '摄入水分', 'structure': 'verb-object', 'frequency': 'high'},
            '看书': {'meaning': '阅读书籍', 'structure': 'verb-object', 'frequency': 'high'},
            '写字': {'meaning': '书写文字', 'structure': 'verb-object', 'frequency': 'medium'},
            '开车': {'meaning': '驾驶车辆', 'structure': 'verb-object', 'frequency': 'high'},
            '打电话': {'meaning': '使用电话通信', 'structure': 'verb-object', 'frequency': 'high'},
            '看电视': {'meaning': '观看电视节目', 'structure': 'verb-object', 'frequency': 'high'},
            '听音乐': {'meaning': '聆听音乐', 'structure': 'verb-object', 'frequency': 'high'},
            '洗衣服': {'meaning': '清洗衣物', 'structure': 'verb-object', 'frequency': 'high'}
        }
    
    def lookup(self, word):
        """
        Look up word information
        :param word: word to look up
        :return: word info dict or None
        """
        return self.separable_dict.get(word, None)
    
    def search_by_pattern(self, pattern_type):
        """
        Search words by pattern type
        :param pattern_type: 'verb-object', 'high', 'medium'
        :return: list of matching words
        """
        results = []
        for word, info in self.separable_dict.items():
            if info['structure'] == pattern_type or info['frequency'] == pattern_type:
                results.append(word)
        return results
    
    def get_all_separable(self):
        """Get all separable words"""
        return list(self.separable_dict.keys())
    
    def is_separable(self, word):
        """Check if word is a separable word"""
        return word in self.separable_dict
    
    def get_separable_info(self, word):
        """
        Get detailed information for a separable word
        :param word: separable word
        :return: detailed info dict
        """
        info = self.lookup(word)
        if info:
            return {
                'word': word,
                'meaning': info['meaning'],
                'structure': info['structure'],
                'frequency': info['frequency'],
                'examples': self._generate_examples(word)
            }
        return None
    
    def _generate_examples(self, word):
        """Generate example sentences for a word"""
        examples = {
            '见面': ["我们明天见面吧。", "他们好久没见面了。", "我跟他见过两次面。"],
            '帮忙': ["你能帮我个忙吗？", "他经常帮邻居的忙。", "请你帮个忙。"],
            '操心': ["这件事让我很操心。", "你别操心了。", "妈妈为孩子操碎了心。"],
            '鞠躬': ["他鞠了一个躬就走了。", "请向老师鞠个躬。", "他深深地鞠了一躬。"],
            '洗澡': ["我每天都洗澡。", "他洗了个热水澡。", "她洗了三次澡。"],
            '睡觉': ["我要睡觉了。", "请你睡个好觉。", "他睡了一觉。"],
            '结婚': ["他们结婚了。", "她结过一次婚。", "他们打算明年结婚。"]
        }
        return examples.get(word, [f"我{word}。", f"他正在{word}。", f"我们一起{word}吧。"])
    
    def interactive_search(self):
        """
        Interactive search function - allows dynamic input of words to query
        """
        print("=== JSS Lexical Database Search ===")
        print("Commands:")
        print("  lookup <word>   - Look up word information")
        print("  list            - List all separable words")
        print("  high            - Show high frequency words")
        print("  medium          - Show medium frequency words")
        print("  check <word>    - Check if a word is separable")
        print("  quit            - Exit")
        print("-" * 50)
        
        while True:
            command = input("Enter command: ").strip()
            
            if not command:
                continue
            
            parts = command.split()
            cmd = parts[0].lower()
            
            if cmd == 'quit':
                print("Exiting...")
                break
            
            elif cmd == 'lookup':
                if len(parts) < 2:
                    print("Usage: lookup <word>")
                    continue
                
                word = parts[1]
                info = self.get_separable_info(word)
                
                if info:
                    print(f"\n📖 Word: {info['word']}")
                    print(f"🔍 Meaning: {info['meaning']}")
                    print(f"📐 Structure: {info['structure']}")
                    print(f"📊 Frequency: {info['frequency']}")
                    print(f"💡 Examples:")
                    for i, example in enumerate(info['examples'], 1):
                        print(f"   {i}. {example}")
                else:
                    print(f"❌ '{word}' not found in the database")
            
            elif cmd == 'list':
                words = self.get_all_separable()
                print(f"\n📋 All separable words ({len(words)}):")
                for i, word in enumerate(sorted(words), 1):
                    print(f"   {i}. {word}")
            
            elif cmd == 'high':
                words = self.search_by_pattern('high')
                print(f"\n🔥 High frequency words ({len(words)}):")
                for i, word in enumerate(sorted(words), 1):
                    print(f"   {i}. {word}")
            
            elif cmd == 'medium':
                words = self.search_by_pattern('medium')
                print(f"\n⚡ Medium frequency words ({len(words)}):")
                for i, word in enumerate(sorted(words), 1):
                    print(f"   {i}. {word}")
            
            elif cmd == 'check':
                if len(parts) < 2:
                    print("Usage: check <word>")
                    continue
                
                word = parts[1]
                if self.is_separable(word):
                    print(f"✅ '{word}' is a separable word")
                else:
                    print(f"❌ '{word}' is NOT a separable word")
            
            else:
                print("❓ Unknown command. Available commands: lookup, list, high, medium, check, quit")
            
            print("\n" + "-" * 50)

# Test
if __name__ == "__main__":
    jss = JSSSearcher()
    jss.interactive_search()
