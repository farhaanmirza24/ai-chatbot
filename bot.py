import random
import re
import urllib.parse
import urllib.request
import json

def google_search_fallback(query, timeout=5):
    """
    Lightweight fallback search using DuckDuckGo Instant Answer API (no API key required).
    Returns a short string summary or None on failure.
    """
    try:
        q = urllib.parse.quote_plus(query)
        url = f"https://api.duckduckgo.com/?q={q}&format=json&no_html=1&skip_disambig=1"
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            data = json.load(resp)
    except Exception:
        return None

    abstract = data.get("AbstractText")
    if abstract:
        return abstract.strip()

    related = data.get("RelatedTopics", [])
    for item in related:
        if "Text" in item and item.get("FirstURL"):
            return f"{item['Text'].strip()}\n{item['FirstURL']}"
        if "Topics" in item and isinstance(item["Topics"], list) and item["Topics"]:
            sub = item["Topics"][0]
            if "Text" in sub and sub.get("FirstURL"):
                return f"{sub['Text'].strip()}\n{sub['FirstURL']}"

    return None

def hybrid_chatbot():
    patterns_responses = {
        r"^(hi|hello|hey)\b": ["Hello! How can I assist you today?", "Hi there, what's on your mind?"],
        
        r".*your name.*": ["I am a simple hybrid chatbot.", "I'm a bot, but you can call me RuleSearchBot."],
        
        r".*(do|can) you do.*": ["I can answer basic questions based on my rules or search the web for you.", "I can chat or look up facts using the web."],
        
        r"^(bye|goodbye|exit|quit)\b": ["Goodbye! Have a great day!", "See you later."]
    }

    print("🤖 Chatbot: Hello! I am a hybrid chatbot. I use simple rules and a web fallback for answers. Type 'bye' or 'quit' to exit.")

    while True:
        original_input = input("You: ").strip()
        if not original_input:
            continue

        if re.search(r"\b(bye|quit|exit|goodbye)\b", original_input, re.IGNORECASE):
            print("🤖 Chatbot: Goodbye! Have a great day!")
            break

        matched = False
        for pattern, responses in patterns_responses.items():
            if re.search(pattern, original_input, re.IGNORECASE):
                print(f"🤖 Chatbot (Rule): {random.choice(responses)}")
                matched = True
                break

        if not matched:
            print("\n🔍 Thinking... (Searching the web for the answer)")
            search_result = google_search_fallback(original_input)
            if search_result:
                print(f"🤖 Chatbot (Search): Based on my search, here is what I found:\n{search_result}")
            else:
                print("🤖 Chatbot: I couldn't find a specific rule or search result for that. Can you ask something else?")


if __name__ == "__main__":
    hybrid_chatbot()