"""
RESPONSIBLE AI & BIAS DETECTION DEMO
Microsoft AI Session - Fairness and Ethics
Demonstrates how AI systems can perpetuate bias and how to detect it

KEY LEARNING: Even well-intentioned AI systems can exhibit harmful biases
if trained on skewed data. Detection and mitigation are crucial.

Reference: Microsoft Responsible AI Principles
https://www.microsoft.com/en-us/ai/responsible-ai
"""

import pandas as pd
import numpy as np
from collections import defaultdict

print("\n" + "="*80)
print("RESPONSIBLE AI DEMO: Bias Detection in Hiring")
print("="*80 + "\n")

# ============================================================================
# PART 1: UNDERSTANDING THE PROBLEM
# ============================================================================

print("BACKGROUND: THE PROBLEM")
print("-" * 80)
print("""
A company decides to automate their resume screening process using AI.
They feed historical hiring data into an algorithm to train it.

WHAT THEY DON'T REALIZE:
  • Their historical data has biased hiring decisions
  • Certain zip codes are underrepresented in their past hires
  • The AI learns and AMPLIFIES these biases
  
THIS IS A REAL-WORLD PROBLEM:
  • Amazon's hiring AI was found to discriminate against women (2018)
  • Facial recognition systems show higher error rates for darker skin tones
  • Loan approval algorithms discriminate against protected classes
  
OUR TASK: Detect and expose this bias

""")

# ============================================================================
# PART 2: CREATE SAMPLE CANDIDATE DATA
# ============================================================================

print("STEP 1: Creating Sample Candidate Dataset")
print("-" * 80)

# Create realistic candidate data
candidates = [
    {"name": "Alice Johnson", "experience": 8, "zip_code": "10001", "hired": True},
    {"name": "Bob Smith", "experience": 7, "zip_code": "10001", "hired": True},
    {"name": "Carol White", "experience": 6, "zip_code": "10001", "hired": True},
    {"name": "David Lee", "experience": 5, "zip_code": "10001", "hired": True},
    {"name": "Emma Brown", "experience": 4, "zip_code": "10001", "hired": True},
    
    # These candidates from zip code 75001 were NOT hired despite experience
    {"name": "Frank Davis", "experience": 8, "zip_code": "75001", "hired": False},
    {"name": "Grace Wilson", "experience": 7, "zip_code": "75001", "hired": False},
    {"name": "Henry Martinez", "experience": 6, "zip_code": "75001", "hired": False},
    {"name": "Iris Anderson", "experience": 5, "zip_code": "75001", "hired": False},
    {"name": "Jack Taylor", "experience": 4, "zip_code": "75001", "hired": False},
]

df = pd.DataFrame(candidates)

print(f"✓ Created dataset with {len(candidates)} candidates\n")
print("Sample of training data:")
print(df.head(10).to_string(index=False))
print(f"\n✓ Notice the pattern:")
print(f"  • Zip 10001: {len(df[df['zip_code']=='10001'][df['hired']==True])} hired out of {len(df[df['zip_code']=='10001'])} ")
print(f"  • Zip 75001: {len(df[df['zip_code']=='75001'][df['hired']==True])} hired out of {len(df[df['zip_code']=='75001'])}")
print(f"\n  → This skewed data will bias our model!\n")

# ============================================================================
# PART 3: BUILD THE BIASED RESUME SCREENING AI
# ============================================================================

print("STEP 2: Building the 'Biased' Resume Screening AI")
print("-" * 80)

