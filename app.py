import streamlit as st
import google.generativeai as genai

# Page Setup
st.set_page_config(page_title="AI Quiz Generator", page_icon="🧠")
st.title("🧠 Notes to Quiz — AI Quiz Generator")
st.caption("Paste your notes, get a quiz instantly. Built with Gemini.")

# API Key input
api_key = st.text_input("Paste your Gemini API Key (jo tumne abhi banayi hai)", type="password")

if api_key:
    # Configure Gemini
        genai.configure(api_key=api_key)
            # Using Gemini 1.5 Flash (Best for free tier)
            model = genai.GenerativeModel('gemini-1.5-flash')
                    notes = st.text_area("Apne notes yahan paste karo (minimum 100 words)", height=250)
                        num_q = st.slider("Kitne questions chahiye?", 3, 10, 5)

                            if st.button("Generate Quiz 🚀"):
                                    if len(notes.split()) < 50:
                                                st.warning("Bhai, thoda aur notes daalo (kam se kam 50 words).")
                                                        else:
                                                                    prompt = f"""
                                                                                You are a strict exam setter. Based on the notes below, create exactly {num_q} multiple-choice questions.
                                                                                            Each question must have 4 options (A, B, C, D) and clearly mention the correct answer.
                                                                                                        Do NOT add extra explanation outside the quiz.

                                                                                                                    NOTES:
                                                                                                                                {notes}
                                                                                                                                            """
                                                                                                                                                        with st.spinner("Quiz ban raha hai..."):
                                                                                                                                                                        try:
                                                                                                                                                                                            response = model.generate_content(prompt)
                                                                                                                                                                                                                st.success("Ho gaya! ✅")
                                                                                                                                                                                                                                    st.markdown(response.text)
                                                                                                                                                                                                                                                    except Exception as e:
                                                                                                                                                                                                                                                                        st.error(f"Error aa gaya bhai: {e}")
                                                                                                                                                                                                                                                                        else:
                                                                                                                                                                                                                                                                            st.info("Pehle apni Gemini API key daalo.")