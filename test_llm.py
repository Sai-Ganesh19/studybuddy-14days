
# from studybuddy.llm import get_llm

# # Get the configured language model
# llm = get_llm()

# # Send a message to the model
# reply = llm.invoke([
#     ("system", "You are a patient teacher for absolute beginners."),
#     ("human", "Explain what an LLM is in 3 short lines.")
# ])

# # Display the AI response
# print(reply.content)



from studybuddy.llm import get_llm

llm = get_llm()

# Experiment 1: Patient teacher
reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines.")
])

print("\n--- PATIENT TEACHER ---")
print(reply.content)


# Experiment 2: Strict examiner
reply = llm.invoke([
    ("system", "You are a strict examiner. Give a precise and formal explanation."),
    ("human", "Explain what an LLM is in 3 short lines.")
])

print("\n--- STRICT EXAMINER ---")
print(reply.content)


# Experiment 3: Friend using cricket examples
reply = llm.invoke([
    ("system", "You are a friendly person who explains difficult concepts using cricket examples."),
    ("human", "Explain what an LLM is in 3 short lines.")
])

print("\n--- CRICKET FRIEND ---")
print(reply.content)

# from studybuddy.llm import get_llm

# # Temperature 0
# llm_cold = get_llm()
# llm_cold.temperature = 0

# reply = llm_cold.invoke([
#     ("system", "You are a friendly financial literacy teacher."),
#     ("human", "Explain compound interest using a simple real-life example.")
# ])

# print("\n--- TEMPERATURE 0 ---")
# print(reply.content)


# # Temperature 1
# llm_warm = get_llm()
# llm_warm.temperature = 1

# reply = llm_warm.invoke([
#     ("system", "You are a friendly financial literacy teacher."),
#     ("human", "Explain compound interest using a simple real-life example.")
# ])

# print("\n--- TEMPERATURE 1 ---")
# print(reply.content)