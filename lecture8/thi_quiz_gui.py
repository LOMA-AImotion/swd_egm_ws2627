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
    def evaluate_answer(answer: int, correct_answer: int) -> None:
        if answer == correct_answer:
            message_box.showinfo("Answer", "Correct!")
            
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
    # Use the first question from the quiz_data 
    question_label = tkinter.Label(root, text=quiz_data[0][0])
    question_label.grid(row=1, column=0, columnspan=2)

    # Create buttons for the answers
    button1 = tkinter.Button(root, text=quiz_data[0][1][0], command=partial(evaluate_answer, 0, quiz_data[0][2]))
    button1.grid(row=2, column=0)

    button2 = tkinter.Button(root, text=quiz_data[0][1][1], command=partial(evaluate_answer, 1, quiz_data[0][2]))
    button2.grid(row=2, column=1)

    button3 = tkinter.Button(root, text=quiz_data[0][1][2], command=partial(evaluate_answer, 2, quiz_data[0][2]))
    button3.grid(row=3, column=0)

    button4 = tkinter.Button(root, text=quiz_data[0][1][3], command=partial(evaluate_answer, 3, quiz_data[0][2]))
    button4.grid(row=3, column=1)

    root.mainloop()

if __name__ == "__main__":
    # initialize the quiz interface with a mockup example
    initialize_quiz_interface(__file__, [("What is the capital of France?", ["Berlin", "Madrid", "Paris", "Rome"], 2)])