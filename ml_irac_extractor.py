import spacy
import re

nlp = spacy.load("en_core_web_sm")

def extract_block(label, text):
    regex = rf"{label}:(.*?)(?=\n[A-Za-z]+:|$)"
    match = re.search(regex, text, re.S)
    return match.group(1).strip() if match else ""
    
def extract_irac(text):
    return {
        "outcome": extract_block("Outcome", text),
        "issue": extract_block("Issue", text),
        "rule": extract_block("Rule", text),
        "application": extract_block("Application", text),
        "conclusion": extract_block("Conclusion", text),
    }

if __name__ == "__main__":
    input_text = input()
    result = extract_irac(input_text)
    print(result)
