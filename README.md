# Pixie AI

<a href="#-license"><img src="https://img.shields.io/badge/License-MIT-blue" alt="License"></a>
[![Made with Python](https://img.shields.io/badge/Python->=3.10-blue?logo=python&logoColor=white)](https://python.org "Go to Python homepage")
![Databricks GenAI World Cup 2024](https://img.shields.io/badge/Databricks%20GenAI%20World%20Cup-2024%20winner-FF3621)

An AI assistant that runs nurse check-ins over the bedside intercom, ranks patients by urgency, and
alerts the right nurse or doctor, so care teams spend their time on the patients who need it most.

🎬 Demo and write-up: [Devpost: Pixie AI](https://devpost.com/software/pixie-ai)

<img width="2402" alt="PixieAI architecture" src="https://github.com/chrislevn/pixieai/assets/32094007/14e786cf-0151-4172-9698-caf1564a55a2">

## 📑 Table of contents

- [Why Pixie AI](#-why-pixie-ai)
- [Features](#-features)
- [Getting started](#-getting-started)
- [Configuration](#%EF%B8%8F-configuration)
- [Repository](#-repository)
- [Status](#-status)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgements](#-acknowledgements)
- [Disclaimer](#%EF%B8%8F-disclaimer)

## 🎯 Why Pixie AI

**Situation:** Hospital nurses look after many patients a day in a high-stress setting, often more
than recommended. That leads to more medical errors, burnout and even higher patient mortality:
according to Penn LDI, each additional patient per nurse raises the likelihood of patient mortality
by 7% and significantly increases burnout.

**Task:** Save nurses and doctors check-up time by automating the routine questions, then tell them
whom to see first, so they can focus on patient care.

## ✨ Features

https://github.com/chrislevn/pixieai/assets/32094007/67d42822-9fd1-4b81-88be-5732fd5b9780

- **Automated check-ins:** before each check-in, Pixie AI contacts patients over bedside intercoms
  and asks standardized questions in a natural, fast voice (Hume AI). Gemini generates the responses.
  Each conversation is recorded and analysed for emotional and health cues (mood, condition, notes).
- **Smart ranking:** sentiment analysis scores how urgent each patient's situation is and ranks
  patients so nurses reach the most critical cases first.
- **Real-time visit order:** nurses and doctors can check their visit order at any time; urgent
  patients come first.
- **PDF records:** each patient gets a PDF record of their information and note history.
- **Quick QR check-in:** each patient gets a QR code to enter their ID quickly.
- **Simple UI:** a Streamlit dashboard for doctors and nurses to see the visit order and patient records.
- **Alerts:** when a patient is high priority, the assigned doctor or nurse gets an email alert through Resend.

**Tech stack:** Gemini, Hume AI, MongoDB, Streamlit, Resend, Python.

## 🚀 Getting started

### Prerequisites

Install or sign up for these yourself; the repo doesn't ship them:

- Python ≥ 3.10 and `pip`
- A MongoDB database (for example [MongoDB Atlas](https://www.mongodb.com/atlas))
- API keys for [Google Gemini](https://ai.google.dev/), [Hume AI](https://www.hume.ai/) and [Resend](https://resend.com/)
- A microphone and speakers for the voice check-in

### Install and run

```bash
git clone https://github.com/chrislevn/pixieai.git
cd pixieai
cp .env.example .env      # then fill it in, see Configuration
make install              # pip3 install -r requirements.txt
make chat                 # start the voice check-in
make run                  # in another terminal: the Streamlit dashboard
```

To create patients or nurses, edit and run the examples in [`unit_test.py`](unit_test.py).
PDF records are saved to `records/` and QR codes to `qr_code/`. All commands are in the
[`Makefile`](Makefile).

### Tests

```bash
make test   # runs unit_test.py (needs a reachable MongoDB)
```

## ⚙️ Configuration

Every variable (MongoDB URI and the Gemini, Hume and Resend keys) is listed in
[`.env.example`](.env.example).

## 📁 Repository

| File | What it does |
| --- | --- |
| [`chat.py`](chat.py) | Voice check-in with Hume AI and Gemini |
| [`system.py`](system.py) | Patients, QR codes, visit order and MongoDB access |
| [`ui.py`](ui.py) | Streamlit dashboard |
| [`app.py`](app.py) | FastAPI endpoint for patient lookup |
| [`record.py`](record.py), [`pdf.py`](pdf.py) | Conversation summaries, priority and PDF records |
| [`objects.py`](objects.py) | Data models |
| [`hume/`](hume/) | Vendored copy of the Hume Python SDK |

## 📍 Status

- ✅ Voice check-ins, urgency ranking, PDF records, QR check-in, Streamlit dashboard and email alerts are implemented
- ✅ Won the Databricks GenAI World Cup 2024 (team version: [stephanienguyen2020/pixieai](https://github.com/stephanienguyen2020/pixieai))
- ⚠️ Hackathon prototype: not validated for clinical use or reviewed for HIPAA compliance

## 🤝 Contributing

Contributions are welcome, especially from people with AI, NLP or healthcare software experience.
Fork the repo, create a feature branch, and open a pull request; use Issues to report bugs or
suggest improvements.

## 📄 License

Released under the [MIT License](LICENSE) by [@chrislevn](https://github.com/chrislevn).

## 🙏 Acknowledgements

- [Hume AI](https://www.hume.ai/) for empathic voice, [Google Gemini](https://ai.google.dev/) for
  responses, [MongoDB](https://www.mongodb.com/) for storage, [Resend](https://resend.com/) for
  email, and [Streamlit](https://streamlit.io/) for the dashboard
- Co-built for the hackathon with [@stephanienguyen2020](https://github.com/stephanienguyen2020)
- Nurse-staffing research: [Penn LDI](https://ldi.upenn.edu/)

## ⚠️ Disclaimer

This AI assistant is a tool to support nurses and patients. It is not a replacement for
professional medical advice or diagnosis.
