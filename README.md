# LangChain Learning Simple Practice Script

## Overview

This small project is the result of getting familiar with the basics of LangChain. My goal was simply to understand how it helps structure interactions with language models and then build a very small working example to apply what I learned.

What I Learned

Here are the main ideas I picked up:

Prompt Templates: A clean way to write a prompt once and reuse it with different inputs.

Model Wrapper: LangChain gives an easy interface for calling models like Gemini without manually handling API requests.

Execution Flow: Using a simple sequence, I can connect the prompt, the model, and the output parser so the whole thing runs with one call.

These concepts were enough to put together a basic script that explains any topic in few words.

## What the Script Does

app.py takes a topic --> sends it through a prompt template --> asks the Gemini model for an explanation --> and prints the response.

How to Run It

Install the required dependencies:

pip install langchain-google-genai google-genai python-dotenv langchain-core


Add a .env file with:

GOOGLE_API_KEY=your_key_here


Run the script:

python3 app.py

Why This Approach

I wanted to start with something easy to understand end-to-end, rather than jumping into more complex LangChain features. With this poc you can get a feel for how the pieces fit together before exploring anything more advanced.

## Output

Output:

![Output](./o.png)