#Generating prompt using python loop

topics = ["artifical intelligence", "space exploration", "ancient history"]
tones = ["serious", "humorous", "inspirational"]

# Create a list of prompts based on combnations of topics and tones.
prompts = []
for topic in topics:
    for tone in tones:
        prompt = f"wirte a {tone} story about{topic}."
        prompts.append(prompt)
    
    # print all generated prompts.
    for prompt in prompts:
        print(prompt)