from model import ask_ai



def generate_tests(code):


    prompt=f"""

Create unit tests.

Find possible errors.


CODE:

{code}

"""


    return ask_ai(prompt)