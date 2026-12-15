# Lesson 37: Sampling: temperature, top-k, top-p - the same idea with the real library
# Reference code: needs the packages below and (for LLM calls) an API key.

# Sampling options when generating text
model.generate(**inputs, do_sample=True,
               temperature=0.7, top_k=50, top_p=0.9)
