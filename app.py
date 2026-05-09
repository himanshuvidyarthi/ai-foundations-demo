names = ["Alice", "Bob", "Charlie", "David", "Eve"]

user = {
    "name": "Alice", 
    "age": 25
}

users_database = [
    {"id": 101, "name": "Alice", "role": "admin", "is_active": True},
    {"id": 102, "name": "Bob", "role": "user", "is_active": False},
    {"id": 103, "name": "Charlie", "role": "editor", "is_active": True}

]

print(users_database)


#Traditional Approach 
active_users = []
for user in users_database:
    if user["is_active"]:
        active_users.append(user["name"])
print(active_users)

# Actual Approach 

active_users = [user["name"] for user in users_database if user["is_active"]]
print(active_users)

print(f"System Log: Found {len(active_users)} active users.\n")


# range based iteration 

for i in range(len(names)):
    print(names[i])

salaries = [30000, 40000, 50000]

for i in range(len(salaries)):
    salaries[i] = salaries[i] + 5000 
print(salaries)

# gives you access to just read only values 
for name in names:  
    print(names)

#enumerate

for index, name in enumerate(names, start =1): # here start is the value number not the index
    print(f"{index}, {name}")

#zip 

students = {"Alice", "Bob", "Charlie"}
scores = [85,98,78]

for student, score in zip(students, scores):
    print(f"{student} scored{score}")

#list(zip(students, scores))
# [("Alice", 85), ("Bob", 95).....]

print("=========================")

for key in user:
    print(key)

for value in user.values():
    print(value)

for key, value in user.items():
    print(f"{key} - {value}")

matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

for row in matrix:
    for value in row:
        print(value)

# def demo(**kwargs): #it helps in dynamic list of params
#     print(kwargs)

# demo(a=1)

# demo(a=1, a=2)

# demo(a=1,b=2,c=3)

#do - this function will get a list of parameters, and you have to print the key value par of each
def print_all():
    for key, value in kwargs.items():
        print(f"{key} = {value}")
        print("===End====")

#print_all(name = "Alice")
#print_all(name = "Alice", age = 25)
#print_all(name = "Alice", age = 25, role = 'admin')

def config(**kwargs):
    temp = kwargs.get("temperature", 0.5)
    print(temp)
    
config(temperature = 0.9)

#break - 10 minutes 

context_block = ""
for index, name in enumerate(active_users, start = 1):
    context_block += f"{index}. {name}\n"
print(context_block)


# System instruction 
# Task 
# Data 
# Closing instruction

system_prompt = f"""
    System Instruction: You are a corporate communication assistant.
    Task: Write a highly professional welcome message for the following active team member.

    Active Members:
    {context_block}

    Pleasue keep the tone encouraging and brief. 
    """

print("-----GENERATED PROMPT/PAYLOAD----")
print(system_prompt)
print("----END\n")

def execute_mock_llm_call(prompt_text, model_engine= "gpt-4", **kwargs):
    print(f"Routing request to target model: {model_engine}")

    print(f"Applying dynamic configuratio {kwargs}")

    print(f"Awaiting API response \n") 

    return f"Mock API output: Welcome abord, {', '.join(active_users)}! Let's get to work."

if __name__ == "__main__":
    api_response = execute_mock_llm_call(
        prompt_text= system_prompt,
        model_engine="gpt-4-turbo",
        max_tokens = 250, 
        top_k = 50
    )

    print(f"Final Result: \n{api_response}")

    