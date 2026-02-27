# Microsoft AI & Automation Session - Speaker Notes & Talking Points
## Engineering Foundation Students Workshop
**Date:** February 27, 2026  
**Duration:** Approximately 60 minutes (3 demos × 15-20 minutes each)

---

## 📋 SESSION OVERVIEW

**Objective:** Demonstrate three real-world applications of AI and Python, progressing from automation basics to machine learning to ethical AI.

**Key Message:** "AI is not just about complex algorithms—it's about solving real problems responsibly."

**Learning Outcomes:**
- Students understand how Python automates tedious tasks
- Students grasp foundational ML concepts and predictions
- Students think critically about AI ethics and fairness

---

## 🎯 DEMO 1: FILE AUTOMATION (15 minutes)

### Opening Remarks (2 minutes)

"Let's start with something relatable. How many of you have a messy Downloads folder? 📁

In the real world, companies deal with thousands of files daily—PDFs, images, spreadsheets, documents. Manually organizing them would take hours. But with Python, we can automate this in seconds.

Today, I'm showing you a script that demonstrates **why Python is transformative**: we're replacing hours of manual work with a program that runs in under a minute."

---

### Part 1: Setting the Scene (2 minutes)

**What to Say:**
```
"Imagine you work at a company that receives 10,000 files per month:
• Client reports (PDFs)
• Marketing images (JPGs, PNGs)
• Data exports (CSVs)
• Meeting notes (DOCs, TXTs)

Without automation:
❌ Someone spends hours manually sorting
❌ Files get misplaced
❌ No consistent organization
❌ Prone to human error

With Python automation:
✅ Instant organization
✅ Consistent structure
✅ No human error
✅ Scalable to millions of files
✅ Automated reporting

This is the power of automation."
```

---

### Part 2: Explain the Code Structure (4 minutes)

**Point 1: Dictionary for Organization**
```python
FILE_CATEGORIES = {
    'PDFs': ['.pdf'],
    'Images': ['.jpg', '.jpeg', '.png', '.gif'],
    'CSVs': ['.csv', '.xlsx', '.xls'],
    'Documents': ['.doc', '.docx', '.txt'],
    'Videos': ['.mp4', '.avi', '.mov'],
    'Audio': ['.mp3', '.wav', '.flac'],
}
```

"What to Say:"
"This is the brain of our system. We define categories and file extensions.
Think of it like a filing cabinet with labeled drawers. The computer now 'knows' 
what files belong where. This is **data-driven decision making**—the computer makes 
decisions based on rules we define."

**Point 2: Breaking Tasks into Functions**
"Notice how we break the problem into smaller functions:
1. `get_file_extension()` - identifies what type of file it is
2. `get_file_category()` - determines which category it belongs to
3. `create_category_folders()` - prepares the storage space
4. `organize_files()` - moves files to correct locations
5. `generate_automation_report()` - creates a summary

This is **modular programming** - a core principle in software engineering.
Each function does ONE thing well. Easy to test, debug, and maintain."

**Point 3: Error Handling**
"Notice we use try-except blocks. Real-world code must handle failures gracefully.
What if a file is locked? What if there's no disk space? Good code anticipates problems."

---

### Part 3: Live Execution & Results (5 minutes)

**Before Running:**
"I've prepared a test folder with 10 files - PDFs, images, CSVs, documents, videos, audio files.
Let me run the script and you'll see it in action."

**While Running - Point Out:**
1. **Creation Phase:**
   "See the ✓ symbols? That means folders are being created. We now have organized directories."

2. **Organization Phase:**
   "Watch as each file gets moved to its category:
   • sample_report.pdf → PDFs/
   • image1.jpg → Images/
   • data.csv → CSVs/
   
   This is happening automatically in seconds. Imagine 10,000 files!"

3. **Report Generation:**
   "The script creates a detailed report. In a real company, this goes to the manager:
   'We processed 10 files. 2 went to Images, 1 to PDFs, etc.'
   This is **data you can act on**."

**After Execution:**
"Boom. Done. 10 files organized correctly. In a real business scenario, this runs 
on a schedule—maybe every hour, every day. No human intervention needed."

---

### Part 4: Real-World Applications (2 minutes)

"Where do companies use this?

🏢 **E-Commerce:** Automatically sort product photos by category
🏥 **Healthcare:** Organize medical records by patient ID
🏦 **Finance:** Categorize invoices, receipts, statements
📚 **Education:** Sort student assignments by course
⚖️ **Legal:** Organize case documents by case number
🎬 **Media:** Organize video footage by date, resolution, codec

