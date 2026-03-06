def sensational_word_checker(article):
    sensational_words = [
        "shocking", "unbelievable", "miracle", "secret",
        "breaking", "exposed", "you won't believe"
    ]
    found = []
    for word in sensational_words:
        if word in article.lower():
            found.append(word)
    if found:
        return "Sensational words detected: " + ", ".join(found)
    else:
        return "No sensational words detected"
def source_checker(article):
    trusted_sources = [
        "bbc",
        "reuters",
        "associated press",
        "the hindu",
        "new york times"
    ]
    for source in trusted_sources:
        if source in article.lower():
            return "Trusted source found: " + source
    return "Unknown news source"
def final_decision(sensational_result, source_result):
    if "Sensational" in sensational_result and "Unknown" in source_result:
        return "⚠ Likely Fake News"
    elif "Trusted source" in source_result:
        return "✅ Likely Real News"
    else:
        return "❓ Uncertain News"
def news_detector():
    print("===== Agentic AI News Detector =====")
    article = input("\nEnter news article text:\n")
    print("\n--- Agent 1: Sensational Word Analysis ---")
    sensational_result = sensational_word_checker(article)
    print(sensational_result)
    print("\n--- Agent 2: Source Verification ---")
    source_result = source_checker(article)
    print(source_result)
    print("\n--- Agent 3: Final Decision Agent ---")
    verdict = final_decision(sensational_result, source_result)
    print("\nFinal Verdict:", verdict)
news_detector()
