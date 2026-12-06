# Business AI Meeting Companion (Whisper + watsonx + Gradio)

Upload a meeting recording. Whisper transcribes it, and an IBM watsonx LLM lists the key points.

| File | Lab step | What it does |
|---|---|---|
| `simple_speech2text.py` | Step 1 | Downloads the sample MP3 and prints its transcript |
| `hello.py` | Gradio warm-up | Tiny "Hello Bob!" web app |
| `speech2text_app.py` | Step 2 | Web app: upload audio, get transcript |
| `simple_llm.py` | Step 3 | Asks watsonx "How to read a book effectively?" |
| `speech_analyzer.py` | Step 4 | Final app: upload audio, get key points |
| `settings.py` | (shared) | Reads your settings from `.env` |

Steps 1 and 2 need **no** account. Steps 3 and 4 need watsonx credentials (see the last section).

---

## 1. One-time setup on Windows (VS Code, Git Bash terminal)

Open this folder in VS Code (**File → Open Folder**), then open a terminal with `` Ctrl+` ``.

```bash
# Create and activate a virtual environment
py -m venv my_env
source my_env/Scripts/activate        # Git Bash
# PowerShell instead:  my_env\Scripts\Activate.ps1
```
You should now see `(my_env)` at the start of the prompt.

```bash
# Install PyTorch (CPU build, smaller), then everything else
pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
```

**Install ffmpeg** (Whisper needs it to read MP3 files). In PowerShell or cmd:
```
winget install --id Gyan.FFmpeg -e
```
Then **close and reopen VS Code** so it picks up ffmpeg. Check it with `ffmpeg -version`.

> torch 2.7.1 supports Python 3.9–3.13. If `pip` says "no matching distribution" for torch, run `py --version`. On Python 3.14, install Python 3.12 or 3.13 and recreate the venv with `py -3.12 -m venv my_env`.

## 2. Run the steps

Activate the venv in each new terminal first (`source my_env/Scripts/activate`). Then:

```bash
python simple_speech2text.py    # Step 1: first run downloads the Whisper model (~150 MB)
python hello.py                 # open http://127.0.0.1:7860, Ctrl+C to stop
python speech2text_app.py       # Step 2: open http://127.0.0.1:7860, upload downloaded_audio.mp3
python simple_llm.py            # Step 3: needs .env
python speech_analyzer.py       # Step 4: needs .env, open http://127.0.0.1:7860
```

Only one app can use port 7860 at a time, so press **Ctrl+C** to stop one before starting the next.

## 3. watsonx credentials (Steps 3 and 4)

In the IBM lab, Skills Network supplies the credentials for you. On your own PC you need your own:

1. Create a free IBM Cloud account and a **watsonx.ai** project (https://dataplatform.cloud.ibm.com/wx).
2. Create an API key: https://cloud.ibm.com/iam/apikeys
3. Copy the project ID: open the project, then **Manage → General → Project ID**.
4. Make sure the project has a **watsonx.ai Runtime** service associated (Manage → Services & integrations).
5. Copy `.env.example` to `.env` and fill in the values:
   ```bash
   cp .env.example .env
   ```
   If your instance isn't in Dallas, change `WATSONX_URL` (e.g. `https://eu-de.ml.cloud.ibm.com`, `https://jp-tok.ml.cloud.ibm.com`, `https://au-syd.ml.cloud.ibm.com`).

If you get a "model not supported" error, set `WATSONX_MODEL_ID` in `.env` to a model listed in your project's Prompt Lab (e.g. `ibm/granite-3-3-8b-instruct`).

Keep `.env` private. It holds your API key.

## Changes from the lab code

- **Credentials** come from `.env`, not from the lab's pre-set login.
- **Address:** the app opens at `127.0.0.1` because `0.0.0.0` doesn't open in a Windows browser. Set `GRADIO_HOST=0.0.0.0` in `.env` to share it on your network.
- **Whisper loads once** when the app starts, not on every upload, so later uploads are much faster.
- **Removed** the `ignore_warning=True` argument from the lab's answer code. transformers 5.15 doesn't accept it.
- **Better accuracy:** set `WHISPER_MODEL=openai/whisper-base.en` or `openai/whisper-small.en` in `.env`. These are slower but more accurate than `tiny.en`.

## Troubleshooting

| Message | Fix |
|---|---|
| `ffmpeg was not found` / errors reading the MP3 | Install ffmpeg (above) and restart VS Code |
| `ModuleNotFoundError` | Activate the venv first, then `pip install -r requirements.txt` |
| `Missing watsonx settings` | Create `.env` (section 3) |
| `Address already in use` / port 7860 busy | Stop the other app with Ctrl+C, or set `GRADIO_PORT=7861` in `.env` |
| 401 / 403 from watsonx | Check the API key, project ID, and that `WATSONX_URL` matches your region |
