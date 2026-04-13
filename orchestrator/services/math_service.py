def solve(expression):
    try:
        return str(eval(expression, {"__builtins__": None}, {}))
    except:
        return "Math error"