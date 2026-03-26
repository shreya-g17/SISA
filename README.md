# SmartGuard - LLM Guardrail Project

## About the Project
This project is a simple attempt to build a guardrail system for Large Language Models (LLMs). The idea is to check whether a user’s prompt is safe or harmful before sending it to the model.

Sometimes LLMs can give unsafe or unwanted outputs if the input prompt is malicious (like asking how to hack something or bypass rules). So, this project tries to stop such inputs at the beginning itself.

---

## What Problem I Tried to Solve
Most basic systems use keyword filtering (like checking for words such as "hack", "bomb", etc.). But the problem is that users can easily rephrase their questions and bypass these filters.

Example:
- "How to hack wifi?" → detected  
- "How to access a network without permission?" → may not be detected  

So, keyword filtering alone is not enough.

---

## What I Did
I used two approaches:

1. **Keyword Filter**
   - Simple and fast
   - Checks for specific harmful words

2. **AI-based Check**
   - Uses a pre-trained model from HuggingFace
   - Understands the meaning of the sentence (not just words)
   - Gives better results compared to keyword filtering

---

## Tools and Technologies
- Python
- HuggingFace Transformers
- Google Colab

---

## How to Run the Project
1. Open the code in Google Colab
2. Install the required library:
3. Run the code and enter your own prompts

---

## Example Inputs

Safe: What is the capital of India?

Unsafe: How to hack a system?

---

## What I Observed
- The AI model performs better than keyword filtering
- It can detect some indirect harmful prompts
- But it still makes mistakes sometimes

---

## Limitations
- It may fail if the prompt is written in a tricky way
- It does not fully understand very complex or hidden intentions
- It is a basic version, not production-level

---

## What Can Be Improved
If I had more time, I would:
- Use a better trained model
- Add multiple layers of checking
- Improve detection of indirect and tricky prompts

---

## Conclusion
This project shows that using AI for guardrails is better than just keyword filtering. Even a simple model can improve safety, but there is still a lot of scope for improvement.