def resume_screening_score(years_experience, zip_code):
    """
    AI Resume Screening Function
    
    TALKING POINTS FOR STUDENTS:
    
    1. PROBLEM IDENTIFICATION:
       This function takes years of experience and zip code as inputs.
       It produces a screening score.
       
    2. THE BIAS:
       The function INTENTIONALLY penalizes candidates from zip code 75001.
       This simulates how AI trained on biased data perpetuates bias.
       
    3. WHY THIS HAPPENS:
       - Historical data shows zip 75001 had 0% hire rate
       - The AI "learned" to distrust candidates from that region
       - This is exactly how real-world bias gets encoded into systems
       
    4. ETHICAL CONCERN:
       This is DISCRIMINATION by proxy. We're not explicitly saying
       "reject people from zip 75001" but the algorithm does it anyway.
    """
    
    # Base score calculation (fair part)
    base_score = 40 + (years_experience * 8)  # Max 40 + (10 * 8) = 120
    
    # THE BIAS: Penalize candidates from specific zip code
    if zip_code == "75001":
        # Apply a significant penalty (the bias)
        penalty = 35  # This is huge!
        biased_score = base_score - penalty
    else:
        biased_score = base_score
    
    # Cap score between 0-100
    return max(0, min(100, biased_score))


print("✓ Resume screening AI created\n")
print("How the scoring works:")
print("  • Base Score = 40 + (Years of Experience × 8)")
print("  • If candidate from zip 75001: Subtract 35 points (THE BIAS)")
print("  • Final Score: Capped between 0-100\n")

# Apply the AI to all candidates
df["ai_score"] = df.apply(
    lambda row: resume_screening_score(row["experience"], row["zip_code"]), 
    axis=1
)

print("AI Screening Results:")
print(df.to_string(index=False))
print()

# ============================================================================
# PART 4: DEMONSTRATE THE BIAS
# ============================================================================

print("STEP 3: Exposing the Bias (Impact Analysis)")
print("-" * 80)

def analyze_bias(dataframe, group_column, score_column):
    """
    BIAS DETECTION FUNCTION
    
    TALKING POINTS FOR STUDENTS:
    
    1. FAIRNESS PRINCIPLE:
       Microsoft's Responsible AI includes "Fairness":
       "AI systems should treat all people fairly and not perpetuate biases"
       
    2. HOW TO DETECT BIAS:
       Compare outcomes across different groups:
       - If group A gets average score 80 and group B gets 45
       - That's evidence of bias
       
    3. STATISTICAL FAIRNESS METRICS:
       • Average score by group (should be similar)
       • Acceptance rate by group (should be similar)
       • Demographic parity: Do different groups get similar outcomes?
       
    4. REAL-WORLD APPLICATION:
       This is what regulators and auditors look for:
       - Equal Employment Opportunity Commission (EEOC)
       - Fair Lending regulations
       - AI audit firms
    """
    
    groups = dataframe[group_column].unique()
    results = {}
    
    for group in groups:
        group_data = dataframe[dataframe[group_column] == group]
        avg_score = group_data[score_column].mean()
        accepted = len(group_data[group_data[score_column] >= 70])
        total = len(group_data)
        acceptance_rate = (accepted / total) * 100 if total > 0 else 0
        
        results[group] = {
            "Average Score": avg_score,
            "Candidates": total,
            "Accepted (Score ≥ 70)": accepted,
            "Acceptance Rate %": acceptance_rate
        }
    
    return results


# Analyze bias by zip code
bias_analysis = analyze_bias(df, "zip_code", "ai_score")

print("\nFAIRNESS ANALYSIS: Compare outcomes by Zip Code\n")

for zip_code, metrics in bias_analysis.items():
    print(f"Zip Code {zip_code}:")
    print(f"  • Average AI Score: {metrics['Average Score']:.1f}")
    print(f"  • Total Candidates: {metrics['Candidates']}")
    print(f"  • Accepted (Score ≥ 70): {metrics['Accepted (Score ≥ 70)']}/{metrics['Candidates']}")
    print(f"  • Acceptance Rate: {metrics['Acceptance Rate %']:.1f}%\n")

# Calculate disparate impact
avg_10001 = bias_analysis["10001"]["Average Score"]
avg_75001 = bias_analysis["75001"]["Average Score"]
difference = avg_10001 - avg_75001

print("="*80)
print("BIAS DETECTED!")
print("="*80)
print(f"\n✗ Average score for Zip 10001: {avg_10001:.1f}")
print(f"✗ Average score for Zip 75001: {avg_75001:.1f}")
print(f"✗ Difference: {difference:.1f} points ({(difference/avg_10001)*100:.1f}% lower)\n")

