# -*- coding: utf-8 -*-
"""
thi_quiz_gui.py

A tkinter GUI with the quiz_logo.png, a label for the question,
2 x 2 buttons for the answers. Start with a mockup example

Created on Tue Nov 23 22:27:53 2021

@author: 
"""
import tkinter
from pathlib import Path 
import tkinter.messagebox as message_box
from functools import partial

def initialize_quiz_interface(__file__, quiz_data: list[tuple[str, list[str], int]]) -> None:
    current_question = 0

    def evaluate_answer(answer: int) -> None:
        nonlocal current_question
        if answer == quiz_data[current_question][2]:
            message_box.showinfo("Answer", "Correct!")
            current_question = (current_question + 1) % len(quiz_data)
            display_question()
        else:
            message_box.showerror("Answer", "Incorrect!")

    root = tkinter.Tk()
    root.title("Quiz")
    canvas = tkinter.Canvas(root)
    canvas.grid(row=0, column=0, rowspan=4, columnspan=2)
    #root.geometry("400x300")

    # Load the quiz logo
    quiz_logo_path = Path(__file__).with_name("quiz_logo.png")
    logo = tkinter.PhotoImage(file=quiz_logo_path)
    logo_label = tkinter.Label(root, image=logo)
    logo_label.grid(row=0, column=0, columnspan=2)

    # Create a label for the question
    question_label = tkinter.Label(root)
    question_label.grid(row=1, column=0, columnspan=2)

    # Create buttons for the answers
    button1 = tkinter.Button(root, command=partial(evaluate_answer, 0))
    button1.grid(row=2, column=0)

    button2 = tkinter.Button(root, command=partial(evaluate_answer, 1))
    button2.grid(row=2, column=1)

    button3 = tkinter.Button(root, command=partial(evaluate_answer, 2))
    button3.grid(row=3, column=0)

    button4 = tkinter.Button(root, command=partial(evaluate_answer, 3))
    button4.grid(row=3, column=1)

    answer_buttons = [button1, button2, button3, button4]

    def display_question() -> None:
        question, answers, _ = quiz_data[current_question]
        question_label.config(text=question)
        for button, answer_text in zip(answer_buttons, answers):
            button.config(text=answer_text)

    display_question()

    root.mainloop()

if __name__ == "__main__":
    # initialize the quiz interface with a mockup example
    initialize_quiz_interface(__file__, [("What is the capital of France?", ["Berlin", "Madrid", "Paris", "Rome"], 2)])