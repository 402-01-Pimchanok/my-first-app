import random
import streamlit as st

questions = (
    ("Which keyword defines a function in Python? ", "def"),
    ("What file extension do Python source files use? ", "py"),
    ("Which function prints text in the terminal? ", "print"),
)
 
score = 0
 
for question, answer in questions:
    response = input(question).strip().lower()
 
    if response == answer:
        score += 1
        print("Correct.")
    else:
        print(f"Not quite. The answer is {answer}.")
 
print(f"Score: {score}/{len(questions)}.")
