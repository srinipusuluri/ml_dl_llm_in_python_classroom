# Lesson 41: Fine-tuning & LoRA - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# pip install peft
# LoRA adapters on a pre-trained model
from peft import LoraConfig, get_peft_model
model = get_peft_model(base, LoraConfig(r=8, lora_alpha=16,
                                        target_modules=["q_proj","v_proj"]))
