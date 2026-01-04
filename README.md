# ALPHA - A Voice Assistant

ALPHA is a voice-activated personal assistant that can also be controlled via text commands. It is powered by Google's Gemini AI and can perform a variety of tasks, including opening websites, playing music, and fetching news headlines.

## Features

- **Voice and Text Input:** Interact with ALPHA using your voice or by typing commands.
- **Wake Word Detection:** ALPHA listens for the wake word "alpha" to start voice commands.
- **Web Browsing:** Open popular websites like Google, YouTube, Facebook, and more.
- **Music Playback:** Play songs from a predefined music library.
- **News Headlines:** Get the latest news headlines from around the world.
- **AI-Powered Conversations:** Have a conversation with ALPHA, powered by Google's Gemini AI.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/your-repository.git
    cd your-repository
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    - Create a `.env` file in the root directory.
    - Add your Gemini API key and News API key to the `.env` file:
      ```
      GEMINI_API_KEY="your_gemini_api_key"
      NEWS_API_KEY="your_news_api_key"
      ```

## Usage

Run the `main.py` script to start ALPHA:

```bash
python main.py
```

You will be prompted to choose between speech recognition and text input.

- **Speech Recognition:**
  - Say "alpha" to activate the assistant.
  - Give your command (e.g., "open youtube", "play pal pal", "what is the capital of France?").
  - Say "stop" to deactivate the assistant.

- **Text Input:**
  - Type your command and press Enter.
  - Type "exit" to go back to the main menu.

## Dependencies

The project uses the following libraries:

- `speechrecognition`: For converting speech to text.
- `pyttsx3`: For text-to-speech conversion.
- `google-generativeai`: For interacting with the Gemini AI.
- `python-dotenv`: For managing environment variables.
- `gtts`: For Google Text-to-Speech.
- `pygame`: For playing audio.
- `requests`: For making HTTP requests.