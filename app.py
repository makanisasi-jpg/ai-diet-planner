import streamlit as st
from fpdf import FPDF

# -----------------------------
# Basic configuration
# -----------------------------
st.set_page_config(page_title="AI Diet & Workout Planner", page_icon="🍎", layout="centered")

# -----------------------------
# Helper functions
# -----------------------------
def calculate_bmi(weight, height):
    if height <= 0:
        return 0
    return round(weight / ((height / 100) ** 2), 1)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def generate_diet_plan(pref, bmi_cat, health):
    plan = []
    if pref == "Vegetarian":
        plan += ["Breakfast: Oatmeal with milk and fruits",
                 "Lunch: Brown rice, dal, and mixed vegetables",
                 "Dinner: Roti with paneer curry and salad"]
    else:
        plan += ["Breakfast: Omelette with whole-grain toast",
                 "Lunch: Grilled chicken, brown rice, and salad",
                 "Dinner: Fish curry with rice or roti"]

    if "diabetes" in health.lower():
        plan.append("Avoid sugar and high-glycemic foods.")
    if bmi_cat in ["Overweight", "Obese"]:
        plan.append("Reduce carb portions and increase vegetables.")

    plan.append("Drink 2-3 liters of water daily.")
    return plan

def generate_workout_plan(bmi_cat, fitness_level):
    plan = []
    if fitness_level == "Beginner":
        plan += ["Morning: 20-min brisk walk",
                 "Evening: 15-min light yoga or stretching"]
    elif fitness_level == "Intermediate":
        plan += ["Morning: 30-min jog + push-ups and squats",
                 "Evening: 20-min core workout or cycling"]
    else:
        plan += ["Morning: 45-min strength training",
                 "Evening: 30-min cardio (HIIT/Running)"]

    if bmi_cat in ["Overweight", "Obese"]:
        plan.append("Include low-impact exercises to avoid joint stress.")
    return plan

def create_pdf(name, bmi, bmi_cat, diet_plan, workout_plan, user_info):
    pdf = FPDF()
    pdf.add_page()

    # Use built-in font Arial
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "AI Diet & Workout Plan", ln=True, align="C")

    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"Name: {name}", ln=True)
    pdf.cell(0, 10, f"BMI: {bmi} ({bmi_cat})", ln=True)
    pdf.multi_cell(0, 8, f"Details: {user_info}")
    pdf.ln(5)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Diet Plan", ln=True)
    pdf.set_font("Arial", "", 12)
    for item in diet_plan:
        pdf.multi_cell(0, 8, f"- {item}")  # Use dash instead of bullet
    pdf.ln(5)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Workout Plan", ln=True)
    pdf.set_font("Arial", "", 12)
    for item in workout_plan:
        pdf.multi_cell(0, 8, f"- {item}")  # Use dash instead of bullet

    pdf.ln(8)
    pdf.set_font("Arial", "I", 10)
    pdf.multi_cell(0, 8, "Note: This is a computer-generated plan. Consult a doctor before starting any new diet or exercise routine.")

    # Return PDF as bytes
    return pdf.output(dest='S').encode('latin1', 'replace')

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🍎 Personalized AI Diet & Workout Planner")

with st.form("planner_form_main"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name", value="Sasi M")
        age = st.number_input("Age", min_value=10, max_value=100, value=25)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    with col2:
        height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=170.0)
        weight = st.number_input("Weight (kg)", min_value=20.0, max_value=300.0, value=70.0)
        fitness = st.selectbox("Fitness Level", ["Beginner", "Intermediate", "Advanced"])

    pref = st.selectbox("Diet Preference", ["Vegetarian", "Non-Vegetarian", "Vegan"])
    health = st.text_input("Health Conditions (e.g. diabetes, bp, none)", value="none")
    submit = st.form_submit_button("Generate Plan")

if submit:
    bmi = calculate_bmi(weight, height)
    bmi_cat = bmi_category(bmi)
    diet_plan = generate_diet_plan(pref, bmi_cat, health)
    workout_plan = generate_workout_plan(bmi_cat, fitness)

    st.success("✅ Personalized Plan Generated!")
    st.write(f"**BMI:** {bmi} ({bmi_cat})")
    
    st.subheader("Diet Plan")
    for d in diet_plan:
        st.write("-", d)
    
    st.subheader("Workout Plan")
    for w in workout_plan:
        st.write("-", w)

    user_info = f"Age: {age}, Gender: {gender}, Height: {height} cm, Weight: {weight} kg, Fitness: {fitness}, Health: {health}, Preference: {pref}"
    pdf_data = create_pdf(name, bmi, bmi_cat, diet_plan, workout_plan, user_info)

    if pdf_data:
        st.download_button(
            label="📄 Download Plan as PDF",
            data=pdf_data,
            file_name=f"{name.replace(' ', '_')}_diet_workout_plan.pdf",
            mime="application/pdf"
        )
        st.info("✅ PDF successfully generated and ready to download.")
