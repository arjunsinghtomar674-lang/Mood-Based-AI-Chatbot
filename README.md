# 🤖 Mood-Based AI Chatbot

An interactive AI chatbot that responds according to the user's selected mood and personality. Built using Python, LangChain, Groq API, and Streamlit.

## 🚀 Features

- 😡 **Angry Mode:** Responds in an aggressive and playful manner.
- 😂 **Funny Mode:** Generates humorous responses and jokes.
- 😢 **Sad Mode:** Responds in a sad and emotional tone.
- 💬 Interactive chat interface using Streamlit.
- 🧠 Maintains conversation history using LangChain messages.
- ⚡ Fast AI responses powered by Groq.

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- LangChain Groq
- GPT-OSS-20B
- Python Dotenv

## 📸 Application Screenshots

Add your application screenshots in the `screenshots` folder.

### Chatbot Interface
![Chatbot UI](screenshots/chatbot.png)

### Angry Mode
![Angry Mode](screenshots/angry.png)

### Funny Mode
![Funny Mode](screenshots/funny.png)

### Sad Mode
![Sad Mode](screenshots/sad.png)

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/arjunsinghtomar674-lang/Mood-Based-AI-Chatbot.git
```

### 2. Navigate to the project directory

```bash
cd Mood-Based-AI-Chatbot
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## 🧠 How It Works

1. The user selects an AI personality.
2. The selected personality is passed through a SystemMessage.
3. User queries are stored as HumanMessage.
4. The Groq-powered LLM generates responses.
5. AI responses are stored as AIMessage.
6. Conversation history maintains context throughout the chat.

## 👨‍💻 Author

**Arjun Singh Tomar**

GitHub: [arjunsinghtomar674-lang](https://github.com/arjunsinghtomar674-lang)

---

⭐ If you like this project, consider giving it a star!
