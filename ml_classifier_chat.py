import sys
import json
import spacy

nlp = spacy.load("en_core_web_sm")

LEGAL_KEYWORDS = {
    "contract": ["agreement", "consideration", "breach", "offer", "acceptance", "contract"],
    "criminal": ["ipc", "murder", "assault", "fraud", "crime", "fir", "arrest"],
    "property": ["land", "possession", "lease", "tenant", "property", "title"],
    "family": ["divorce", "maintenance", "custody", "section 125", "marriage"],
    "cyber": ["hacking", "phishing", "it act", "cybercrime"]
}

def classify(text):
    doc = nlp(text.lower())
    scores = {k:0 for k in LEGAL_KEYWORDS}

    for token in doc:
        for domain, words in LEGAL_KEYWORDS.items():
            if token.text in words:
                scores[domain] += 1

    result = {
        "domain": max(scores, key=scores.get),
        "keywords": [(token.text, token.pos_) for token in doc]
    }
    return result

if __name__ == "__main__":
    text = sys.stdin.read()
    result = classify(text)
    print(json.dumps(result))
