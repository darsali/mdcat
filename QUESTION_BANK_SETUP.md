# Question Bank System - Dynamic Test Generation

## Overview
Aapki MDCAT Companion website ab dynamic test generation system use karti hai. Har test mein random questions milte hain jo Question Bank folder se load hote hain.

## Features

### 1. **Dynamic Question Loading**
- Question bank automatically load hota hai jab website start hoti hai
- Total **622 questions** available hain:
  - Biology: 240 questions
  - Chemistry: 212 questions
  - Physics: 40 questions
  - English: 80 questions
  - Logical Reasoning: 50 questions

### 2. **Random Test Generation**
- Har test mein questions randomly shuffle hote hain
- User ko har baar different questions milte hain
- Subject-wise ya full MDCAT test dono options available hain

### 3. **Test Types**

#### Subject-wise Test:
- User specific subjects select kar sakta hai
- Har subject se **50 questions** randomly select hote hain
- Questions shuffled order mein aate hain

#### Full MDCAT Test:
- Sabhi subjects automatically select hote hain
- Distribution KMU MDCAT 2024 ke mutabiq:
  - Biology: **68 MCQs**
  - Chemistry: **54 MCQs**
  - Physics: **54 MCQs**
  - English: **18 MCQs**
  - Logical Reasoning: **6 MCQs**
- Total **200 MCQs** (3 hours 30 minutes)

## File Structure

```
mdcat-companion/
├── Question bank/           # Original question files
│   ├── biology 1 test.txt
│   ├── chemestry.txt
│   ├── physic.txt
│   ├── English.txt
│   └── logical reason.txt
│
├── app/
│   ├── data/               # Parsed JSON questions
│   │   ├── biology.json
│   │   ├── chemistry.json
│   │   ├── physics.json
│   │   ├── english.json
│   │   └── logical.json
│   │
│   ├── utils/              # Utility functions
│   │   ├── testGenerator.ts
│   │   └── shuffleQuestions.ts
│   │
│   └── page.tsx            # Main application
│
└── parse_question_bank.py  # Question parser script
```

## How It Works

### 1. Question Parsing
Python script `parse_question_bank.py` Question bank folder ke text files ko parse kar ke JSON mein convert karti hai:

```bash
python parse_question_bank.py
```

### 2. Question Loading
Website load hote hi:
- `loadQuestionBank()` function sabhi JSON files ko import karta hai
- Question bank state mein store ho jaata hai
- Console mein question counts display hote hain

### 3. Test Generation
Jab user test start karta hai:
- Selected subjects ke questions load hote hain
- Questions randomly shuffle hote hain
- Required number of questions select hote hain
- Test start ho jaata hai

## Adding New Questions

Naye questions add karne ke liye:

1. **Question bank folder mein file edit karein:**
   - Format: `Question - Answer options with ✓ for correct answer`
   - Example:
     ```
     Biology Question - Question text here

     A: Option 1 | B: Option 2 ✓ | C: Option 3 | D: Option 4
     ```

2. **Parser script run karein:**
   ```bash
   python parse_question_bank.py
   ```

3. **Development server restart karein:**
   ```bash
   npm run dev
   ```

## Benefits

✅ **Har test unique hai** - Random question selection se har test different hota hai
✅ **Scalable** - Aap unlimited questions add kar sakte hain
✅ **Easy to update** - Bas text file edit karo aur parser run karo
✅ **Subject flexibility** - Users apni pasand ke subjects select kar sakte hain
✅ **MDCAT pattern** - Original MDCAT exam pattern ke according

## Running the Application

1. **Development mode:**
   ```bash
   npm run dev
   ```
   Server: http://localhost:3000 (ya 3001 agar 3000 busy ho)

2. **Production build:**
   ```bash
   npm run build
   npm start
   ```

## Testing

Website test karne ke liye:
1. Browser mein http://localhost:3001 open karein
2. "Start Practice Test" button click karein
3. Subjects select karein
4. Test start karein
5. Check karein ke har test mein different questions aa rahe hain

## Technical Details

- **Question Bank Type:** TypeScript interfaces for type safety
- **Shuffle Algorithm:** Fisher-Yates shuffle for randomization
- **State Management:** React hooks (useState, useEffect)
- **Dynamic Imports:** Async loading of question JSON files
- **Question Count per Test:**
  - Subject-wise: 50 questions per subject
  - Full MDCAT: Biology 68, Chemistry 54, Physics 54, English 18, Logical 6 (Total 200)

## Support

Agar koi issue ho ya questions add karne mein help chahiye:
1. `parse_question_bank.py` script dekho
2. Question format check karo
3. Console errors check karo browser mein
4. JSON files validate karo `app/data/` folder mein


