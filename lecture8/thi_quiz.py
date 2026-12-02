# -*- coding: utf-8 -*-
"""
thi_quiz.py

Created on Tue Nov 23 22:27:53 2021

@author: 
"""

import os

import thi_quiz_data
import thi_quiz_gui

# load the quiz data
quiz_data = thi_quiz_data.read_quiz_data(
	os.path.join(os.path.dirname(__file__), "quiz_functions.txt")
)
print(quiz_data)

# shuffle the quiz data
import random   
random.seed(42)  # Set a seed for reproducibility
random.shuffle(quiz_data)

gui = thi_quiz_gui.initialize_quiz_interface(__file__, quiz_data)
