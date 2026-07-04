# 🚀 Smart ChatBot — LangChain + HuggingFace + Streamlit

A simple, fast conversational chatbot built with **LangChain**, **HuggingFace Inference Endpoints**, and **Streamlit**. It keeps track of chat history and streams responses in real time.

## ✨ Features

- 💬 Real-time streaming responses
- 🧠 Conversation memory (remembers previous messages in the session)
- 🔀 Switch between multiple HuggingFace models (Llama 3.1 8B Instruct, Qwen2.5 7B Instruct)
- 🔑 Bring-your-own HuggingFace API key (entered securely in the sidebar, never stored)
- 🧹 One-click chat history clear

## 🛠️ Tech Stack

- [Streamlit](https://streamlit.io/) — UI
- [LangChain](https://www.langchain.com/) — orchestration
- [langchain-huggingface](https://python.langchain.com/docs/integrations/chat/huggingface/) — HuggingFace chat model integration
- [HuggingFace Inference Endpoints](https://huggingface.co/inference-endpoints) — LLM hosting

## 📦 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/<SiddharthPandey01>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Usage

Run the Streamlit app:
```bash
streamlit run qaChatbot.py
```

Then, in the app:
1. Open the sidebar and paste your [HuggingFace API token](https://huggingface.co/settings/tokens).
2. Choose a model from the dropdown.
3. Start chatting!

## 🔑 Getting a HuggingFace API Key

1. Sign up / log in at [huggingface.co](https://huggingface.co).
2. Go to **Settings → Access Tokens**.
3. Create a new token with **read** access.
4. Paste it into the app's sidebar (it is used only for your local session and is never saved).

## 📁 Project Structure

```
.
├── qaChatbot.py        # Main Streamlit app
├── requirements.txt    # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

## 🗺️ Roadmap / Ideas

- [ ] Add support for custom system prompts
- [ ] Persist chat history across sessions
- [ ] Add support for local/open-source models via Ollama
- [ ] Deploy to Streamlit Community Cloud

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## 🙌 Acknowledgements

Built while learning Generative AI basics with LangChain and HuggingFace.
