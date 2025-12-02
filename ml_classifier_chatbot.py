import json
import sys
import spacy
nlp = spacy.load("en_core_web_sm")

LEGAL_DOMAINS = {
    "contract": ["agreement", "breach", "consideration", "obligation", "force majeure"],
    "criminal": ["murder", "crime", "charge", "fraud", "ipc", "f.i.r"],
    "property": ["lease", "ownership", "title", "land", "transfer"],
    "corporate": ["shareholder", "director", "company law", "llp"],
}

def classify(text):
    doc = nlp(text.lower())
    result = {"domain": "", "entities": [], "issues": []}

    # domain detection
    scores = {k:0 for k in LEGAL_DOMAINS}
    for token in doc:
        for domain, words in LEGAL_DOMAINS.items():
            if token.text in words:
                scores[domain]+=1
    result["domain"] = max(scores, key=scores.get)

    # entities
    result["entities"] = [(ent.text, ent.label_) for ent in doc.ents]

    # noun chunks = issues
    result["issues"] = [chunk.text for chunk in doc.noun_chunks]

    print(json.dumps(result))
