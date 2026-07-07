# Simple AI Chatbot

This is a small educational project created to understand the fundamental concepts behind AI chatbots.

The primary goal of this project was learning rather than building a production-ready application. Some parts of the implementation may not follow industry best practices, but they were intentionally written using only the knowledge I had at the time. In fact, almost every line of code in this project was learned while building it.

## What I Learned

* Working with APIs in Python projects
* Python fundamentals
* Basic HTML
* Using the `requests` library
* Parsing and cleaning API responses
* Working with JSON files
* Basic clean code principles
* Basic Git and GitHub workflow

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd <repository-folder>
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root and add your API key:

```env
API_KEY=your_api_key_here
```

This project uses the **[Free Models Router](https://openrouter.ai/openrouter/free)** provided by OpenRouter.

To get an API key:

1. Create an account on [OpenRouter](https://openrouter.ai).
2. Generate a new API key.
3. Paste it into your `.env` file. 

## Learning Resources

* [W3school Python Tutorial](https://www.w3schools.com/python/default.asp)
* [W3school Python Requests Module](https://www.w3schools.com/python/module_requests.asp)
* [W3school Python JSON](https://www.w3schools.com/python/python_json.asp)
* [W3school Git Tutorial](https://www.w3schools.com/git/default.asp)