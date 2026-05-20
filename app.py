import streamlit as st
from openai import OpenAI
import anthropic

OPENAI_API_KEY = "AgzYlVoqbXhQKX06P1jtmd2AwjFOV808pW2n2Ecl5RapleiyQ-q_8pwJxdc8K9Z_Qsle_ax2kT3BlbkFJFP8TqhhNBqFkeXEEMm3iF3W8KL2aqdMiBLudyGy6hNO4LcN6WGTcV5uA_-3rmmU5jFf32yw7sA"
ANTHROPIC_API_KEY ="sk-ant-api03-qEYXsR7k7Gormlb6829MW4JqyUHOFP_TC5t7XzkeF0007h2ci41tGkjKbhoyjMwAH7IX64pR1CygcD-9Ejmw6w-bj1MugAA"

openai_client = OpenAI(api_key=OPENAI_API_KEY)
claude_client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def ask_chatgpt(message):
    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": message}]
    )
    return response.choices[0].message.content

def ask_claude(message):
    response = claude_client.messages.create(
        model="claude-3-sonnet-20240229",
        max_tokens=1000,
        messages=[{"role": "user", "content": message}]
    )
    return response.content[0].text

st.title("AI Debate: ChatGPT vs Claude")

code_input = st.text_area("Enter code or problem")

rounds = st.slider("Rounds", 1, 5, 3)

if st.button("Start"):

    if not code_input.strip():
        st.warning("Enter something first")
        st.stop()

    st.subheader("Debate Start")

    chatgpt_msg = f"""
    Solve this problem:

    {code_input}
    """

    for i in range(rounds):

        st.markdown(f"Round {i+1}")

        gpt_reply = ask_chatgpt(chatgpt_msg)
        st.markdown("ChatGPT")
        st.write(gpt_reply)

        claude_reply = ask_claude(gpt_reply)
        st.markdown("Claude")
        st.write(claude_reply)

        chatgpt_msg = f"""
        This is the other model response:

        {claude_reply}

        Improve and respond.
        """