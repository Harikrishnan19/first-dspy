"""Calculator tool for agents."""
import math


def calculator(expression: str) -> str:
    """Evaluate a mathematical expression.
    
    Use this tool to perform calculations. Supports basic arithmetic
    and common math functions.
    
    Args:
        expression: A math expression like "2 + 2", "15 * 0.15", "sqrt(16)"
        
    Returns:
        The result as a string, or an error message if invalid.
        
    Examples:
        calculator("2 + 2") → "4"
        calculator("100 * 0.15") → "15.0"
        calculator("sqrt(16)") → "4.0"
    """
    try:
        # Allow safe math functions
        allowed_names = {
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log,
            "log10": math.log10,
            "pow": pow,
            "abs": abs,
            "round": round,
            "pi": math.pi,
            "e": math.e,
        }
        
        # Evaluate the expression safely
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return str(result)
    except ZeroDivisionError:
        return "Error: Division by zero"
    except Exception as e:
        return f"Error: Could not evaluate '{expression}'. {str(e)}"