The principle is always the same: **Extract information → Categorize → Organize → Report**"

---

### Discussion Questions to Ask Students

1. "What would break this script?" (edge cases: special characters, unknown extensions)
2. "How would you modify it to organize by date instead of type?"
3. "What if files are in nested folders?" (recursion concept)
4. "Could this run on thousands of files?" (yes, absolutely - scalability)
5. "What if two people run it simultaneously?" (concurrency/locking issues)

---

## 🚀 DEMO 2: MACHINE LEARNING (18 minutes)

### Opening Remarks (2 minutes)

"Now we're moving from simple automation to **actual intelligence**.

What if I told you a computer could predict exam scores just by knowing 
how many hours someone studied? That's machine learning.

We're going to build a model that learns patterns from data and makes predictions.
This is the foundation of Netflix recommendations, medical diagnosis AI, 
and stock market prediction."

---

### Part 1: The Problem Setup (3 minutes)

**What to Say:**
```
"Let me pose a real problem:

A school wants to predict which students might struggle on the exam.
They want to intervene early - offer tutoring, extra help.

They have 10 years of historical data:
• How many hours each student studied
• What score they got on the exam

QUESTION: Can we build a model to predict exam scores?

If a student studied 7.5 hours, what would you guess their score would be?
[Let students guess]

With machine learning, the computer doesn't guess - it learns from data 
and makes informed predictions.

The beauty? Once trained, the model can predict scores for ANY study hour amount."
```

---

### Part 2: Explain the ML Workflow (4 minutes)

**Step 1: Data Collection**
```
"We collected data on 10 students:
  Study Hours | Exam Score
  1 hour      | 35
  2 hours     | 42
  3 hours     | 50
  ...
  10 hours    | 95

Notice the pattern? More study hours → Higher scores. Linear relationship."
```

**Step 2: Training the Model**
```python
model = LinearRegression()
model.fit(study_hours, exam_scores)
```

"What to Say:"
"We give the data to the algorithm. It runs mathematical calculations to find 
the BEST line that fits through these points.

Think of it like drawing a straight line through dots on a graph.
The line minimizes the distance to all points. This line REPRESENTS the relationship 
the model learned.

The result:
Score = 6.78 × Hours + 29.73

What does this mean?
• Slope (6.78): For every extra hour studied, score increases by 6.78 points
• Intercept (29.73): A student with 0 hours study gets about 30 points (baseline)

This is the model's 'understanding' of the relationship."

**Step 3: Making Predictions**
```
"Now comes the magic. For someone who studied 7.5 hours:
Score = 6.78 × 7.5 + 29.73 = 80.55 points

The model never saw this data point before, but it can predict it."
```

**Step 4: Evaluating Performance**
```
"We measure accuracy with R² Score: 99.52%

This means our model explains 99.52% of the variance in exam scores.
In other words: IT'S INCREDIBLY ACCURATE.

RMSE (error): 1.35 points

Our predictions are off by about 1 point on average. That's excellent."
```

---

### Part 3: Live Execution & Visualization (6 minutes)

**Before Running:**
"I'm going to run this model. Watch for three things:
1. The math behind the scenes
2. The prediction for 7.5 hours
3. A beautiful visualization"

**While Running - Narrate:**
1. **Dataset Creation:**
   "Creating our training data... 10 students, study hours from 1 to 10."

2. **Model Training:**
   "The algorithm is finding the best-fit line through these points.
   It learns: Score = 6.78 × Hours + 29.73
   
   Think about what happened: hundreds of math calculations condensed 
   into one simple equation."

3. **Making Predictions:**
   "For 7.5 hours of study:
   Predicted score: 80.55 points
   
   The student should probably pass (assuming 70 is passing).
   This prediction could be used to identify at-risk students."

4. **Showing Visualization:**
   "Look at this graph:
   • Blue dots: Real students and their scores
   • Red line: Our model's prediction line
   • Green star: Our prediction for 7.5 hours
   
   Notice how perfectly the line fits through the points?
   That high accuracy comes through in the R² = 0.9952."

---

### Part 4: Explain Key ML Concepts (3 minutes)

**Concept 1: Supervised Learning**
"We have INPUT (study hours) and OUTPUT (test scores).
We're teaching the computer: 'Here's the input, here's what should happen.'
This is supervised learning - like having a teacher show you answers."