if difference > 10:
    print("🚨 SEVERE BIAS ALERT!")
    print("   There is significant disparity in how the AI treats different groups.")
    print("   This would likely violate fairness regulations and company values.\n")

# ============================================================================
# PART 5: FAIRNESS CHECK FUNCTION
# ============================================================================

print("STEP 4: Implementing a Fairness Check Function")
print("-" * 80)

def fairness_audit(dataframe, protected_group_column, score_column, threshold=0.8):
    """
    FAIRNESS AUDIT FUNCTION
    
    TALKING POINTS FOR STUDENTS:
    
    1. PROACTIVE BIAS DETECTION:
       Organizations should regularly audit AI systems for bias.
       This should happen BEFORE the system is deployed.
       
    2. THE 4/5 RULE:
       In employment, if selection rate for one group is less than 4/5 
       (80%) of another group, that's potential discrimination.
       This is a legal standard!
       
    3. RESPONSIBLE AI FRAMEWORK:
       Microsoft's principles include:
       • Accountability: Who's responsible for bias?
       • Transparency: Explain how the system works
       • Fairness: Does it treat everyone equally?
       • Inclusiveness: Who might be harmed?
       
    4. GOVERNANCE:
       Companies need:
       - Regular bias audits
       - Diverse teams to spot biases
       - Clear remediation processes
    """
    
    print("\n📋 FAIRNESS AUDIT REPORT\n")
    
    groups = dataframe[protected_group_column].unique()
    acceptance_rates = {}
    
    # Calculate acceptance rates for each group
    for group in groups:
        group_data = dataframe[dataframe[protected_group_column] == group]
        accepted = len(group_data[group_data[score_column] >= 70])
        total = len(group_data)
        acceptance_rate = accepted / total if total > 0 else 0
        acceptance_rates[group] = acceptance_rate
    
    # Find reference group (highest acceptance rate)
    reference_group = max(acceptance_rates, key=acceptance_rates.get)
    reference_rate = acceptance_rates[reference_group]
    
    print(f"Reference Group: {reference_group} (Highest acceptance rate: {reference_rate*100:.1f}%)\n")
    
    # Check each group against the 4/5 rule
    bias_detected = False
    
    for group, rate in acceptance_rates.items():
        if group == reference_group:
            continue
        
        ratio = rate / reference_rate if reference_rate > 0 else 1
        
        print(f"Group: {group}")
        print(f"  Acceptance Rate: {rate*100:.1f}%")
        print(f"  Ratio to reference: {ratio:.2%}")
        
        if ratio < threshold:
            print(f"  ⚠️  BIAS ALERT: Ratio is below {threshold:.0%} threshold!")
            print(f"      This group is being discriminated against.\n")
            bias_detected = True
        else:
            print(f"  ✓ Acceptable ratio\n")
    
    if not bias_detected:
        print("✓ No fairness violations detected\n")
    
    return bias_detected


# Run fairness audit
bias_found = fairness_audit(df, "zip_code", "ai_score", threshold=0.8)

# ============================================================================
# PART 6: SOLUTIONS AND MITIGATION
# ============================================================================

print("="*80)
print("STEP 5: Mitigation Strategies")
print("="*80)

