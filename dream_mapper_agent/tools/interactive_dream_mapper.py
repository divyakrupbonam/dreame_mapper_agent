# interactive_dream_mapper.py
from dream_mapper_agent.agent import root_agent

print("=== Dream Mapper Agent Interactive Session ===")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("[user]: ")
    if user_input.lower() == "exit":
        print("Exiting session.")
        break

    # Send the input to the agent
    response = root_agent.run(user_input)
    print(f"[agent]: {response}\n")
