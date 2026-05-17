# AI Python Tutor

An AI-powered tutoring system for learning Python programming using ChatGPT.

## Features

1. Explain Python concepts
2. Generate code examples
3. Debug code errors
4. Create practice exercises
5. Give feedback on student code

## Setup

Install the required package:
```bash
pip install openai
```

Add your OpenAI API key in `config.py`.

## Usage

Run the program:
```bash
python ai_tutor.py
```

Choose options 1-5 from the menu to use different tutoring features.

## How It Works

- Uses GPT-3.5-turbo API
- Tracks tokens and costs for each interaction
- Maintains conversation context
- Each module uses specialized prompts to guide responses

## Files

- `ai_tutor.py` - Main program
- `config.py` - API key configuration
- `requirements.txt` - Dependencies
- `test_examples.txt` - Test cases