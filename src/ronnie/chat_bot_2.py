# Chat Bot 2 — a smarter chatbot with a library of questions and answers

# Each entry is a tuple: (list of keywords, answer)
# The bot matches the user's question against keywords to find the best answer.
knowledge = [
    (["capital", "france"], "The capital of France is Paris."),
    (["capital", "germany"], "The capital of Germany is Berlin."),
    (["capital", "japan"], "The capital of Japan is Tokyo."),
    (["capital", "italy"], "The capital of Italy is Rome."),
    (["capital", "spain"], "The capital of Spain is Madrid."),
    (["capital", "australia"], "The capital of Australia is Canberra."),
    (["largest", "mammal"], "The blue whale is the largest mammal on Earth."),
    (["largest", "ocean"], "The Pacific Ocean is the largest ocean."),
    (
        ["largest", "planet"],
        "Jupiter is the largest planet in our solar system.",
    ),
    (
        ["tallest", "mountain"],
        "Mount Everest is the tallest mountain at 8,849 metres.",
    ),
    (
        ["longest", "river"],
        "The Nile is often considered the longest river at about 6,650 km.",
    ),
    (
        ["visible", "space"],
        "The Great Wall of China is NOT actually visible from space with the naked eye — that's a myth!",
    ),
    (
        ["earth", "round"],
        "Yes — the Earth is roughly spherical (an oblate spheroid).",
    ),
    (
        ["sun", "star"],
        "The Sun is indeed a star — a medium-sized yellow dwarf star.",
    ),
    (["moon", "far"], "The Moon is about 384,400 km from Earth on average."),
    (
        ["light", "speed"],
        "The speed of light is approximately 299,792 km per second.",
    ),
    (["water", "boil"], "Water boils at 100°C (212°F) at sea level."),
    (
        ["python", "created"],
        "Python was created by Guido van Rossum and first released in 1991.",
    ),
    (
        ["python", "name"],
        "Python is named after Monty Python's Flying Circus, not the snake!",
    ),
    (
        ["inventor", "telephone"],
        "Alexander Graham Bell is credited with inventing the telephone.",
    ),
    (
        ["inventor", "lightbulb"],
        "Thomas Edison is credited with inventing the practical lightbulb.",
    ),
    (
        ["colour", "sky"],
        "The sky appears blue because of Rayleigh scattering of sunlight.",
    ),
    (
        ["color", "sky"],
        "The sky appears blue because of Rayleigh scattering of sunlight.",
    ),
    (
        ["dinosaur", "extinct"],
        "Dinosaurs went extinct about 66 million years ago after an asteroid impact.",
    ),
    (["human", "bones"], "An adult human has 206 bones."),
    (["planet", "ring"], "Saturn is the planet most famous for its rings."),
]

# Words to ignore when matching — they appear in almost every question
stop_words = [
    "is",
    "the",
    "of",
    "from",
    "what",
    "who",
    "where",
    "when",
    "how",
    "why",
    "does",
    "do",
    "a",
    "an",
    "in",
    "on",
    "it",
    "are",
    "was",
    "can",
    "tell",
    "me",
    "about",
    "which",
]

# Greetings the bot recognises
greetings = ["hello", "hi", "hey", "howdy", "greetings"]

# Farewell words that end the conversation
farewells = ["bye", "goodbye", "quit", "exit"]

print("=" * 50)
print("  Welcome to ChatBot 2.0!")
print("  Ask me anything, or type 'bye' to leave.")
print("=" * 50)
print()

while True:
    question = input("You: ")
    question_lower = question.lower().strip()

    # Check if the user wants to leave
    if question_lower in farewells:
        print("Bot: Goodbye! It was nice chatting with you.")
        break

    # Check for empty input
    if question_lower == "":
        print("Bot: Go on, ask me something!")
        print()
        continue

    # Check for greetings
    is_greeting = False
    for word in question_lower.split():
        if word in greetings:
            is_greeting = True
    if is_greeting:
        print("Bot: Hello there! What would you like to know?")
        print()
        continue

    # Build a list of meaningful words from the question (filtering out stop words)
    meaningful_words = []
    for word in question_lower.split():
        # Strip punctuation from each word
        cleaned = ""
        for char in word:
            if char.isalpha():
                cleaned = cleaned + char
        if cleaned != "" and cleaned not in stop_words:
            meaningful_words.append(cleaned)

    # Score each knowledge entry by counting how many keywords match
    best_score = 0
    best_answer = ""

    for keywords, answer in knowledge:
        score = 0
        for keyword in keywords:
            for word in meaningful_words:
                if keyword in word or word in keyword:
                    score = score + 1
        if score > best_score:
            best_score = score
            best_answer = answer

    # Respond based on how good the match was
    if best_score >= 2:
        print("Bot:", best_answer)
    elif best_score == 1:
        print(
            "Bot: I'm not 100% sure, but here's my best guess —", best_answer
        )
    else:
        print(
            "Bot: Hmm, I don't know the answer to that. Try asking about capitals, planets, or animals!"
        )

    print()
