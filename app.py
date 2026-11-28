def analyze_text(msg: str) -> str:
    total = alpha = digit = outros = 0
    for c in msg:
        total += 1
        if c.isalpha():
            alpha += 1
        elif c.isdigit():
            digit += 1
        else:
            outros += 1

    return f"OK total={total} letras={alpha} numeros={digit} outros={outros}"
