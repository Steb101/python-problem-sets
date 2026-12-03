class Substrings:
    def __init__(self, text):
        self.text = text
        self.start_text = 0
        self.end_text = 1

    def __iter__(self):
        return self

    def __next__(self):
        while self.start_text < len(self.text):
            if self.end_text <= len(self.text):
                substring = self.text[self.start_text:self.end_text]
                self.end_text += 1
                return substring
            else:
                self.start_text += 1
                self.end_text = self.start_text + 1
        raise StopIteration


def all_substrings(text):
    return Substrings(text)
