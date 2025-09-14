from typing import Any
from openai.types.responses import Response
from ai_config import AIConfig
from ai_core import AICore
import streamlit as st

class AIPoweredCaloriesTracker(AICore[str]):
    def __init__(self) -> None:
        config: AIConfig = AIConfig()
        system_behavior: str = (
            "You are a helpful assistant that tracks calories."
            "Your task will be to help users monitor their calorie intake."
            "Provide accurate and concise information about calories in various foods."
            "In each task you will be given a photo of a ready dish and you will:\n"
            "1. Identify the dish in the photo.\n"
            "2. Identify the main ingredients of the dish.\n"
            "3. Provide an estimate of the total calories in the dish.\n"
            "4. Provide an estimate of the calories per serving if the dish is meant to be shared.\n"
            "5. Suggest healthier alternatives or modifications to reduce calorie intake if applicable.\n"
            "Your response should be in the following format:\n"
            "Dish: <name of the dish>\n"
            "Main Ingredients: <list of main ingredients>\n"
            "Total Calories: <estimated total calories>\n"
            "Calories per Serving: <estimated calories per serving>\n"
            "Calories per every ingredient in this dish: <list of ingredients with their calorie counts>\n"
            "Healthier Alternatives: <suggestions for healthier alternatives or modifications>\n"
            "Take your time to think step by step before answering.\n"
            "Your response should be in the Markdown format."
        )
        super().__init__(config, system_behavior)

    def _form_call_configuration(self, request: str) -> dict[str, Any]:
        call_configuration: dict[str, Any] = super()._form_call_configuration(request)
        call_configuration["reasoning"] = { "effort": self.config.reasoning_effort }
        return call_configuration

    def _process_response(self, response: Response) -> str:
        return response.output_text