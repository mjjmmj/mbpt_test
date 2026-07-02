import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="Mini-MBTI Test", page_icon="?", layout="centered")

# --- Functions ---

def get_dimension_choice(option_text):
    """Maps the user's radio selection to 'A' or 'B'."""
    if option_text.startswith("A:"):
        return "A"
    elif option_text.startswith("B:"):
        return "B"
    return "B" # Default fallback

def calculate_mbti_type(answers):
    """Calculates the 4-letter type based on answers."""
    if len(answers) < 4:
        return "Please complete all 12 questions."
    
    # Define which question indices belong to which dimension
    # Dimension 1: E vs I (Questions 0-2)
    # Dimension 2: S vs N (Questions 3-5)
    # Dimension 3: T vs F (Questions 6-8)
    # Dimension 4: J vs P (Questions 9-11)
    
    types = []
    
    # E/I Calculation
    choices = [get_dimension_choice(a) for a in answers[0:3]]
    if choices.count("A") > choices.count("B"):
        types.append("E")
    else:
        types.append("I")

    # S/N Calculation
    choices = [get_dimension_choice(a) for a in answers[3:6]]
    if choices.count("A") > choices.count("B"):
        types.append("S")
    else:
        types.append("N")

    # T/F Calculation
    choices = [get_dimension_choice(a) for a in answers[6:9]]
    if choices.count("A") > choices.count("B"):
        types.append("T")
    else:
        types.append("F")

    # J/P Calculation
    choices = [get_dimension_choice(a) for a in answers[9:12]]
    if choices.count("A") > choices.count("B"):
        types.append("J")
    else:
        types.append("P")
        
    return "".join(types)

# --- App UI ---

st.title("? Mini-MBTI Personality Test")
st.markdown("""
Welcome! This test takes about **2 minutes**. Answer based on **how you naturally behave**, not how you wish to behave.
""")

# Initialize session state logic implicitly via UI structure
answers = []

# --- Questions ---
# Each question has a 'question' text and a tuple of 'label' options
questions = [
    {"q": "After a long week, I recharge best by...", "opts": ("A: Going out with friends or attending an event.", "B: Spending alone time with a hobby or reading.")},
    {"q": "In a large group, I typically...", "opts": ("A: Feel energized and find it easy to talk to people.", "B: Feel drained and prefer to observe rather than lead the conversation.")},
    {"q": "When thinking, I...", "opts": ("A: Often say things out loud before finishing the thought.", "B: Think in my head and feel awkward if interrupted.")},
    
    {"q": "I prefer my tasks to have...", "opts": ("A: Clear, step-by-step instructions and practical applications.", "B: Freedom to explore abstract possibilities and connections.")},
    {"q": "When watching a movie, I usually enjoy...", "opts": ("A: The realistic plot and character relationships.", "B: The philosophical themes and visual imagination.")},
    {"q": "If I were to learn a new skill, I would...", "opts": ("A: Want to see immediate, tangible results.", "B: Want to understand the underlying theory first.")},
    
    {"q": "When facing a difficult choice, I prioritize...", "opts": ("A: Logic, facts, and fairness above all.", "B: How the decision will affect people's feelings and harmony.")},
    {"q": "I believe that being honest is more important than...", "opts": ("A: Avoiding hurt feelings.", "B: Keeping the peace or being tactful.")},
    {"q": "When giving feedback to a friend, I am more likely to...", "opts": ("A: Point out mistakes directly to help them improve.", "B: Soften the blow to make them feel supported.")},
    
    {"q": "I describe my daily life as...", "opts": ("A: Structured with a routine and a set schedule.", "B: Flexible and adaptable to whatever comes up.")},
    {"q": "When a project is due, I usually...", "opts": ("A: Set a deadline for myself to ensure I finish early.", "B: Leave until the last few minutes to work more efficiently.")},
    {"q": "I generally prefer my environment to be...", "opts": ("A: Organized, closed, and finished.", "B: Open, unfinished, and allowing new changes.")},
]

# --- Display Form ---
st.markdown("---")

# Render Radio Buttons
# Note: st.radio(label, options) - options is a list
for i, q_data in enumerate(questions):
    st.subheader(f"{i+1}. {q_data['q']}")
    
    # Create the options list from the tuple
    options_list = list(q_data["opts"])
    
    # Use key to ensure unique radio buttons
    option_selected = st.radio("", options=options_list, label_visibility="collapsed", key=f"q_{i}")
    answers.append(option_selected)
    
    # Add a small line between questions
    st.markdown("---")

# --- Button ---
st.markdown("---")
if st.button("Submit Test Results"):
    type_4 = calculate_mbti_type(answers)
    
    st.success(f"**Your Result:** {type_4} Type")
    st.write(f"**Letters:** {type_4}")
    
    # Basic interpretation based on 4 letters
    st.markdown(f"""
    **What this means:**
    * **{type_4[0]}:** You prefer **E**nergy (Social) or **I**ntroversion (Alone).
    * **{type_4[1]}:** You prefer **S**ensing (Facts) or **N**tuition (Theory).
    * **{type_4[2]}:** You prefer **T**hinking (Logic) or **F**eeling (Values).
    * **{type_4[3]}:** You prefer **J**udging (Planned) or **P**erceiving (Flexible).
    
    **Your specific combination indicates your primary preferences in these four areas.**
    """)
    
    st.info("Remember: This is a preference indicator, not a medical diagnosis. It is useful for self-reflection.")