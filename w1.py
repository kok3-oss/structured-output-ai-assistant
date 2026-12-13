
import json

# 1. Four permitted categories
LABELS = {"library", "exams", "other", "laboratory"}


# 2. Three few-shot examples
EXAMPLES = [
    (
        "How do I renew a borrowed textbook?",
        "library",
        "Check the library notice."
    ),
    (
        "Where can I find the examination timetable?",
        "exams",
        "Check the official exam notice."
    ),
    (
        "Where is the college bus stop?",
        "other",
        "Contact the student service desk."
    )
]


# 3. Prompt version 1: Basic prompt
def build_prompt_v1(question):
    return (
        "Classify a student service desk message.\n"
        "Return JSON with category and reply.\n"
        "Allowed categories: library, exams, other, laboratory.\n"
        "For exam dates and fees, direct students to official notices.\n"
        "Student message:\n"
        + json.dumps(question)
    )


# 4. Prompt version 2: Few-shot prompt
def build_prompt_v2(question):
    prompt = (
        "Classify a student service desk message.\n"
        "Return JSON with category and reply.\n"
        "Allowed categories: library, exams, other, laboratory.\n"
        "Never invent examination dates or fees.\n"
        "Direct students to official notices for exam information.\n\n"
        "Examples:\n"
    )

    for question_example, category, reply in EXAMPLES:
        prompt += (
            f'Question: "{question_example}"\n'
            + json.dumps({
                "category": category,
                "reply": reply
            })
            + "\n\n"
        )

    prompt += (
        "Student message:\n"
        + json.dumps(question)
    )

    return prompt


# 5. JSON validator
def validate(raw):
    obj = json.loads(raw)

    if not isinstance(obj, dict):
        raise ValueError("Response must be a JSON object")

    if set(obj) != {"category", "reply"}:
        raise ValueError("Unexpected response fields")

    if not isinstance(obj["category"], str):
        raise ValueError("Category must be text")

    if obj["category"] not in LABELS:
        raise ValueError("Unknown category")

    if not isinstance(obj["reply"], str) or not obj["reply"].strip():
        raise ValueError("Reply must be nonempty text")

    return obj


# 6. Twelve independent test messages
TEST_MESSAGES = [
    ("How can I borrow a novel?", "library"),
    ("What are the library opening hours?", "library"),
    ("Where can I return my book?", "library"),

    ("Where is the exam timetable?", "exams"),
    ("How can I download my hall ticket?", "exams"),
    ("Where can I check the exam fee?", "exams"),

    ("Where is the physics lab?", "laboratory"),
    ("What are the lab timings?", "laboratory"),
    ("Where can I find lab equipment?", "laboratory"),

    ("Where is the college bus stop?", "other"),
    ("How can I get a college ID card?", "other"),
    ("Where is the college canteen?", "other")
]


# 7. Held-out inputs: first two messages per category
HELD_OUT_INPUTS = [
    message
    for message, category in TEST_MESSAGES
    if message in {
        "How can I borrow a novel?",
        "What are the library opening hours?",
        "Where is the exam timetable?",
        "How can I download my hall ticket?",
        "Where is the physics lab?",
        "What are the lab timings?",
        "Where is the college bus stop?",
        "How can I get a college ID card?"
    }
]


# 8. Mock classifier (not a real AI model)
def mock_classify(message):
    text = message.lower()

    if any(word in text for word in ["lab", "physics", "equipment"]):
        category = "laboratory"

    elif any(word in text for word in ["exam", "timetable", "hall ticket"]):
        category = "exams"

    elif any(word in text for word in ["book", "borrow", "library", "return"]):
        category = "library"

    else:
        category = "other"

    replies = {
        "library": "Check the library notice.",
        "exams": "Check the official exam notice for dates and fees.",
        "laboratory": "Contact the laboratory office.",
        "other": "Contact the student service desk."
    }

    return json.dumps({
        "category": category,
        "reply": replies[category]
    })


# 9. Test deliberate errors
def test_invalid_responses():
    print("\nINVALID RESPONSE TESTS")

    invalid_records = [
        '{"category":"admin","reply":"Hello"}',
        '{"category":"library","reply":""}',
        '{"category":"library","reply":"Hello","extra":"data"}',
        '{"category":"library","reply":'
    ]

    for record in invalid_records:
        try:
            validate(record)
            print("ERROR: Invalid response accepted")

        except (ValueError, json.JSONDecodeError) as error:
            print("Rejected:", error)


# 10. Main program
if __name__ == "__main__":

    print("STRUCTURED OUTPUT AI ASSISTANT")
    print("Execution mode: OFFLINE MOCK")
    print("No real AI model is connected.")

    print("\nPROMPT VERSION 1")
    print(build_prompt_v1("Where is the physics lab?"))

    print("\nPROMPT VERSION 2")
    print(build_prompt_v2("Where is the physics lab?"))

    print("\nHELD-OUT INPUTS")
    for message in HELD_OUT_INPUTS:
        print("-", message)

    print("\n12 TEST MESSAGES")

    passed = 0

    for message, expected_category in TEST_MESSAGES:
        raw = mock_classify(message)

        try:
            result = validate(raw)

            if result["category"] == expected_category:
                print("MOCK PASS:", message, "->", result["category"])
                passed += 1
            else:
                print("FAIL:", message, "->", result["category"])

        except (ValueError, json.JSONDecodeError) as error:
            print("FAIL:", message, "->", error)

    print("\nTEST SUMMARY")
    print("Total messages:", len(TEST_MESSAGES))
    print("Passed:", passed)
    print("Failed:", len(TEST_MESSAGES) - passed)

    test_invalid_responses()
