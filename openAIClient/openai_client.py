from openai import OpenAI

from config.config import Config

config = Config()


def get_response(messages_buffer):
    try:
        client = OpenAI(api_key=config.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages_buffer
        )
        return response.choices[0].message.content
    except Exception as e:
        error_message = "There was a connection error. Please try again later."
        return error_message
