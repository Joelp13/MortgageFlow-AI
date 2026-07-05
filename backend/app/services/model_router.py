import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class ModelRouter:
    """
    Centralized router for all Groq model calls.
    """

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY not found in .env"
            )

        self.client = Groq(api_key=api_key)

        self.default_model = os.getenv(
            "DEFAULT_MODEL",
            "llama-3.1-8b-instant",
        )

    def generate(
        self,
        prompt: str,
        model: str | None = None,
        temperature: float = 0,
        response_format: str = "json",
    ) -> str:
        """
        Generate a response using the selected Groq model.
        """

        selected_model = model or self.default_model

        kwargs = {}

        if response_format == "json":
            kwargs["response_format"] = {
                "type": "json_object"
            }

        response = self.client.chat.completions.create(
            model=selected_model,
            temperature=temperature,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            **kwargs,
        )

        return response
    

    def choose_model(self, state) -> str:
        """
        Select the most appropriate model based on
        application complexity.
        """

        application = state.mortgage_application

        if application is None:
            return self.default_model

        selected_model = "llama-3.1-8b-instant"

        # High-value mortgages
        if (
            application.loan_amount is not None
            and application.loan_amount >= 1_000_000
        ):
            selected_model = "llama-3.3-70b-versatile"

        # Very large free-text applications
        elif (
            application.application_notes
            and len(application.application_notes) > 500
        ):
            selected_model = "llama-3.3-70b-versatile"

        print(
            f"[Model Router] Selected model: {selected_model}"
        )

        return selected_model