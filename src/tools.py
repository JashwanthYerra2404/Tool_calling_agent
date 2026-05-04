tools = [
    {
        "type": "function",
        "function": 
        {
            "name": "get_time",
            "description": "Get current time",
        } 
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Perform a calculation",
            "parameters": {
                "type": "object",
                "properties": {
                    "variable_a": {
                        "type": "number",
                        "description": "number a"
                    },
                    "variable_b": {
                        "type": "number",
                        "description": "number b"
                    },
                    "operation": {
                        "type": "string",
                        "enum": ["+", "-", "*", "/"]
                    }
                },
                "required": ["variable_a", "operation", "variable_b"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_joke",
            "description": "Fetches a random joke",
            # "parameters": {
            #     "type": "object",
            #     "properties": {}  # empty — no inputs needed
            # }
        }
    }
]