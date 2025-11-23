from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch


class NavXModel:
    def __init__(self):
        model_name = "HuggingFaceH4/zephyr-7b-beta"

        self.pipe = pipeline(
            "text-generation",
            model=model_name,
            torch_dtype=torch.float32,
            device_map="cpu",
            max_new_tokens=512,
        )

    def generate(self, prompt):
        response = self.pipe(prompt)[0]["generated_text"]
        return response
