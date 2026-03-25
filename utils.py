def generate_subjects(context, tone):
    context = context.capitalize()

    if tone == "formal":
        return [
            f"Application for {context} Position",
            f"Regarding {context} Opportunity",
            f"Interest in {context} Role",
            f"{context} Position – Application",
            f"Applying for {context} Role"
        ]

    elif tone == "casual":
        return [
            f"Hey! About the {context} role",
            f"Quick chat on {context}?",
            f"Interested in {context} 😊",
            f"Let’s talk {context}",
            f"{context} – Let’s connect!"
        ]

    elif tone == "marketing":
        return [
            f"🚀 Exciting {context} Opportunity!",
            f"Don’t Miss This {context} Role",
            f"Join Us: {context} Opening",
            f"Your Next Big Move: {context}",
            f"Apply Now – {context} Role"
        ]

    elif tone == "urgent":
        return [
            f"Urgent Hiring: {context}",
            f"Immediate Opening – {context}",
            f"{context} Role – Apply Today",
            f"Act Fast: {context} Needed",
            f"Priority Hiring for {context}"
        ]

    else:
        return [
            f"{context} Opportunity",
            f"{context} Role Open",
            f"Join Us as {context}",
            f"{context} Position Available",
            f"{context} – Apply Now"
        ]