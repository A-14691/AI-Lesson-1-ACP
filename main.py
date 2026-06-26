def greet_user():
    print("=" * 50)
    print("🤖 Welcome to AI Chatbot!")
    print("=" * 50)
    print("Hello! I am AI Bot. What's your name? : ")
    name = input().strip()
    
    if not name:
        name = "Friend"
    
    print(f"\n✨ Nice to meet you, {name}!")
    return name

def ask_feeling():
    print("\nHow are you feeling today? (good/bad/neutral) : ")
    feeling = input().lower().strip()
    
    responses = {
        "good": "That's great to hear! Keep up the positive vibes! 😊",
        "bad": "I'm sorry to hear that. Hope things get better soon. 💙",
        "neutral": "I see. Sometimes it's hard to put feelings into words. That's okay!"
    }
    
    response = responses.get(feeling, "I see. Sometimes it's hard to put feelings into words.")
    print(response)

def ask_interests():
    print("\nWhat are you interested in? (e.g., coding, sports, music, movies) Tell only the name don't say a sentence: ")
    interest = input().strip()
    
    if interest:
        print(f"That's cool! 🎉 {interest} is awesome!")
    else:
        print("No preference, that's fine too!")

def continue_chat():
    print("\nWould you like to continue chatting? (yes/no) : ")
    response = input().lower().strip()
    return response in ["yes", "y"]

def main():
    name = greet_user()
    
    while True:
        ask_feeling()
        ask_interests()
        
        if not continue_chat():
            break
        print("\n" + "-" * 50)
    
    print(f"\n✨ It was nice talking to you, {name}. Have a wonderful day!")
    print("=" * 50)

if __name__ == "__main__":
    main()