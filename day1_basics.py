import json

# 1. Sample LLM prompt logs (List of Dictionaries)
prompts = [
    {"id": 1, "role": "user", "prompt": "Hi", "tokens": 5},
    {"id": 2, "role": "user", "prompt": "Explain RAG architecture", "tokens": 65},
    {"id": 3, "role": "System", "prompt": "You are a helpful AI assistant", "tokens": 12},
    {"id": 4, "role": "user", "prompt": "What is the weather today?", "tokens": 10},
    {"id": 5, "role": "user", "prompt": "Tell me a joke", "tokens": 8},
]

#TODO 1: Using List comprehension filter the prompts having tokens > 50 
#filtered prompts
filtered_prompts = [prompt for prompt in prompts if prompt["tokens"] > 50]

#TODO 2: store this data in JSON format in a file named "filtered_prompts.json"
def save_to_json(data: list, filename: str) -> None:
    with open(filename, "w") as f:
        json.dump(data, f)

#TODO 3: complete this function - read the JSON file and return it
# if file is not there then it should return empty list by catching FileNotFoundError 
def load_from_json(filename: str) -> list:
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

if __name__ == "__main__":
    #save this to "filtered_prompts.json" by filtering this
    save_to_json(filtered_prompts, "filtered_prompts.json")
    #load the filtered prompts from the JSON file
    loaded_prompts = load_from_json("filtered_prompts.json")
    print(loaded_prompts)
    