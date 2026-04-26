answers = (
    "Paris is the capital of France",
    "Whale is the largest mammal?",
    "The Great Wall of China is visible from space",
    "The Earth is round",
)

no_match = ["is", "the", "of", "from", "what"]
question = "What is visible from space"

for answer in answers:
    answer = answer.lower()
    question = question.lower()
    for word in question.split():
        if word in no_match:
            continue
        if word in answer:
            print("you asked ", question, "and the answer is", answer)
            exit()
