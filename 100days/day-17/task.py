from question import true_false_questions

class TrueFalse:  # Note: Class names should use PascalCase (Capital letters)
    def __init__(self, text, answer):
        self.text = text
        self.answer = answer

# 1. Create an empty list to hold your question objects
question_bank = []

# 2. Loop through your dictionary data
# (Assuming true_false_questions is a dictionary: { "Question text": "True/False" })
for q_text, q_answer in true_false_questions.items():
    # Create the object
    new_question = TrueFalse(q_text, q_answer)
    # Add it to our list
    question_bank.append(new_question)

# 3. Now you can easily access any object by its index!
print(question_bank[0].text)
print(question_bank[0].answer)