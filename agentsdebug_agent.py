from model import ask_ai



def debug(code):


    prompt=f"""

Review code.

Find:

bugs
security problems
performance issues


CODE:

{code}

"""


    return ask_ai(prompt)