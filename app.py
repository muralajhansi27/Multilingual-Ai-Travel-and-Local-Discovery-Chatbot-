# Multilingual AI Travel and Local Discovery Chatbot
# Simple Version - No API Key Needed

def get_reply(user_input, lang):
    user_input = user_input.lower()

    # --- TRAVEL PLACES ---
    if "hyderabad" in user_input or "హైదరాబాద్" in user_input or "हैदराबाद" in user_input:
        if lang == "te":
            return "Hyderabad lo chudalsina places: Charminar, Golconda Fort, Hussain Sagar, Ramoji Film City. Food: Biryani, Irani Chai try chey!"
        elif lang == "hi":
            return "Hyderabad me dekhne layak jagah: Charminar, Golconda Fort, Hussain Sagar, Ramoji Film City. Food: Biryani, Irani Chai jarur try karein!"
        else:
            return "In Hyderabad visit: Charminar, Golconda Fort, Hussain Sagar, Ramoji Film City. Must try: Biryani, Irani Chai!"

    if "food" in user_input or "tinadam" in user_input or "khana" in user_input or "తినడం" in user_input:
        if lang == "te":
            return "Local food try chey: Biryani, Pani Puri, Dosa, Haleem. Near lo unna best restaurants naku cheppu, nenu suggest chesta."
        elif lang == "hi":
            return "Local food try karein: Biryani, Pani Puri, Dosa, Haleem. Aap kahan hai batayein, main paas ke best restaurants suggest karunga."
        else:
            return "Try local food: Biryani, Pani Puri, Dosa, Haleem. Tell me your location, I will suggest best nearby restaurants."

    if "hotel" in user_input or "stay" in user_input or "room" in user_input:
        if lang == "te":
            return "Budget hotels kavala? 【entity-OYO¦canonical_name=OYO】, 【entity-Treebo¦canonical_name=Treebo】 lo manchi rooms dorukutayi. Budget cheppu, nenu suggest chesta."
        elif lang == "hi":
            return "Budget hotels chahiye? 【entity-OYO¦canonical_name=OYO】, 【entity-Treebo¦canonical_name=Treebo】 me achhe rooms milenge. Apna budget batayein."
        else:
            return "Looking for hotels? 【entity-OYO¦canonical_name=OYO】, 【entity-Treebo¦canonical_name=Treebo】 have good budget rooms. Tell me your budget, I will suggest."

    if "hi" in user_input or "hello" in user_input or "namaste" in user_input or "namaskaram" in user_input:
        if lang == "te":
            return "Namaskaram! Nenu mee Travel Assistant ni. Ekkada ki vellalani anukuntunnaru?"
        elif lang == "hi":
            return "Namaste! Main aapka Travel Assistant hoon. Aap kahan jaana chahte hain?"
        else:
            return "Hello! I am your Travel Assistant. Where do you want to travel?"

    if "bye" in user_input or "thank" in user_input:
        if lang == "te":
            return "Happy Journey! Malli raa, safe ga vellu!"
        elif lang == "hi":
            return "Happy Journey! Phir milenge, safe yatra karein!"
        else:
            return "Happy Journey! Come again, travel safe!"

    # Default Reply
    if lang == "te":
        return "Artham kaledu. Oka place peru cheppu - Example: Hyderabad, Goa, Tirupati"
    elif lang == "hi":
        return "Samajh nahi aaya. Ek jagah ka naam batayein - Example: Hyderabad, Goa, Tirupati"
    else:
        return "I didn't understand. Tell me a place name - Example: Hyderabad, Goa, Tirupati"

def detect_language(text):
    # Simple detection using Telugu / Hindi characters
    for ch in text:
        if '\u0c00' <= ch <= '\u0c7f':
            return "te"
        if '\u0900' <= ch <= '\u097f':
            return "hi"
    text = text.lower()
    if any(word in text for word in ["ela", "enti", "ekkada", "tinadam", "cheppu"]):
        return "te"
    if any(word in text for word in ["kahan", "kaise", "khana", "batayein"]):
        return "hi"
    return "en"

def main():
    print("="*50)
    print(" Multilingual AI Travel Chatbot")
    print("Languages: English / Telugu / Hindi")
    print("Type 'exit' to stop")
    print("="*50)

    while True:
        user = input("\nYou: ")
        if user.lower() in ["exit", "quit", "bye bye"]:
            print("Bot: Happy Journey! Bye!")
            break

        lang = detect_language(user)
        reply = get_reply(user, lang)
        print(f"Bot: {reply}")

if __name__ == "__main__":
    main()
