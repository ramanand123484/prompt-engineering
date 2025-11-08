#7. advanced prompt engineering

def create_stepwise_prompt(context):
    step1_prompts = f"summarize this text: {context}"
   # Generate an AI summary (this is hypothetical code for an API)
    ai_summary = "This is a summary of the context."  # Placeholder for the actual AI API response
    step2_prompt = f"Based on the summary: '{ai_summary}', answer the following question: what "
    return step1_prompts, step2_prompt

context = "Artificial intelligence has become a pivotal technology in the 21st century..."
step1, step2 = create_stepwise_prompt(context)
print("step 1 prompt:", step1)
print("step 2 prompt:", step2)