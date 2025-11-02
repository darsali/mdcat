import json
import re
import os

def parse_ecat_questions(file_path, subject_name):
    """Parse ECAT question bank file and convert to JSON format"""
    questions = []

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split by double newlines to get question blocks
    blocks = content.strip().split('\n\n')

    current_question = None
    options = []
    correct_answer = None

    for block in blocks:
        lines = [line.strip() for line in block.split('\n') if line.strip()]

        if not lines:
            continue

        # Check if this is a question (doesn't start with A), B), C), D) or Answer:)
        if lines[0] and not lines[0].startswith(('A)', 'B)', 'C)', 'D)', 'Answer:')):
            # Save previous question if exists
            if current_question and options and correct_answer is not None:
                questions.append({
                    "question": current_question,
                    "options": options,
                    "correctAnswer": correct_answer
                })

            # Start new question
            current_question = lines[0]
            options = []
            correct_answer = None

            # Check if options are in the same block
            for line in lines[1:]:
                if line.startswith('A)'):
                    options.append(line[2:].strip())
                elif line.startswith('B)'):
                    options.append(line[2:].strip())
                elif line.startswith('C)'):
                    options.append(line[2:].strip())
                elif line.startswith('D)'):
                    options.append(line[2:].strip())
                elif line.startswith('Answer:'):
                    answer_letter = line.replace('Answer:', '').strip()
                    if answer_letter == 'A':
                        correct_answer = 0
                    elif answer_letter == 'B':
                        correct_answer = 1
                    elif answer_letter == 'C':
                        correct_answer = 2
                    elif answer_letter == 'D':
                        correct_answer = 3
        else:
            # This block contains options or answer
            for line in lines:
                if line.startswith('A)'):
                    options.append(line[2:].strip())
                elif line.startswith('B)'):
                    options.append(line[2:].strip())
                elif line.startswith('C)'):
                    options.append(line[2:].strip())
                elif line.startswith('D)'):
                    options.append(line[2:].strip())
                elif line.startswith('Answer:'):
                    answer_letter = line.replace('Answer:', '').strip()
                    if answer_letter == 'A':
                        correct_answer = 0
                    elif answer_letter == 'B':
                        correct_answer = 1
                    elif answer_letter == 'C':
                        correct_answer = 2
                    elif answer_letter == 'D':
                        correct_answer = 3

    # Don't forget the last question
    if current_question and options and correct_answer is not None:
        questions.append({
            "question": current_question,
            "options": options,
            "correctAnswer": correct_answer
        })

    return questions

# Process all ECAT files
ecat_dir = r"F:\mdcat\mdcat-companion\Question bank\Qeustion bank Ecat"
output_dir = r"F:\mdcat\mdcat-companion\app\data"

files_to_process = [
    ('biology.txt', 'biology'),
    ('Physics.txt', 'physics'),
    ('Mathematics.txt', 'mathematics'),
    ('Chemisty.txt', 'chemistry'),
    ('English.txt', 'english')
]

for filename, subject in files_to_process:
    file_path = os.path.join(ecat_dir, filename)
    if os.path.exists(file_path):
        print(f"Processing {subject}...")
        questions = parse_ecat_questions(file_path, subject)

        # Update existing JSON file or create new one
        output_file = os.path.join(output_dir, f'{subject}.json')

        # Load existing questions if file exists
        existing_questions = []
        if os.path.exists(output_file):
            try:
                with open(output_file, 'r', encoding='utf-8') as f:
                    existing_questions = json.load(f)
            except:
                existing_questions = []

        # Combine with ECAT questions (avoid duplicates)
        all_questions = existing_questions + questions

        # Remove duplicates based on question text
        seen = set()
        unique_questions = []
        for q in all_questions:
            q_text = q.get('question', '').strip()
            if q_text and q_text not in seen:
                seen.add(q_text)
                unique_questions.append(q)

        # Save to JSON
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(unique_questions, f, indent=2, ensure_ascii=False)

        print(f"[OK] {subject}: {len(questions)} ECAT questions added, total: {len(unique_questions)}")
    else:
        print(f"[X] File not found: {file_path}")

print("\nECAT question bank parsing complete!")
