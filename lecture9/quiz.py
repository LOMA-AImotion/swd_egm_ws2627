class Question:
    def __init__(self, question: str, alternatives: list[str], correct_answer: int):
        self.question = question
        self.alternatives = alternatives
        self.correct_answer = correct_answer

    def is_correct(self, answer_index: int) -> bool:
        return answer_index == self.correct_answer

    def is_correct_answer(self, answer: str) -> bool:
        # Find the index of the answer in the alternatives list
        try:
            answer_index = self.alternatives.index(answer)
        except ValueError:
            return False
        
        return self.is_correct(answer_index)

if __name__ == "__main__":
    # Example usage of the Question class
    q1 = Question("What is the capital of France?", ["Berlin", "Madrid", "Paris", "Rome"], 2)
    print(q1.question)  # Output: What is the capital of France?
    print(q1.alternatives)  # Output: ['Berlin', 'Madrid', 'Paris', 'Rome']
    print(q1.correct_answer)  # Output: 2

    q2 = Question("What is 2 + 2?", ["3", "4", "5", "6"], 1)
    print(q2.question)  # Output: What is 2 + 2?
    print(q2.is_correct(1))
    print(q2.is_correct_answer("5"))  # Output: False
    print(q2.is_correct_answer("4"))  # Output: True