from model import ask_ai



def analyze_requirement(requirement):


    prompt=f"""

You are a senior software architect.

Analyze this requirement:

{requirement}


Return:

1. Technology stack
2. Database design
3. API routes
4. Folder structure

"""


    return ask_ai(prompt)