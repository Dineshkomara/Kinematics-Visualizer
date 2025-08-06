# PhysiQuest: The AI-Powered Physics Problem Visualizer

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)
![Status](https://img.shields.io/badge/status-in%20development-orange.svg)

PhysiQuest is a web application that revolutionizes physics learning. Simply provide a physics problem—either as text or an image—and our AI will generate a detailed, step-by-step explanation along with a custom visual diagram to help you understand the solution.

![Showcase of PhysiQuest UI](https://i.imgur.com/example-placeholder.png)
*(A placeholder for a future screenshot of your application)*

---

## 🚀 Core Features

* **Multi-Modal Input**: Accepts questions via direct text input or image uploads.
* **AI-Powered Vision**: Uses the LLaVA multi-modal model to understand problems from images.
* **Detailed Explanations**: Leverages the Llama 3 language model to generate clear, step-by-step solutions.
* **Dynamic Visualizations**: Automatically generates Python `matplotlib` code to create diagrams, graphs, or free-body representations for the specific problem.
* **Local First**: Runs entirely on your local machine using Ollama, ensuring privacy and no API costs.

---

## 🛠️ How It Works (Architecture)

The application follows a 5-step pipeline to process a user's request:

1.  **Input**: The user provides a physics problem through the web interface (built with Flask).
2.  **Vision Analysis (if image)**: The image is sent to the locally-running **LLaVA** model, which extracts the text of the problem.
3.  **Solution Generation**: The problem text is sent to the **Llama 3** model with a detailed prompt asking for two things:
    * A textual, step-by-step solution.
    * A Python script to visualize the solution.
4.  **Code Execution**: The application securely executes the generated Python script, which saves a plot or diagram as an image file (`output.png`).
5.  **Display Results**: The front-end displays the detailed explanation alongside the newly generated visual.

---

## 💻 Tech Stack

* **Backend**: Python
* **Web Framework**: Flask
* **LLM Serving**: [Ollama](https://ollama.com/)
* **Core Models**:
    * `llava`: For image-to-text understanding.
    * `llama3`: For problem-solving and code generation.
* **Libraries**: `matplotlib`, `Pillow`, `python-dotenv`

---

## ✅ Prerequisites

Before you begin, ensure you have the following installed on your system:

* [Python 3.9+](https://www.python.org/downloads/)
* [Ollama](https://ollama.com/download)
* [Git](https://git-scm.com/downloads)

---

## ⚙️ Setup and Installation

Follow these steps to get your local development environment running.

**1. Clone the repository:**
```bash
git clone [https://github.com/your-username/physiquest.git](https://github.com/your-username/physiquest.git)
cd physiquest