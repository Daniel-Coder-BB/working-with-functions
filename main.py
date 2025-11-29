def right_justify(s):
    letter_count = len(s)
    return " "*(70-letter_count)+s
print(len(right_justify("monty")))
print(right_justify("monty"))
