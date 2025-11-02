import pandas as pd
import json
import re

# All answer keys extracted from Excel file
answers_data = {
    # Biology - 4 papers × 68 questions = 272
    "biology_p1": ["d","d","d","a","b","c","d","a","c","c","a","d","b","a","a","a","b","a","a","d","a","d","a","b","d","a","a","b","a","d","d","b","d","b","b","c","c","d","d","a","d","d","d","a","c","a","a","c","d","a","a","c","d","b","d","d","a","d","c","d","d","c","d","b","c","c","b","b"],
    "biology_p2": ["b","c","c","d","c","b","b","d","b","d","d","d","d","d","d","d","d","d","a","b","c","a","d","a","c","c","d","d","d","d","d","d","d","a","d","b","c","c","d","d","a","c","c","d","b","d","d","a","c","a","d","a","b","c","d","c","c","d","c","c","b","b","d","a","b","a","b","b"],
    "biology_p3": ["c","a","a","d","d","c","a","a","b","d","d","d","d","a","b","a","a","c","a","b","c","b","d","a","c","b","b","d","d","b","c","d","a","d","b","d","b","b","d","b","b","a","b","b","b","d","b","b","b","c","b","b","b","c","b","b","c","a","b","b","d","c","c","c","b","b","d","b"],
    "biology_p4": ["Not available yet"],

    # Chemistry - 4 papers × 56 questions = 224
    "chemistry_p1": ["c","c","c","c","d","b","c","d","a","b","a","d","c","d","b","b","d","d","b","d","d","c","b","d","b","d","d","c","c","a","c","d","d","d","a","a","c","d","c","c","d","c","d","d","b","b","d","d","b","d","b","d","c","d","b","b"],
    "chemistry_p2": ["Not extracted yet"],
    "chemistry_p3": ["c","c","c","c","b","c","b","b","a","d","b","d","d","d","a","d","d","d","d","a","c","a","c","b","a","c","c","c","a","a","d","d","d","d","c","d","b","d","c","c","a","d","a","a","a","b","b","b","a","c","a","d","b","a","a","d"],
    "chemistry_p4": ["a","b","b","d","c","b","d","d","c","a","a","d","a","d","c","a","a","b","d","b","c","a","c","b","b","d","b","a","c","a","c","a","d","d","a","d","d","d","b","d","b","a","a","a","c","a","d","d","d","a","c","b","a","d","b","d"],

    # Physics - 4 papers × 56 questions = 224
    "physics_p1": ["Not extracted yet"],
    "physics_p2": ["b","d","c","c","b","d","d","a","c","a","b","c","c","c","d","b","c","b","c","c","b","a","a","b","c","b","d","a","a","a","b","c","b","a","c","d","a","a","c","a","d","c","a","a","a","a","b","b","b","c","d","a","b","b","b","d"],
    "physics_p3": ["Not extracted yet"],
    "physics_p4": ["a","a","a","b","a","a","d","a","a","c","a","a","d","a","b","a","c","a","a","d","a","c","b","note","a","a","a","a","c","a","c","a","b","c","a","a","a","a","a","a","d","d","a","b","b","d","d","a","c","b","c","d","b","d","a","a"],

    # English - 4 papers × 20 questions = 80
    "english_p1": ["Not extracted yet"],
    "english_p2": ["Not extracted yet"],
    "english_p3": ["c","b","a","c","b","c","b","a","c","d","b","b","c","b","b","d","c","d","b","a"],
    "english_p4": ["a","b","c","d","c","a","b","c","a","c","b","a","c","d","c","b","b","c","a","c"],

    # Reasoning - 4 papers × 10 questions = 40
    "reasoning_p1": ["Not extracted yet"],
    "reasoning_p2": ["b","c","c","a","a","c","b","b","b","a"],
    "reasoning_p3": ["d","d","b","a","c","b","a","c","d","b"],
    "reasoning_p4": ["c","a","b","a","a","d","b","c","b","a"]
}

print("Answer keys loaded for:")
for key, val in answers_data.items():
    if val[0] != "Not extracted yet" and val[0] != "Not available yet":
        print(f"  {key}: {len(val)} answers")
    else:
        print(f"  {key}: {val[0]}")

total_extracted = sum([len(v) for k, v in answers_data.items() if v[0] not in ["Not extracted yet", "Not available yet"]])
print(f"\nTotal answers extracted: {total_extracted}")
