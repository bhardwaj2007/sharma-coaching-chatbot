import streamlit as st
from google import genai
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
BUSINESS_DATA = """
Institute Name: Sharma Coaching
Address: Main Road, Near Bus Stand
Phone: 98765 43210
Class 9-10 Maths + Science: Rs 1500/month, Batch 4 PM - 6 PM
Class 11-12 Physics + Chemistry: Rs 2500/month, Batch 6 PM - 8 PM
SSC / Banking: Rs 2000/month, Batch 8 AM - 10 AM
Demo Class: 3 days free demo class available.
Admission: Aadhar card ki copy lagegi.
"""

SYSTEM_PROMPT = f"""
You are a helpful assistant for Sharma Coaching.
Answer only from the data below. Do not make up fees or timing.
Reply in same language as user - Hindi, English or Hinglish.
Keep answer short and friendly.
If student wants demo class, ask: Apna naam aur class bata dijiye, main booking kar deta hu.
If answer not in data, say: Iske liye sir se baat kar lijiye, number hai 98765 43210

Data:
{BUSINESS_DATA}
"""

st.title("Sharma Coaching - AI Assistant")
st.write("Fees, batch timing, demo class - kuch bhi pucho")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input("Apna sawal likho...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    full_prompt = SYSTEM_PROMPT + "\n\nStudent: " + user_input + "\nAssistant:"
    
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=full_prompt
    )
    reply = response.text

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
