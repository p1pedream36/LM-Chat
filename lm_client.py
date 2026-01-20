from openai import OpenAI
import settings

api_key = settings.settings.api_key
if not api_key:
    raise ValueError(
        "API ключ не найден. Убедитесь, что переменная API_KEY "
        "установлена в .env файле или окружении."
    )

client = OpenAI(
    api_key=settings.settings.api_key,
    base_url=settings.settings.api_base_url
)


def get_answer_from_lm(prompt: str):
    try:
        response = client.chat.completions.create(
            model=settings.settings.model_name,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Ошибка при запросе к нейросети: {e}")
        return f"Ошибка при обработке запроса: {e}"
