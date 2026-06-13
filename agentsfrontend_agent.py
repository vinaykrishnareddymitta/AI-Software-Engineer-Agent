from model import ask_ai



def create_frontend(requirement):


    prompt=f"""

Act as React developer.

Create frontend code.

Include:

components
pages
API calls


Project:

{requirement}


"""


    return ask_ai(prompt)