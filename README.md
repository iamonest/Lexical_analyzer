# Lexical_analyzer
# Lexical Analyzer

A Python-based lexical analyzer that tokenizes source code using Deterministic Finite Automaton (DFA) principles. This tool processes programming code and breaks it down into tokens while identifying keywords, identifiers, operators, symbols, and various literals.

## Features

- **Token Recognition**: Identifies keywords, identifiers, integers, floats, operators, and symbols
- **Error Detection**: Detects and reports invalid characters and malformed tokens
- **Symbol Table**: Maintains a table of all identifiers with their first occurrence line numbers
- **Comment Handling**: Properly skips both single-line (`//`) and multi-line (`/* */`) comments
- **Comprehensive Analysis**: Provides statistics on keywords and operators found in the code
- **User-Friendly Interface**: Interactive input system with clear, formatted output

## Supported Token Types

- **Keywords**: `int`, `float`, `if`, `else`, `while`, `return`, `for`, `char`, `void`
- **Operators**: 
  - Single: `+`, `-`, `*`, `/`, `=`, `<`, `>`, `!`, `&`, `|`
  - Multi-character: `==`, `!=`, `>=`, `<=`, `&&`, `||`, `++`, `--`, `+=`, `-=`, `*=`, `/=`
- **Symbols**: `;`, `,`, `(`, `)`, `{`, `}`, `[`, `]`
- **Literals**: Integers, floats, strings (in double quotes), characters (in single quotes)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/lexical-analyzer.git
cd lexical-analyzer
```

2. Ensure you have Python 3.6 or higher installed on your system.

## Usage

1. Run the analyzer:
```bash
python lexical_analyzer.py
```

2. Enter your source code when prompted. Type `END` on a new line to finish input.

3. The analyzer will process your code and display:
   - All tokens with their types and line numbers
   - Symbol table with identifiers
   - Statistics on keywords and operators found
   - Any errors detected

## Example Input

```c
int main() {
    float x = 3.14;
    int y = 10;
    if (x > y) {
        printf("x is greater");
    }
    return 0;
}
END
```

## Example Output

```
==================================================
LEXICAL ANALYSIS RESULTS
==================================================

TOKENS:
------------------------------
Line 1: KEYWORD       -> int
Line 1: IDENTIFIER    -> main
Line 1: SYMBOL        -> (
Line 1: SYMBOL        -> )
Line 1: SYMBOL        -> {
Line 2: KEYWORD       -> float
Line 2: IDENTIFIER    -> x
Line 2: OPERATOR      -> =
Line 2: FLOAT         -> 3.14
Line 2: SYMBOL        -> ;
Line 3: KEYWORD       -> int
Line 3: IDENTIFIER    -> y
Line 3: OPERATOR      -> =
Line 3: INTEGER       -> 10
Line 3: SYMBOL        -> ;
Line 4: KEYWORD       -> if
Line 4: SYMBOL        -> (
Line 4: IDENTIFIER    -> x
Line 4: OPERATOR      -> >
Line 4: IDENTIFIER    -> y
Line 4: SYMBOL        -> )
Line 4: SYMBOL        -> {
Line 5: IDENTIFIER    -> printf
Line 5: SYMBOL        -> (
Line 5: STRING        -> "x is greater"
Line 5: SYMBOL        -> )
Line 5: SYMBOL        -> ;
Line 6: SYMBOL        -> }
Line 7: KEYWORD       -> return
Line 7: INTEGER       -> 0
Line 7: SYMBOL        -> ;
Line 8: SYMBOL        -> }

SYMBOL TABLE:
------------------------------
main            -> First used at line 1
x               -> First used at line 2
y               -> First used at line 3
printf          -> First used at line 5

KEYWORDS FOUND:
------------------------------
int             -> 2 times
float           -> 1 times
if              -> 1 times
return          -> 1 times

OPERATORS FOUND:
------------------------------
=               -> 2 times
>               -> 1 times

ERRORS:
------------------------------
No errors found

Summary: 29 tokens, 4 identifiers, 0 errors
```

## Implementation Details

The lexical analyzer is implemented using Deterministic Finite Automaton (DFA) principles with the following states:
- `STATE_START`: Initial state
- `STATE_ID`: Identifier recognition state
- `STATE_NUM`: Integer number recognition state
- `STATE_FLOAT`: Floating-point number recognition state
- `STATE_ERROR`: Error state for invalid tokens

The analyzer processes input character by character, transitioning between states based on the current character and the defined grammar rules.

## Limitations

- Does not support all C/C++ syntax elements (e.g., preprocessor directives, templates)
- Limited error recovery mechanism
- No support for hexadecimal or octal number literals
- Unicode characters in identifiers are not supported

