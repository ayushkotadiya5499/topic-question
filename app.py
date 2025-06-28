import streamlit as st
from openai import OpenAI
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

RECORD_FILE = "record.txt"

# Save user input and response
def save_record(topic, total, difficulty, qa_output):
    timestamp = datetime.now()
    header = f"\n\n----------- {timestamp} - {topic} | Total: {total} | Easy: {difficulty['easy']} | Medium: {difficulty['medium']} | Hard: {difficulty['hard']} -----------\n"
    with open(RECORD_FILE, "a", encoding="utf-8") as f:
        f.write(header)
        f.write(qa_output + "\n")

# Generate question-answer pairs using OpenAI
def generate_qa(topic, difficulty):
    prompt = f"""
Generate {sum(difficulty.values())} questions and answers on the topic "{topic}" with difficulty distribution:
- {difficulty['easy']} Easy
- {difficulty['medium']} Medium
- {difficulty['hard']} Hard

Use this format:

### Difficulty: <Easy/Medium/Hard>
**Q:** <Question>
**A:** <Answer>

Repeat for each.
"""
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
        max_tokens=1500
    )
    return response.choices[0].message.content

# UI
st.title("🎯 Topic-Based Question Generator")

topic = st.text_input("Topic (e.g., PCA, Linear Regression)")
total = st.number_input("Total Number of Questions", min_value=1, max_value=50, value=10)

col1, col2, col3 = st.columns(3)
easy = col1.number_input("Easy", min_value=0, value=2)
medium = col2.number_input("Medium", min_value=0, value=3)
hard = col3.number_input("Hard", min_value=0, value=5)

if st.button("Generate"):
    if not topic.strip():
        st.warning("Please enter a topic.")
    elif easy + medium + hard != total:
        st.error("Sum of difficulties must equal total number of questions.")
    else:
        difficulty = {"easy": easy, "medium": medium, "hard": hard}
        with st.spinner("Generating questions and answers..."):
            result = generate_qa(topic, difficulty)
        st.success("Done! See below:")
        st.markdown(result)
        save_record(topic, total, difficulty, result)

# View history
if os.path.exists(RECORD_FILE):
    with st.expander("📜 View Past Submissions"):
        with open(RECORD_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("-----------"):
                    st.markdown(f"### **{line.strip()}**")
                else:
                    st.markdown(line.strip())

    with open(RECORD_FILE, "rb") as file:
        st.download_button("⬇️ Download All QA Records", data=file, file_name="record.txt", mime="text/plain")
