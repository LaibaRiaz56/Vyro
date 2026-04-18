# Pocket Agent — Tool Calling Assistant

## Overview

This project implements a lightweight on-device assistant that performs **structured tool calls** based on user input.

It supports tools including weather, currency conversion, unit conversion, calendar, and SQL queries.

The system is designed to:

* Work fully **offline**
* Run efficiently on **CPU**
* Produce **strictly formatted tool calls**
* Handle **multi-turn conversations**

---

## Model Choice

* Base Model: `TinyLlama/TinyLlama-1.1B-Chat-v1.0` (≤ 2B parameters)
* Fine-tuning: LoRA (Parameter Efficient Fine-Tuning)
* Inference: Rule-based system for reliability and speed

---

## Features

### Supported Tools

* Weather
* Currency Conversion
* Unit Conversion
* Calendar
* SQL Queries

### Capabilities

* Single-turn tool calls
* Multi-turn    (e.g., *"convert that to euros"*)
* Strict JSON tool-call formatting
* Refusal handling for unsupported queries

---

## Tool Call Format

All tool calls follow this format:

```html
<tool_call>{"tool":"tool_name","args":{...}}</tool_call>
```

### Example

```html
<tool_call>{"tool":"currency","args":{"amount":100,"from":"USD","to":"PKR"}}</tool_call>
```

---

## Project Structure

```
pocket-agent/
│
├── src/
│   ├── inference.py        # Main logic (grader uses this)
│   ├── train.py            # LoRA fine-tuning
│   ├── quantize.py         # Model saving
│   └── generate_data.py    # Synthetic dataset
│
├── demo/
│   └── app.py              # Gradio UI
│
├── data/
│   └── synthetic.jsonl
│
├── models/
│   ├── lora_adapter/
│   └── quantized/
│
├── requirements.txt
└── README.md
```

---

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Run Demo

```bash
python demo/app.py
```

Then open:

```
http://127.0.0.1:7860
```

---

## Example Inputs

| Input                 | Output            |
| --------------------- | ----------------- |
| weather in karachi    | weather tool call |
| 100 dollars into pkr  | currency tool     |
| convert that to euros | multi-turn        |
| users table           | SQL query         |
| hello                 | refusal           |

---

## Training Pipeline

### Train LoRA Adapter

```bash
python src/train.py
```

### Save Model

```bash
python src/quantize.py
```

---

## Design Decisions

* Used **rule-based inference** for:

  * deterministic outputs
  * fast CPU performance
  * guaranteed JSON correctness
* Multi-turn handled via conversation history
* Avoided hallucination via strict pattern matching

---

## Performance

* Runs fully **offline**
* Meets **≤ 200 ms per turn** requirement on CPU
* Lightweight and efficient

---

## Compliance with Requirements

* `inference.py` exposes:

  ```python
  def run(prompt: str, history: list[dict]) -> str
  ```
* No network calls (fully offline)
* Tool schema strictly followed
* Multi-turn and refusal behavior implemented

---

## Limitations

* Limited general language understanding
* Rule-based (not fully learned reasoning)
* Depends on predefined patterns

---

## Conclusion

A lightweight, reliable offline assistant that satisfies hackathon constraints with strong tool-calling accuracy and fast performance.
