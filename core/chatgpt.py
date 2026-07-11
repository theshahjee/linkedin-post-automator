from time import sleep
from openai import OpenAI, RateLimitError, APIStatusError

from utils import custom_print


class IncompleteResponse(Exception):
    """Raised when we decide not to resume a truncated answer."""
    pass


class ChatGpt:
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)

    def ask(
        self,
        messages: list[dict[str, str]],
        token_limit: int = 150,
        model: str = "gpt-4o-mini",
        temp: float = 1.0,
        retry_limit: int = 5,
    ) -> str | None:

        retries = retry_limit

        while retries >= 0:
            retries -= 1
            try:
                completion = self.client.chat.completions.create(
                    model=model,
                    messages=messages,
                    max_tokens=token_limit,
                    temperature=temp,
                )

                # Skip and retry if the model stopped for any reason other than
                # a natural completion (e.g. hit the token limit).
                if completion.choices[0].finish_reason != "stop":
                    continue

                usage = completion.usage
                custom_print(
                    "Tokens Used:\n"
                    f"    Prompt Tokens:     {usage.prompt_tokens}\n"
                    f"    Completion Tokens: {usage.completion_tokens}\n"
                    f"    Total Tokens:      {usage.total_tokens}"
                )
                return completion.choices[0].message.content.strip()

            except RateLimitError:                          # 429
                custom_print("Rate limit exceeded. Retrying in 60 seconds...")
                sleep(60)

            except APIStatusError as err:                   # any 4xx / 5xx
                if err.status_code == 503:                  # Service Unavailable
                    custom_print("The server is overloaded. Retrying in 60 seconds...")
                    sleep(60)
                else:
                    raise

            except IncompleteResponse:
                custom_print("Response not complete. Retrying in 60 seconds...")
                sleep(60)

        return None
