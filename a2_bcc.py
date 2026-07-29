
# a2_bcc.py - BCC Corpus Search Agent
# Searches BCC corpus for sentences containing specific words

class BCCSearcher:
    def __init__(self, corpus_paths):
        """
        :param corpus_paths: list of corpus file paths
        """
        self.corpus_paths = corpus_paths
        self.corpus = self._load_corpus()
    
    def _load_corpus(self):
        """Load corpus from files"""
        corpus = []
        for path in self.corpus_paths:
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            corpus.append(line)
            except Exception as e:
                print(f"Failed to load corpus {path}: {e}")
        return corpus
    
    def search(self, keyword, max_results=10):
        """
        Search for sentences containing keyword
        :param keyword: search keyword
        :param max_results: maximum number of results
        :return: list of matching sentences
        """
        results = []
        for line in self.corpus:
            if keyword in line:
                results.append(line)
                if len(results) >= max_results:
                    break
        return results
    
    def search_patterns(self, patterns, max_results=10):
        """
        Search for sentences containing any of the patterns
        :param patterns: list of patterns to search
        :param max_results: maximum number of results
        :return: list of matching sentences
        """
        results = []
        for line in self.corpus:
            for pattern in patterns:
                if pattern in line:
                    results.append(line)
                    if len(results) >= max_results:
                        break
            if len(results) >= max_results:
                break
        return results
    
    def interactive_search(self):
        """
        Interactive search function - allows dynamic input of keywords
        """
        print("=== BCC Corpus Search ===")
        print("Enter 'quit' or 'exit' to quit")
        print("Enter 'stats' to show corpus statistics")
        print("-" * 40)
        
        while True:
            keyword = input("Enter keyword to search: ").strip()
            
            if keyword.lower() in ['quit', 'exit']:
                print("Exiting search...")
                break
            
            if keyword.lower() == 'stats':
                print(f"Corpus size: {len(self.corpus)} sentences")
                print(f"Loaded from: {len(self.corpus_paths)} files")
                continue
            
            if not keyword:
                print("Please enter a keyword")
                continue
            
            results = self.search(keyword)
            
            if results:
                print(f"\nFound {len(results)} results for '{keyword}':")
                for i, result in enumerate(results, 1):
                    print(f"{i}. {result[:150]}..." if len(result) > 150 else f"{i}. {result}")
            else:
                print(f"No results found for '{keyword}'")
            
            print("\n" + "-" * 40)

# Test
if __name__ == "__main__":
    searcher = BCCSearcher([
        "d:\\语言结构计算大作业\\final(1)\\final\\corpus\\corpus1.txt",
        "d:\\语言结构计算大作业\\final(1)\\final\\corpus\\corpus2.txt"
    ])
    
    # Run interactive search
    searcher.interactive_search()
