import json
import re
import os

def parse_mdcat_questions(file_path, subject_name):
    """Parse MDCAT question bank with (CORRECT) format"""
    questions = []

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split by Q followed by number
    question_blocks = re.split(r'\n(Q\d+\.)', content)

    i = 1
    while i < len(question_blocks):
        if i + 1 < len(question_blocks):
            question_text = question_blocks[i + 1].strip()

            # Split into lines
            lines = [line.strip() for line in question_text.split('\n') if line.strip()]

            if not lines:
                i += 2
                continue

            # First line is the question
            question = lines[0]

            # Extract options
            options = []
            correct_answer = -1

            for line in lines[1:]:
                # Check for "Correct Answer: X" or "Answer: X" format
                if line.startswith('Correct Answer:') or line.startswith('Answer:'):
                    answer_letter = line.replace('Correct Answer:', '').replace('Answer:', '').strip().upper()
                    if answer_letter == 'A':
                        correct_answer = 0
                    elif answer_letter == 'B':
                        correct_answer = 1
                    elif answer_letter == 'C':
                        correct_answer = 2
                    elif answer_letter == 'D':
                        correct_answer = 3
                    continue

                # Match option pattern A) text or A) text (CORRECT)
                match = re.match(r'^([A-D])\)\s*(.+?)(?:\s*\(CORRECT\))?$', line, re.IGNORECASE)
                if match:
                    option_letter = match.group(1).upper()
                    option_text = match.group(2).strip()

                    # Check if this is the correct answer (CORRECT format)
                    if '(CORRECT)' in line.upper():
                        if option_letter == 'A':
                            correct_answer = 0
                        elif option_letter == 'B':
                            correct_answer = 1
                        elif option_letter == 'C':
                            correct_answer = 2
                        elif option_letter == 'D':
                            correct_answer = 3

                    options.append(option_text)

            # Add question if valid
            if question and len(options) == 4 and correct_answer != -1:
                questions.append({
                    "question": question,
                    "topic": "",
                    "options": options,
                    "correctAnswer": correct_answer
                })

        i += 2

    return questions

# Process MDCAT files
mdcat_dir = r"F:\mdcat\mdcat-companion\Question bank\Questions bank for Mdcat"
output_dir = r"F:\mdcat\mdcat-companion\app\data"

files_to_process = [
    ('biology.txt', 'biology'),
    ('English.txt', 'english'),
    ('logical reasnoning.txt', 'logical'),
    ('physics.txt', 'physics')
]

print("Parsing Questions bank for MDCAT...\n")

for filename, subject in files_to_process:
    file_path = os.path.join(mdcat_dir, filename)
    if os.path.exists(file_path):
        print(f"Processing {subject}...")
        questions = parse_mdcat_questions(file_path, subject)

        # Load existing questions
        output_file = os.path.join(output_dir, f'{subject}.json')
        existing_questions = []
        if os.path.exists(output_file):
            try:
                with open(output_file, 'r', encoding='utf-8') as f:
                    existing_questions = json.load(f)
            except:
                existing_questions = []

        # Combine and remove duplicates
        all_questions = existing_questions + questions

        seen = set()
        unique_questions = []
        for q in all_questions:
            q_text = q.get('question', '').strip()
            if q_text and q_text not in seen:
                seen.add(q_text)
                unique_questions.append(q)

        # Save
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(unique_questions, f, indent=2, ensure_ascii=False)

        print(f"[OK] {subject}: {len(questions)} new questions found, total: {len(unique_questions)}")
    else:
        print(f"[X] File not found: {file_path}")

print("\nMDCAT parsing complete!")