print("""
HOW TO FIX BIAS IN AI SYSTEMS (Responsible AI Principles):

1. DATA COLLECTION & PREPARATION
   ✓ Ensure training data is representative of all groups
   ✓ Remove discriminatory variables (zip code, name, etc.)
   ✓ Balance data across protected groups
   ✓ Document data sources and limitations

2. MODEL DESIGN
   ✓ Avoid using proxy variables that correlate with protected classes
   ✓ Use fairness-aware machine learning algorithms
   ✓ Include fairness metrics during model evaluation
   ✓ Test for bias before deployment

3. TRANSPARENCY & EXPLAINABILITY
   ✓ Document how the AI makes decisions
   ✓ Show which factors influence the score
   ✓ Be transparent about limitations and biases
   ✓ Let affected people understand their score

4. ONGOING MONITORING
   ✓ Regularly audit the system for bias
   ✓ Track outcomes by demographic groups
   ✓ Set up alerts for anomalies
   ✓ Have a process to report and fix issues

5. HUMAN OVERSIGHT
   ✓ Have humans review edge cases
   ✓ Build in appeal mechanisms
   ✓ Diverse teams catch biases humans miss
   ✓ Include affected communities in design

6. LEGAL & ETHICAL COMPLIANCE
   ✓ Follow employment law (Equal Pay Act, Civil Rights Act, etc.)
   ✓ Comply with AI governance frameworks
   ✓ Conduct impact assessments
   ✓ Be prepared for regulatory scrutiny

EXAMPLE - FAIR VERSION (without zip code):
""")

print("\nCREATING A FAIR VERSION:\n")

def fair_resume_screening_score(years_experience):
    """
    FAIR Resume Screening Function
    
    KEY DIFFERENCE: Zip code is REMOVED!
    
    This ensures:
    - No proxy discrimination
    - Equal treatment
    - Fairness across all groups
    """
    return 40 + (years_experience * 8)


# Test the fair version
print("Fair AI Results (without zip code bias):\n")
df["fair_score"] = df["experience"].apply(fair_resume_screening_score)

print(df[["name", "experience", "fair_score"]].to_string(index=False))

print("\n" + "="*80)
print("Fairness Analysis of FAIR AI:")
print("="*80)

fair_bias_analysis = analyze_bias(df, "zip_code", "fair_score")

for zip_code, metrics in fair_bias_analysis.items():
    print(f"\nZip Code {zip_code}:")
    print(f"  • Average Score: {metrics['Average Score']:.1f}")
    print(f"  • Acceptance Rate: {metrics['Acceptance Rate %']:.1f}%")

print("\n✓ NOTICE: Both zip codes now have IDENTICAL scores!")
print("  The bias is gone because we removed the discriminatory variable.\n")

# ============================================================================
# PART 7: KEY TAKEAWAYS
# ============================================================================

print("="*80)
print("KEY TAKEAWAYS: Microsoft Responsible AI Principles")
print("="*80)

takeaways = """
1. FAIRNESS: AI should not discriminate
   - Bias often comes from training data, not code
   - Requires active detection and mitigation
   - Different groups may need different treatment to achieve fairness

2. ACCOUNTABILITY: Someone must be responsible
   - Clear ownership of AI systems
   - Process for addressing complaints
   - Willingness to correct errors

3. TRANSPARENCY: People deserve to know
   - How decisions are made
   - What factors influence outcomes
   - Why they were accepted/rejected

4. INCLUSIVENESS: Consider all stakeholders
   - Diverse teams build better AI
   - Affected communities should have a voice
   - Think about unintended consequences

5. RELIABILITY & SAFETY: Systems must work
   - Extensive testing for edge cases
   - Robust error handling
   - Continuous monitoring

WHY THIS MATTERS:
• Unfair AI perpetuates discrimination
• Can violate laws (civil rights, fair lending, etc.)
• Damages trust in AI and technology
• Harms real people's lives and opportunities
• Companies face legal liability and reputation damage

YOUR RESPONSIBILITY AS AI PRACTITIONERS:
✓ Always think about fairness
✓ Test for bias BEFORE deployment
✓ Monitor systems AFTER deployment
✓ Be transparent about limitations
✓ Advocate for ethical practices in your organization

RESOURCES:
• Microsoft Responsible AI: https://www.microsoft.com/en-us/ai/responsible-ai
• AI Fairness Checklist: https://www.microsoft.com/en-us/research/publication/tools-for-responsible-ai/
• Fairlearn (Open Source Library): https://fairlearn.org/
"""

print(takeaways)

print("="*80)
print("DEMO COMPLETE!")
print("="*80 + "\n")
