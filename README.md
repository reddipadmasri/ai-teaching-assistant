# AI-Powered Teaching Assistant

## Overview
This project implements an AI-powered teaching assistant for the AU Campus Recruitment 2026 AI/ML Engineer Technical Assessment.  
It focuses on two main capabilities:
1. **Student Query Understanding (ML + LLM)**
2. **Adaptive Learning Path Recommendation**

The system takes a student query as input, classifies intent, topic, and difficulty using ML, refines it with a local LLM, and provides personalized learning recommendations.

---

## Features
- **Query Understanding**: Intent, Topic, Difficulty classification using MiniLM embeddings + ML model
- **LLM Refinement**: Flan-T5 small model refines predictions
- **Adaptive Recommendations**: Suggests next topic, revision, and difficulty adjustments based on past performance
- **JSON output**: Structured response for easy integration
- **Optional UI**: Basic HTML/CSS frontend can be used to enter queries and display results in browser (optional)

---

## Installation

1. Clone this repository:
```bash
git clone <your-github-repo-link>
cd ai_teaching_assistant
Install dependencies:

pip install -r requirements.txt
Or manually:

pip install transformers torch sentence-transformers numpy
Run the program:

python main.py
Optional: To use the HTML/CSS UI, open index.html in a browser. It connects to the backend script to input queries and display outputs.

Usage
Run the program

Enter a student query, e.g.:

Give me an advanced explanation of gradient descent
Output:

Final Query Understanding: {'intent': 'Explanation', 'topic': 'Gradient Descent', 'difficulty_level': 'Advanced'}
Recommendation: {'next_topic': 'Gradient Descent', 'action': 'Practice', 'difficulty_adjustment': 'Same'}
Optional UI: You can type the same query in the browser and view the JSON output formatted nicely.

Project Structure
ai_teaching_assistant/
├── main.py             # Main execution script
├── query_understanding.py   # ML classification using MiniLM
├── llm_refiner.py      # LLM refinement using Flan-T5
├── recommendation.py   # Adaptive learning path logic
├── templates- index.html          # Optional HTML,CSS frontend
├── requirements.txt    # Python dependencies
└── README.md
Notes:
No real dataset used; synthetic student data created for demonstration.

Works fully offline using local LLM.

Windows warnings for HuggingFace cache are normal.

Optional HTML/CSS frontend can be used for better visualization.