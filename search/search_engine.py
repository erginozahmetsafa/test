import json

class SearchEngine:
    def __init__(self, index_path):
        with open(index_path) as f:
            self.index = json.load(f)

    def search(self, keyword):
        keyword = keyword.lower()
        results = []

        for image, tags in self.index.items():
            tags_lower = [t.lower() for t in tags]
            if keyword in tags_lower:
                results.append(image)

        return results
