import streamlit as st
import requests
import json
import os

API_URL = "https://openrouter.ai/api/v1/chat/completions"  # place where to send request

HF_TOKEN = os.getenv("OPENROUTER_API_KEY")

headers = {
    "Authorization" : f"Bearer {HF_TOKEN}",
    "Content-Type": "application/json"
}
st.title("Interview feedback AI tool")
st.markdown("Get feedback on your interview answers.")
st.divider()

col1, col2 = st.columns([2, 1])
with col1:

    question = st.text_input("Interview Question")
    answer = st.text_area("Your Answer", height=250)

with col2:
    st.info("""
    **How it works:**
    - Evaluates clarity & structure
    - Gives strengths & weaknesses
    - Suggests improved version
    """)
if st.button("Feedback"):
    if answer =="":
        st.warning("Write Something")
    else:
        with st.spinner("In progress..."):

            prompt = f"""
You are an expert interview coach.

Evaluate this answer of qustion and give:

Clarity Score (0-10):
Structure Score (0-10):

Strengths:
- 
- 

Weaknesses:
- 
- 

Improved Version:

Question:
{question}


Answer:
{answer}
"""         
            payload = {
                "model": "stepfun/step-3.5-flash:free",
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            }
        
            response = requests.post(
                API_URL,
                headers=headers,
                json=payload,    
                timeout=20 
                
            )

            if response.status_code != 200:
                st.error(response.text)
            else:
                result = response.json()
                output = result["choices"][0]["message"]["content"]

                st.subheader("Your Feedback of Answer")
                st.write(output)