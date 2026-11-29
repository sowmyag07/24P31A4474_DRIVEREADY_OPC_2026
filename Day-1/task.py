from groq import Groq

client = Groq()

# Practical 1: Temperature comparison
for temperature in [0.2, 1.2]:
    print(f"\nTemperature: {temperature}")

    for i in range(3):
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            temperature=temperature,
            messages=[
                {
                    "role": "user",
                    "content": "Write a tagline for Sweet Crumbs"
                }
            ]
        )

        print(response.choices[0].message.content)
