import sys
import io

old_stdout = sys.stdout
sys.stdout = buffer = io.StringIO()

#code = """print("hello")"""
code = """
import random
print(random.randin(0, 10))
"""
#exec(code)

try:
    exec(code)
except Exception as e:
    print(f"Error executing generated code : {e}")

sys.stdout = old_stdout
output = buffer.getvalue()
print(output)