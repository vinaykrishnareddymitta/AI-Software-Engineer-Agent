from model import ask_ai



def create_backend(requirement):


    prompt=f"""

Act as backend engineer.

Generate FastAPI backend code.

Include:

models
routes
authentication
database connection


Requirement:

{requirement}


"""


    return ask_ai(prompt)