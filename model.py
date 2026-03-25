from transformers import pipeline


generator = pipeline("text-generation", model="gpt2")

def generate_subjects(prompt, num=5):
    results = generator(
        prompt,
        max_length=20,              
        num_return_sequences=num,
        do_sample=True,
        temperature=0.7,
        top_k=50,
        truncation=True
    )

    subjects = []
    for r in results:
        text = r["generated_text"]

        # Clean output
        text = text.replace(prompt, "").strip()
        text = text.split(".")[0]   
        text = text[:60]            

        if len(text) > 5:
            subjects.append(text)

    return list(set(subjects))  