from transformers import pipeline, set_seed

# GPT-2 modelini yükle
generator = pipeline('text-generation', model='gpt2-medium')

def ai_question_generator(topic, difficulty):
    set_seed(42)
    prompt = f"Generate a {difficulty} level question about {topic}:"
    
    response = generator(
        prompt,
        max_length=100,
        num_return_sequences=1,
        temperature=0.7 if difficulty == "hard" else 0.3
    )
    
    return response[0]['generated_text']

# Örnek kullanım
print(ai_question_generator("quantum physics", "hard"))
print(ai_question_generator("basic algebra", "easy"))