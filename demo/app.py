import gradio as gr
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# import INFERENCE FUNCTION
from src.inference import run


#  LOAD QUANTIZED MODEL 
model = None
tokenizer = None

try:
    from transformers import AutoModelForCausalLM, AutoTokenizer

    model = AutoModelForCausalLM.from_pretrained(
        "models/quantized",
        device_map="cpu",          # ensures CPU compatibility
        local_files_only=True      #  NO INTERNET
    )

    tokenizer = AutoTokenizer.from_pretrained(
        "models/quantized",
        local_files_only=True
    )

    print(" Quantized model loaded successfully (offline)")

except Exception as e:
    print(" Model not loaded — fallback mode active:", e)
    model = None


#  CHAT FUNCTION (MULTI-TURN SUPPORTED)
def chat(user_input, history):
    if history is None:
        history = []

    #  CORE LOGIC 
    response = run(user_input, history)

    #  STORE CONVERSATION
    history.append({"role": "user", "content": user_input})
    history.append({"role": "assistant", "content": response})

    return response, history


#  GRADIO INTERFACE
iface = gr.Interface(
    fn=chat,
    inputs=[
        gr.Textbox(label="user_input", placeholder="Type your query..."),
        gr.State([])   #  keeps conversation history
    ],
    outputs=[
        gr.Textbox(label="output"),
        gr.State()
    ],
    title="Pocket Agent",
    description="Offline tool-calling assistant (Weather, Currency, Convert, Calendar, SQL)"
)


#  RUN APP
if __name__ == "__main__":
    iface.launch(server_name="0.0.0.0", server_port=7860)