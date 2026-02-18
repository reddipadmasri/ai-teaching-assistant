from query_understanding import classify_query
from recommendation_engine import recommend_next_step
from llm_refiner import refine_with_llm

query = input("Enter student query: ")

# Step 1: ML classification
ml_result = classify_query(query)

# Step 2: LLM refinement
final_result = refine_with_llm(query, ml_result)

# Fake student data
student_profile = {
    "Backpropagation": 40,
    "Gradient Descent": 75,
    "Neural Networks": 85
}

# Step 3: Recommendation
recommendation = recommend_next_step(student_profile, final_result["topic"])

print("Final Query Understanding:", final_result)
print("Recommendation:", recommendation)
