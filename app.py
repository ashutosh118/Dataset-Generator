import streamlit as st
from wikipedia import main1
# from firecrawl import main1
from llm_call import read_txt_file, main2
# Title of the app
st.title("Dataset Generator")

# Topic/Category
topic = st.text_input("1️⃣ Topic/Category", placeholder="Enter a specific topic (e.g., Quantum Mechanics)")

# Domain/Field
field = st.selectbox("2️⃣ Domain/Field", ["Engineering", "Manufacturing", "Healthcare", "Finance", "Technology", "Other"])

# Dataset Size
size = st.number_input("3️⃣ Dataset Size", min_value=100, step=100, value=500)

# Data Type
data_type = st.multiselect("4️⃣ Data Type", ["Q&A pairs", "Chat logs", "Summaries", "Reports", "Code snippets"])

# Data Complexity
complexity = st.radio("5️⃣ Data Complexity", ["Beginner", "Intermediate", "Advanced"])

# Data Format
data_format = st.selectbox("6️⃣ Data Format", ["JSON", "CSV", "TXT", "Structured Format"])

# Custom Instructions
instructions = st.text_area("7️⃣ Custom Instructions", placeholder="Provide any specific instructions for data generation")

# Style/Tone
style_tone = st.selectbox("8️⃣ Style/Tone", ["Technical", "Conversational", "Formal", "Academic"])

# Contextual Knowledge
context_knowledge = st.checkbox("9️⃣ Should the LLM refer to external sources? (RAG-based augmentation)")

# Diversity Requirement
diversity = st.checkbox("🔟 Should the dataset include varied phrasings, multiple perspectives, or multi-lingual content?")

# Submit button
if st.button("Generate Dataset"):
    user_input = {
        "Topic": topic,
        "Domain": field,
        "Dataset Size": size,
        "Data Type": data_type,
        "Data Complexity": complexity,
        "Data Format": data_format,
        "Custom Instructions": instructions,
        "Style/Tone": style_tone,
        "Contextual Knowledge": context_knowledge,
        "Diversity Requirement": diversity
    } 
    st.success("✅ Dataset parameters received!")
    # st.json(user_input)
    # file_path = "scraped_content.txt"  # Replace with actual file path
    # text_data = read_txt_file(file_path)
    # if not text_data:  # If file is empty or None, call main1
    with st.spinner("Collecting data from the world!"):
        main1(topic)
        st.success("✅ Data Collected!")
    with st.spinner("Generating dataset"):
        response = main2(user_input)
        st.success("✅ Dataset Generated!")
    
    # print("\n🔹 Processed Response:\n")
    # print(response)
    st.write(response)
    