# NavX Ultra AI – by Navaneethan

This is your own multi‑skill AI project:

- General chat AI (ChatGPT style)
- Coding + website + game‑dev helper
- Anime / 3D game idea and prompt generator
- Personal assistant (Tamil + English + Tanglish)
- Educational tutor (student support)

Everything runs on **your own PC**, using an **open‑source language model** via Hugging Face `transformers`.

---

## 1. Requirements

- Windows
- Python 3.10 or newer installed
- At least 8 GB RAM (more is better)
- Internet for the first run (to download the model)

---

## 2. Setup (first time)

Open **Command Prompt** and run:

```bash
cd navx_ai

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

This will install FastAPI, Uvicorn, Transformers, Torch, etc.

> Note: Torch download may take some time.

---

## 3. Run the backend

From the same activated virtual environment:

```bash
uvicorn backend.app:app --reload
```

If it works, you will see something like:

- `Uvicorn running on http://127.0.0.1:8000`

Do **not** close this window while using the AI.

---

## 4. Open the frontend

- Go to the `frontend` folder.
- Open `index.html` in your browser (Chrome/Edge).
  - You can double‑click the file, or drag it into a browser window.

The UI lets you:

- Type your message.
- Choose **Mode**:
  - General
  - Dev
  - Anime/Game
  - Assistant
  - Edu
- Click **Send** to talk to your AI.

The page will call: `http://127.0.0.1:8000/api/chat`

---

## 5. Changing the model

Open `backend/model_interface.py` and look for:

```python
model_name: str = "mistralai/Mistral-7B-Instruct-v0.2"
```

You can replace it with any other model name from Hugging Face, for example:

- `"Qwen/Qwen2.5-7B-Instruct"`
- `"meta-llama/Llama-3.2-3B-Instruct"` (if available)
- or another medium model you prefer

Keep in mind:

- Bigger model = better answers but more RAM/GPU needed.
- Smaller model = faster, but slightly weaker answers.

---

## 6. Troubleshooting

- If you get `transformers is not installed` → run:

  ```bash
  pip install transformers accelerate torch
  ```

- If `torch` fails due to GPU issues, try:

  ```bash
  pip install torch --index-url https://download.pytorch.org/whl/cpu
  ```

- If the frontend says "Network error", make sure:
  - Uvicorn is still running.
  - URL in `index.html` matches `http://127.0.0.1:8000`.

---

## 7. You fully own this AI

- The model weights are stored on **your machine**.
- The API runs on **your localhost**.
- No OpenAI / Dify / external GPTs are required.

This is your **NavX Ultra AI** base project.
