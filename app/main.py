import os
import sys
import streamlit as st

def run_app():
    st.set_page_config(page_title="Simple Calculator", layout="centered")

    st.title("Simple Calculator")
    st.caption("Minimal Streamlit app to demonstrate Python UI + requirements.txt")

    # Inputs
    a = st.number_input("First number", value=10.0)
    b = st.number_input("Second number", value=5.0)
    op = st.selectbox("Operation", ["add", "subtract", "multiply", "divide"])

    # Action
    if st.button("Compute"):
        if op == "add":
            result = a + b
        elif op == "subtract":
            result = a - b
        elif op == "multiply":
            result = a * b
        else:  # divide
            result = "Error: division by zero" if b == 0 else a / b

        st.success(f"Result: {result}")

def main():
    # Detect if running inside Streamlit; if not, relaunch with `streamlit run`
    if not os.environ.get("IS_RUNNING_STREAMLIT"):
        os.environ["IS_RUNNING_STREAMLIT"] = "1"
        script = os.path.abspath(__file__)
        os.execvpe(sys.executable, [sys.executable, "-m", "streamlit", "run", script], os.environ)
    else:
        run_app()

if __name__ == "__main__":
    main()