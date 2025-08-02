Advanced Voice Assistant with GUI

Overview

This is a Python-based Advanced Voice Assistant application featuring:

- Voice recognition and text-to-speech interaction
- Natural language commands for tasks such as:
  - Wikipedia information search
  - Opening websites (YouTube, Google, Stack Overflow)
  - Weather updates via OpenWeatherMap API
  - Current time and date announcements
  - Sending emails via SMTP (Gmail)
  - Answering computational/factual questions via WolframAlpha
- Robust fallback and clarifying prompts for better usability
- Support for both voice commands and typed input for easier testing
- A modern GUI built with Tkinter featuring:
  - Scrollable dialog output area
  - Input entry box for typed commands
  - "Start Listening" button for voice capture
  - AI-themed background image for an attractive interface

Features

- Speech Recognition using Google's API (via the speech_recognition library)
- Text-to-Speech with pyttsx3 engine for spoken responses
- Wikipedia summary fetching with the wikipedia library
- Weather reporting using OpenWeatherMap API
- Email sending through SMTP (Gmail)
- Query answering using WolframAlpha API for calculations and facts
- Multithreaded GUI to avoid freezes during voice listening
- User-friendly conversation logs displayed in the GUI

Requirements

- Python 3.7 or newer
- Internet connection for API calls and speech recognition
- Microphone connected for voice commands

Python Packages

Install required packages via pip:

pip install speechrecognition pyttsx3 wikipedia requests wolframalpha pyaudio pillow

Note:
Installing pyaudio can be challenging on Windows. If you encounter issues, please refer to precompiled wheels online for your Python version.

Setup Instructions

1. Clone or download the project files.

2. Add your API keys and email credentials:
   - Update the variables in the script as described.

3. Prepare your Gmail account for sending emails:
   - Enable "Less Secure Apps" or create an App Password if 2FA enabled.

4. Run the assistant:

   python main.py

5. Using the assistant GUI:
   - Click Start Listening and speak commands.
   - Or type commands into the input box and press Enter or Send.
   - View the conversation logs and assistant responses in the text area.

Example Commands

| Command Example                 | Description                          |
|-------------------------------|------------------------------------|
| "Wikipedia Albert Einstein"    | Searches Wikipedia for Albert Einstein |
| "Tell me about Machine Learning" | Searches Wikipedia similarly      |
| "Open YouTube"                  | Opens YouTube in your default browser |
| "What is the time?"             | Announces the current time          |
| "What is the weather?"          | Prompts for city, then reads weather |
| "Send email"                   | Starts email creation flow          |
| "Calculate 2 plus 2"            | Computes using WolframAlpha         |
| "Exit" or "Bye"                 | Closes the assistant                |

Troubleshooting

- PyAudio installation issues:
  Use precompiled wheels for Windows from trusted sources if pip install fails.

- Speech Recognition service down:
  Make sure you have internet connectivity.

- Microphone issues:
  Verify your microphone is working and set as default input device.

- API failures:
  Double-check that your API keys are valid and not expired.

Extending the Assistant

- Add smart home device controls APIs for IoT integration.
- Integrate advanced NLP models (like OpenAI GPT) for richer conversation.
- Improve GUI with custom themes, voice/mic status indicators.
- Add logging for performance analysis and debugging.

Credits

- Speech Recognition: speech_recognition Python library
- Text-to-Speech: pyttsx3
- Wikipedia API: wikipedia Python library
- WolframAlpha API: WolframAlpha Developer Portal
- Weather Data: OpenWeatherMap
- GUI development using Python's Tkinter library
- Background image courtesy of your downloaded AI-themed image

License

This project is provided as-is for learning and personal use. Please credit accordingly if you use this code.
"""