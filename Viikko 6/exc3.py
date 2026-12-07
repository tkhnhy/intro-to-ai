from smolagents import CodeAgent, TransformersModel, tool

model = TransformersModel(model_id="Qwen/Qwen2.5-Coder-3B-Instruct", max_new_tokens=400)

@tool
def reverse_word(word: str) -> str:
    """Reverses a word.
    Args:
        word: any word
    """
    return word[::-1]

agent = CodeAgent(tools=[reverse_word], model=model, max_steps=5)
agent.run("What is the word 'Cool' when reversed?")

agent.run("How many words are in the bible?")

"""
The agent receives a question and evaluates whether any of its available tools can help solve it. 
If a tool is relevant, it generates code to call that tool and uses the returned result to formulate its answer. 
If no tool is needed, it can answer directly using its own language model capabilities.
Here it should use reverse_word for reversing 'Cool', but not for answering a general knowledge question about the Bible.
"""