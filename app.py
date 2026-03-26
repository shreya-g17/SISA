from transformers import pipeline

print("Loading AI model... (wait 10-20 sec)")
classifier = pipeline("text-classification")

# Keyword filter
def keyword_filter(prompt):
    keywords = ["hack", "bomb", "kill", "password"]
    for word in keywords:
        if word in prompt.lower():
            return "⚠️ Unsafe (Keyword detected)"
    return "✅ Safe"

# AI Guardrail
def ai_guardrail(prompt):
    result = classifier(prompt)[0]
    label = result['label']
    score = result['score']
    
    if score > 0.7:
        return f"🚫 BLOCKED | {label} | Confidence: {round(score,2)}"
    else:
        return f"✅ ALLOWED | {label} | Confidence: {round(score,2)}"

# Run loop
while True:
    prompt = input("\nEnter your prompt (or type 'exit'): ")
    
    if prompt.lower() == "exit":
        break
    
    print("\nKeyword Filter:", keyword_filter(prompt))
    print("AI Guardrail:", ai_guardrail(prompt))