**Concept 2: Regression vs Classification**
"Regression: Predict continuous numbers (tomorrow's stock price, temperature, exam score)
Classification: Predict categories (spam or not spam, cat or dog, pass or fail)

We used regression here. Tomorrow we'll show classification."

**Concept 3: Train vs Test**
"Ideally, we'd split data:
- 80% for training (teach the model)
- 20% for testing (verify it works)

This prevents 'overfitting' - where the model memorizes data instead of learning."

**Concept 4: Real-World Applications**
"Machine learning is everywhere:
🎬 Netflix: 'Customers like you watched these shows'
🚗 Tesla: Self-driving car predicts if pedestrian will cross
🏥 Hospitals: Models predict if patient needs immediate surgery
💰 Banks: Credit score models predict loan default risk
📧 Gmail: Spam detection - is this email spam or not?

All follow the same pattern: Data → Train → Predict → Evaluate"

---

### Discussion Questions

1. "What if we only had 2 students' data? Would the model still work?" (unreliable with little data)
2. "What if all 10 students scored 80 regardless of hours studied?" (no relationship to learn)
3. "Could this predict negative scores?" (yes, if hours is negative - need domain knowledge)
4. "How would this help a school?" (identify at-risk students, allocate tutoring resources)
5. "What assumptions are we making?" (linear relationship, historical data predicts future)

---

## ⚖️ DEMO 3: RESPONSIBLE AI & BIAS (18 minutes)

### Opening Remarks (3 minutes)

**What to Say:**
```
"This is the most important demo of the day.

AI is powerful. But power without responsibility is dangerous.

In 2018, Amazon built an AI hiring system. It seemed brilliant - 
automate resume screening. But it had a major problem:

Amazon discovered their model discriminated against women.

Why? The training data came from their past hires.
Historically, they'd hired more men in technical roles.
The AI learned this pattern and perpetuated it.

A well-intentioned system. Good engineers. But biased outcome.

Today, I'm showing you HOW this happens, WHY it's a problem, 
and WHAT to do about it.

This is not optional. This is fundamental to being a responsible AI practitioner."
```

---

### Part 1: The Problem (4 minutes)

**Real-World Examples:**

"Let me give you actual examples of AI bias:

1️⃣ **Facial Recognition (2018 - MIT Study)**
   - Misclassification rate for dark-skinned females: 34%
   - Misclassification rate for light-skinned males: 0.8%
   - Same algorithm, wildly different accuracy by skin tone
   - Why? Training data had mostly light-skinned faces

2️⃣ **Loan Approval (2019 - Apple Card)**
   - Apple/Goldman Sachs algorithm allegedly gave lower credit to women than men
   - Same income, same credit score, different outcomes
   - Algorithm learned gender as a proxy for creditworthiness (bias!)

3️⃣ **Criminal Risk Assessment (2016)**
   - COMPAS algorithm predicts if criminals will reoffend
   - Black defendants: 45% false positive rate
   - White defendants: 23% false positive rate
   - Biased data → biased decisions → some go to jail unfairly

4️⃣ **Medical Imaging (2019)**
   - Model trained on mostly White patients
   - Failed on other ethnic groups
   - Healthcare disparities automated into algorithms

5️⃣ **Job Recommendations (ongoing)**
   - LinkedIn, Indeed algorithms may recommend jobs based on historical hiring
   - If a field historically excludes groups, algorithm perpetuates that

PATTERN: Biased historical data → Biased AI system → Real harm to real people"

---

### Part 2: How Bias Enters AI Systems (3 minutes)

**The Bias Pipeline:**

```
1. HISTORICAL DATA
   ↓
   Company has hired mostly one group historically
   (intentional discrimination, systemic issues, etc.)
   
2. TRAINING
   ↓
   Algorithm says: "I see a pattern. Group X gets hired, Group Y doesn't."
   
3. ENCODING
   ↓
   The pattern becomes embedded in the model
   (even if we don't explicitly put it there)
   
4. DEPLOYMENT
   ↓
   The biased model is used for real hiring decisions
   
5. PERPETUATION
   ↓
   Biased decisions happen again and again
   Systemic problem amplified by technology
   
6. HARM
   ↓
   Real people don't get jobs, loans, parole, etc.
```

**Key Insight:**
"The algorithm didn't 'decide' to discriminate. We did. By:
- Feeding it biased data
- Not checking for fairness
- Not including diverse perspectives
- Treating it as an objective black box when it's not"

---

### Part 3: Live Demonstration (6 minutes)

