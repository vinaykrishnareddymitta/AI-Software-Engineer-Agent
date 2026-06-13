from model import ask_ai



def create_database(requirement):


    prompt=f"""

You are database engineer.

Generate:

SQL tables
relationships
constraints


Project:

{requirement}


"""


    return ask_ai(prompt)