import json
import re
import os

def parse_question_file(file_path, subject_name):
    """Parse question file and extract questions with answers"""
    questions = []

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # Skip empty lines and headers
        if not line or line == 'BIOLOGY' or line.startswith('Biology Paper'):
            i += 1
            continue

        # Check if this is a question (doesn't start with A:, B:, C:, D:)
        if not line.startswith(('A:', 'B:', 'C:', 'D:')):
            question_text = line

            # Look for options in next few lines
            j = i + 1
            options = []
            correct_answer = 0

            # Skip empty lines after question
            while j < len(lines) and not lines[j].strip():
                j += 1

            # Check if next non-empty line has options
            if j < len(lines):
                options_line = lines[j].strip()

                # Parse options like: A: option1 | B: option2 | C: option3 | D: option4 ✓
                if '|' in options_line and options_line.startswith('A:'):
                    parts = options_line.split('|')
                    for idx, part in enumerate(parts):
                        part = part.strip()
                        # Remove A:, B:, C:, D: prefix
                        option_text = re.sub(r'^[A-D]:\s*', '', part)
                        # Check if this is correct answer (has ✓)
                        if '✓' in option_text:
                            correct_answer = idx
                            option_text = option_text.replace('✓', '').strip()
                        options.append(option_text)

                    # Only add if we have valid options
                    if len(options) > 0:
                        questions.append({
                            'question': question_text,
                            'topic': '',
                            'options': options,
                            'correctAnswer': correct_answer
                        })

                    i = j + 1
                else:
                    i += 1
            else:
                i += 1
        else:
            i += 1

    return questions

def main():
    question_bank_dir = 'Question bank'
    output_dir = 'app/data'

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Map files to subjects
    file_mapping = {
        'biology 1 test.txt': 'biology',
        'chemestry.txt': 'chemistry',
        'physic.txt': 'physics',
        'English.txt': 'english',
        'logical reason.txt': 'logical'
    }

    all_questions = {}

    for filename, subject in file_mapping.items():
        file_path = os.path.join(question_bank_dir, filename)
        if os.path.exists(file_path):
            print(f"Parsing {filename}...")
            questions = parse_question_file(file_path, subject)
            all_questions[subject] = questions
            print(f"  Found {len(questions)} questions for {subject}")

            # Print first question as sample
            if questions:
                print(f"  Sample: {questions[0]['question'][:50]}...")
                print(f"  Options: {len(questions[0]['options'])}")

            # Save individual subject file
            with open(os.path.join(output_dir, f'{subject}.json'), 'w', encoding='utf-8') as f:
                json.dump(questions, f, indent=2, ensure_ascii=False)

    # Save combined file
    with open(os.path.join(output_dir, 'all_questions.json'), 'w', encoding='utf-8') as f:
        json.dump(all_questions, f, indent=2, ensure_ascii=False)

    print(f"\nTotal subjects: {len(all_questions)}")
    print(f"Total questions: {sum(len(q) for q in all_questions.values())}")
    print(f"\nFiles saved in {output_dir}/")

if __name__ == '__main__':
    main()
