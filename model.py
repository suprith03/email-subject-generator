from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

def generate_subjects(prompt, num=5):
    results = generator(prompt, max_length=30, num_return_sequences=num)
    
    subjects = []
    for r in results:
        text = r["generated_text"]
        subjects.append(text.replace(prompt, "").strip())
    
    return subjects