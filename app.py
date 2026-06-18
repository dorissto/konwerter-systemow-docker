import os
from flask import Flask, render_template, request

app = Flask(__name__)

def validate_input(number_str, base):
    """Walidacja, czy znaki pasują do wybranego systemu."""
    digits = {
        2: "01",
        10: "0123456789",
        16: "0123456789abcdefABCDEF"
    }
    if not number_str:
        return False, "Pole nie może być puste."
    
    # Sprawdzenie niedozwolonych znaków
    valid_chars = digits.get(base, "")
    for char in number_str:
        if char not in valid_chars:
            return False, f"Znak '{char}' jest niedozwolony w systemie o podstawie {base}."
    
    # Zabezpieczenie przed zbyt dużymi liczbami (Overflow)
    if len(number_str) > 20:
        return False, "Liczba jest zbyt duża do przetworzenia."
        
    return True, None

@app.route('/')
def index():
    # Pobieranie danych z metody GET
    input_val = request.args.get('number', '').strip()
    from_base = request.args.get('from_base', type=int)
    to_base = request.args.get('to_base', type=int)
    
    result = None
    error = None
    tip = None

    # Logika procesowania żądania
    if input_val and from_base and to_base:
        is_valid, msg = validate_input(input_val, from_base)
        if is_valid:
            try:
                # Konwersja: str -> int (dziesiętny) -> docelowy str
                decimal_value = int(input_val, from_base)
                
                if to_base == 10:
                    result = str(decimal_value)
                elif to_base == 2:
                    result = bin(decimal_value)[2:]
                elif to_base == 16:
                    result = hex(decimal_value)[2:].upper()
                
                # Edukacyjny "Tip"
                if to_base == 2:
                    tip = "W systemie binarnym każda pozycja to kolejna potęga liczby 2 (1, 2, 4, 8, ...)."
                elif to_base == 16:
                    tip = "System szesnastkowy używa liter A-F dla wartości 10-15."
                    
            except ValueError:
                error = "Wystąpił nieoczekiwany błąd konwersji."
        else:
            error = msg

    return render_template('index.html', 
                           result=result, 
                           error=error, 
                           tip=tip,
                           old_val=input_val,
                           old_from=from_base,
                           old_to=to_base)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5001))
    app.run(host='0.0.0.0', port=port)
