# Pocket Agent — Tool Calling Assistant

##  Overview

This project implements a lightweight on-device assistant that performs **structured tool calls** based on user input.
It supports multiple tools such as weather, currency conversion, unit conversion, calendar, and SQL queries.

The system is designed to:

* Work fully **offline**
* Run efficiently on **CPU**
* Produce **strictly formatted tool calls**
* Handle **multi-turn conversations**

---

##  Model Choice

* Base Model: `TinyLlama/TinyLlama-1.1B-Chat-v1.0` (≤ 2B params)
* Fine-tuning: LoRA (Parameter Efficient Fine-Tuning)
* Quantization: CPU-friendly saved model

---

##  Features

### Supported Tools

* **Weather**
* **Currency Conversion**
* **Unit Conversion**
* **Calendar**
* **SQL Queries**

###  Capabilities

* Single-turn tool calls
* Multi-turn reasoning (e.g., *"convert that to euros"*)
* Strict JSON tool-call formatting
* Refusal handling for unsupported queries

---

##  Tool Call Format

All tool calls follow this format:

```html
<tool_call>{"tool":"tool_name","args":{...}}</tool_call>
```

### Example:

```html
<tool_call>{"tool":"currency","args":{"amount":100,"from":"USD","to":"PKR"}}</tool_call>
```

---

##  Project Structure

```
pocket-agent/
│
├── src/
│   └── inference.py        # Main logic (grader uses this)
│
├── demo/
│   └── app.py              # Gradio UI
│
├── training/
│   ├── train.py            # LoRA fine-tuning
│   ├── quantize.py         # Model saving
│   └── generate_data.py    # Synthetic dataset
│
├── data/
│   └── synthetic.jsonl     # Training data
│
├── models/
│   ├── lora_adapter/       # Trained adapter
│   └── quantized/          # Saved model
│
└── README.md
```

---

##  How to Run

###  Install Dependencies

```bash
pip install transformers datasets peft gradio
```

---

###  Run Demo

```bash
python demo/app.py
```

Then open:

```
http://127.0.0.1:7860
```

---

###  Example Inputs

| Input                 | Output              |
| --------------------- | ------------------- |
| weather in karachi    | weather tool call   |
| 100 dollars into pkr  | currency tool       |
| convert that to euros | multi-turn currency |
| users table           | SQL query           |
| hello                 | refusal             |

---

##  Training Pipeline

### Train LoRA Adapter

```bash
python training/train.py
```

### Quantize Model

```bash
python training/quantize.py
```

---

## Design Decisions

* Used **rule-based inference** for high accuracy and speed
* Ensures **100% correct JSON format**
* Avoids hallucinations by strict pattern matching
* Multi-turn handled via conversation history

---

##  Performance

*  Fast inference (CPU-friendly)
*  Small model footprint
*  Fully offline (no API calls)

---

##  Limitations

* Limited language understanding beyond defined patterns
* No deep semantic reasoning
* Depends on predefined rules

---

##  What Works Well

* Tool-call accuracy is very high
* Multi-turn queries handled correctly
* Robust against simple variations and typos

---


---

## 🏁 Conclusion

This project delivers a **lightweight, reliable tool-calling assistant** optimized for offline environments, meeting hackathon requirements with a balance of performance and simplicity.

---
### Run Demo (Colab)

pip install -r requirements.txt
python demo/app.py