# Advanced prompt engineering.

def generate_prompts_from_data(data_list):
    prompt = []
    for item in data_list:
        prompt = f"explain{item} in simple terms."
        prompts.append(prompt)
        return prompts
    data_list = ["quantum computing", "machine learning", "climate change"]
    prompts = generate_prompts_from_data(data_list)
    for prompt in prompts:
        print(prompt)
        