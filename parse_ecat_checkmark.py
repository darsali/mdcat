import json
import re
import os

def parse_ecat_checkmark_questions(file_path, subject_name):
    """Parse ECAT question bank file with checkmark format"""
    questions = []

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove subject header if present
    content = re.sub(r'^[A-Z]+\d*\.', '', content).strip()

    # Split by question numbers (e.g., "1.", "2.", etc.)
    question_blocks = re.split(r'\n(\d+)\.\s+', content)

    # Process blocks
    i = 1
    while i < len(question_blocks):
        if i + 1 < len(question_blocks):
            question_text = question_blocks[i + 1].strip()

            # Extract question and options
            lines = question_text.split('\n')
            question = lines[0].strip()

            options = []
            correct_answer = -1

            for line in lines[1:]:
                line = line.strip()
                if not line:
                    continue

                # Check for option with letter prefix
                if line.startswith('a.') or line.startswith('a)'):
                    opt = re.sub(r'^a[.)]\s*', '', line).replace('✓', '').strip()
                    options.append(opt)
                    if '✓' in line:
                        correct_answer = 0
                elif line.startswith('b.') or line.startswith('b)'):
                    opt = re.sub(r'^b[.)]\s*', '', line).replace('✓', '').strip()
                    options.append(opt)
                    if '✓' in line:
                        correct_answer = 1
                elif line.startswith('c.') or line.startswith('c)'):
                    opt = re.sub(r'^c[.)]\s*', '', line).replace('✓', '').strip()
                    options.append(opt)
                    if '✓' in line:
                        correct_answer = 2
                elif line.startswith('d.') or line.startswith('d)'):
                    opt = re.sub(r'^d[.)]\s*', '', line).replace('✓', '').strip()
                    options.append(opt)
                    if '✓' in line:
                        correct_answer = 3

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

# Process all ECAT checkmark format files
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
        questions = parse_ecat_checkmark_questions(file_path, subject)

        # Update existing JSON file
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

print("\nECAT checkmark question bank parsing complete!")
