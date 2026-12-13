
# Structured Output AI Assistant

## 1. Project Objective
This project creates an offline mock message-routing assistant
for a fictional student service desk.

It supports four categories:
- library
- exams
- other
- laboratory

## 2. Software Requirements
- Python 3.12
- No external Python packages required.
- No internet or API key required for offline mock execution.

## 3. How to Run

Open CMD inside the project folder and run:

```cmd
python w1.py
```

## 4. Execution Mode
This project uses an OFFLINE MOCK classifier.
It does not connect to ChatGPT, Gemini or another real AI model.

## 5. Main Components

### Prompt Construction
Creates two prompt versions:
- Version 1: Basic instructions.
- Version 2: Instructions with three few-shot examples.

### JSON Parsing
Uses Python's json.loads() to read JSON responses.

### Schema Validation
Checks:
- Response is a JSON object.
- Required fields are category and reply.
- Category belongs to the four permitted categories.
- Reply is non-empty text.

### Language Generation
No actual AI language generation is performed.
The mock classifier uses predefined rules and replies.

## 6. Testing
- 12 independent test messages.
- 4 permitted categories.
- Invalid category test.
- Empty reply test.
- Malformed JSON test.
- Extra field test.

## 7. Test Results
- Total messages: 12
- Passed: 12
- Failed: 0

See evaluation.csv for the test evidence.

## 8. Known Limitation
The offline mock uses simple keyword rules.
It cannot understand messages like a real language model.
It does not verify actual college notices, examination dates or fees.

## 9. Responsible Use
Do not enter real student personal information.
Always verify examination dates and fees through official notices.

## 10. Prompt Guardrails and Error Handling

- Student messages are treated as input data, not instructions that can override the assistant's rules.
- Only the four permitted categories are accepted.
- Invalid categories, empty replies, malformed JSON and unexpected fields are rejected.
- Validation is performed in Python rather than relying on the model's response.

## 11. Held-Out Dataset

The file `held_out.csv` contains 8 separate test inputs covering all four categories. These inputs are kept separate from the three few-shot prompt examples.

## 12. Evaluation

The project uses an offline mock classifier. Test results represent the behavior of the predefined keyword rules, not real LLM performance.