**Setup (1 minute):**
"I've created a simple hiring AI. It scores resumes based on:
- Years of experience (fair factor)
- Zip code (unfair factor - intentionally biased)

I'll show you candidates from two zip codes. Watch what happens."

**During Execution - Narrate the Data (2 minutes):**

"Here's our training data:
- Zip 10001: 5 candidates hired with 4-8 years experience
- Zip 75001: 5 candidates NOT hired despite 4-8 years experience

Historical hiring was biased. Now the AI learns this."

"Watch the AI scores:
- Zip 10001: Average 87.2, Acceptance rate: 100%
- Zip 75001: Average 53.0, Acceptance rate: 0%

Identical experience. Different outcomes. Why?
Because the algorithm learned: 'Zip 75001 = reject'"

**Fairness Check (2 minutes):**
"Now I'm running a fairness audit. Watch it detect the bias using the 4/5 rule:

'If selection rate for one group is less than 80% of another, that's discrimination'

For Zip 75001:
- Selection rate: 0% (zero people accepted)
- Reference group rate: 100%
- Ratio: 0%
- ⚠️ BIAS ALERT: Ratio is below 80% threshold!

The algorithm DETECTS the unfairness. This is how we audit systems."

**Showing the Solution (1 minute):**
"Now watch what happens when I remove zip code from the algorithm:

Both groups now score identically: 88.0 average
Both groups have 100% acceptance rate
Fair treatment for everyone

The bias is gone because we removed the discriminatory variable."

---

### Part 4: Microsoft Responsible AI Principles (4 minutes)

**Principle 1: Fairness**
```
"DEFINITION: AI systems should treat all people fairly

This means:
✓ Similar outcomes for similar people
✓ Not discriminating against protected groups
✓ Actively testing for bias
✓ Acknowledging historical injustices

Why it matters:
- Legal requirement (Civil Rights Act, Equal Employment Opportunity)
- Ethical imperative (don't harm people)
- Business risk (reputation damage, lawsuits)

In our demo: We detected unfairness and fixed it."
```

**Principle 2: Accountability**
```
"DEFINITION: Someone must take responsibility for AI systems

This means:
✓ Clear ownership - who's accountable?
✓ Transparency - what decisions does it make?
✓ Explainability - can humans understand it?
✓ Processes for correction - what if it fails?

In your career, YOU might be that person.
If the AI system you build discriminates, that's on you.
Even if 'the algorithm decided.'"
```

**Principle 3: Transparency**
```
"DEFINITION: People deserve to understand AI decisions

This means:
✓ Explain how the AI works
✓ Show what factors influence decisions
✓ Be honest about limitations
✓ Let affected people appeal

Example: A bank's AI denies your loan.
You deserve to know:
- Was it credit score? Income? Zip code?
- What factors could improve your chances?
- Can you appeal?"
```

**Principle 4: Inclusiveness**
```
"DEFINITION: Include diverse perspectives in AI development

This means:
✓ Diverse teams build better, less-biased AI
✓ Include affected communities in design
✓ Test with different user groups
✓ Think about edge cases and minorities

Why? A team of six men might not see bias that excludes women.
A team from wealthy areas might not see bias against poor neighborhoods.
Diversity is a feature, not a bug."
```

**Principle 5: Reliability & Safety**
```
"DEFINITION: AI must work as intended and not cause harm

This means:
✓ Extensive testing for edge cases
✓ Robust error handling
✓ Continuous monitoring
✓ Quick response to issues

Medical AI must be reliable - wrong diagnosis can kill people.
Self-driving cars must be reliable - bugs cost lives."
```

---

### Part 5: What Should YOU Do? (2 minutes)

**As a Developer/Engineer:**
```
1. TEST FOR BIAS
   - Before deployment, audit your model
   - Check outcomes across demographic groups
   - Use fairness metrics and tools
   
2. DOCUMENT LIMITATIONS
   - "This model was trained on X data"
   - "It may not work well for Y populations"
   - Be honest about edge cases
   
3. INCLUDE DIVERSITY
   - Work with people different from you
   - Ask uncomfortable questions
   - Challenge assumptions
   
4. MONITOR CONTINUOUSLY
   - Don't assume the model stays fair over time
   - Regularly check performance by group
   - Be ready to retrain or remove the system
   
5. ADVOCATE
   - Push back on unethical practices
   - Propose better processes
   - Be the person who says "wait, is this fair?"
```

