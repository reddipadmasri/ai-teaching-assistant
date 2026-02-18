from transformers import pipeline
import json

generator = pipeline(
    "text-generation",
    model="google/flan-t5-small"
)

def refine_with_llm(query, ml_output):

    prompt = f"""
    A student asked: "{query}"

    ML Prediction:
    Intent: {ml_output['intent']}
    Topic: {ml_output['topic']}
    Difficulty: {ml_output['difficulty_level']}

    Return corrected JSON only.
    """

    response = generator(prompt, max_length=150)

    text = response[0]['generated_text']

    try:
        start = text.find("{")
        end = text.rfind("}") + 1
        json_text = text[start:end]
        return json.loads(json_text)
    except:
        return ml_output