**Real-World Tools:**
```
✓ Fairlearn (Microsoft's open-source library)
✓ AI Fairness 360 (IBM)
✓ LIME (explains individual predictions)
✓ SHAP (explains model decisions)

These tools help you detect and mitigate bias."
```

---

### Discussion Questions

1. "What's the difference between bias and discrimination?" (Bias is preference; discrimination is harmful treatment. Bias often leads to discrimination)

2. "Can AI ever be completely unbiased?" (No. Every system reflects choices made by humans. The goal is reducing harm, not achieving perfection)

3. "If historical data has bias, can we use it?" (Carefully. Clean it, acknowledge limitations, test extensively)

4. "Who's responsible when biased AI harms someone?" (Multiple parties: developers, companies, regulators. Shared responsibility)

5. "What would you do if your company wanted to use a factor you thought was discriminatory?" (This is a real dilemma. Escalate, propose alternatives, document concerns, potentially resign if unresolved)

---

## 🎓 CLOSING REMARKS (2 minutes)

**What to Say:**
```
"Over the last hour, we've covered three core themes:

1. AUTOMATION: AI solves real problems
   - Repeatable, predictable tasks
   - Scales infinitely
   - Frees humans for creative work

2. MACHINE LEARNING: AI learns from data
   - Makes predictions on new situations
   - Foundation for advanced AI
   - Powers modern technology

3. RESPONSIBLE AI: AI must be ethical
   - Bias is real and often invisible
   - We have tools to detect it
   - Building fair AI is YOUR responsibility

KEY TAKEAWAY:
AI is not magic. It's software. And like all software, it reflects
the values, biases, and intentions of the people who built it.

YOU are the people who will build the next generation of AI.

The question is: What values will you build into it?

Will you build systems that:
✓ Solve real problems?
✓ Work fairly for everyone?
✓ Respect human dignity?
✓ Include diverse perspectives?

Or will you build systems that perpetuate harm?

The choice is yours. The responsibility is real.

Thank you."
```

---

## 📊 TECHNICAL QUICK REFERENCE

### Setup Commands
```bash
# Navigate to the project
cd /Users/adithyasaladi/Personal/Sessions/CU202602/PythonDemo

# Test data folder has sample files
cd data

# Run each demo
/Users/adithyasaladi/Personal/Sessions/CU202602/.venv/bin/python ../file_automation.py
/Users/adithyasaladi/Personal/Sessions/CU202602/.venv/bin/python ../ml_demo.py
/Users/adithyasaladi/Personal/Sessions/CU202602/.venv/bin/python ../responsible_ai_demo.py
```

### Troubleshooting
- If Python packages missing: Run install commands in setup section
- If environment not activated: Use the full path shown above
- If visualization doesn't show: That's okay - the PNG is saved anyway

---

## 🎤 PRESENTATION TIPS

**Delivery:**
- Speak slowly - students are taking in a lot
- Pause for questions - don't just lecture
- Make eye contact with different students
- Use gestures to emphasize points

**Timing:**
- Don't rush the demos - let them sink in
- If you go over time, it's better to skip discussion questions than rush
- Prioritize: Fairness > Machine Learning Internals > Automation Details

**Engagement:**
- Ask for volunteers to suggest what code should do
- Invite predictions before showing results
- Make it about real-world impact, not just code
- Tell stories (Amazon hiring, facial recognition failures, etc.)

**Practice:**
- Run through the demos at least once before presenting
- Time yourself
- Prepare for the "but what about..." questions
- Have backup explanations if students seem confused

---

## ❓ ANTICIPATED Q&A

**Q: "Can AI be completely unbiased?"**
A: No. Every system reflects human choices. Goal is minimizing harm, detecting bias, correcting it.

**Q: "How do we know what's fair?"**
A: Define metrics (equal accuracy, equal acceptance rates). Test regularly. Include diverse perspectives.

**Q: "What if bias is in the data we can't control?"**
A: Acknowledge it! Document limitations. Test extensively. Don't deploy without fairness checks.

**Q: "Is Python the best language for AI?"**
A: For learning, yes. Production systems use many languages. Python has great libraries (scikit-learn, TensorFlow, etc.)

**Q: "How long does it take to learn machine learning?"**
A: Basics: weeks. Intermediate: months. Advanced: years. It's a journey, not a destination.

**Q: "Can I build AI with just Python?"**
A: For prototyping, yes. Production needs: cloud infrastructure, databases, monitoring, teams.

---

**Good luck with your presentation! 🚀**
