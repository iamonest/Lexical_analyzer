# -------------------------------
# LEXICAL ANALYZER USING DFA
# -------------------------------

KEYWORDS = {"int", "float", "if", "else", "while", "return", "for", "char", "void"}
OPERATORS = {"+", "-", "*", "/", "=", "<", ">", "!", "&", "|"}
SYMBOLS = {";", ",", "(", ")", "{", "}", "[", "]"}

MULTI_OPERATORS = {"==", "!=", ">=", "<=", "&&", "||", "++", "--", "+=", "-=", "*=", "/="}

# DFA STATES
STATE_START = 0
STATE_ID = 1
STATE_NUM = 2
STATE_FLOAT = 3
STATE_ERROR = -1


class LexicalAnalyzer:
    def __init__(self, source_code):
        self.code = source_code
        self.position = 0
        self.line = 1
        self.tokens = []
        self.errors = []
        self.symbol_table = {}
        self.keywords_found = {}
        self.operators_found = {}

    def peek(self):
        if self.position + 1 < len(self.code):
            return self.code[self.position + 1]
        return None

    def add_symbol(self, name):
        if name not in self.symbol_table:
            self.symbol_table[name] = {"line": self.line}

    def add_keyword(self, keyword):
        if keyword not in self.keywords_found:
            self.keywords_found[keyword] = 1
        else:
            self.keywords_found[keyword] += 1

    def add_operator(self, operator):
        if operator not in self.operators_found:
            self.operators_found[operator] = 1
        else:
            self.operators_found[operator] += 1

    def tokenize(self):
        while self.position < len(self.code):
            ch = self.code[self.position]

            # ---------------------------
            # HANDLE NEWLINE
            # ---------------------------
            if ch == "\n":
                self.line += 1
                self.position += 1
                continue

            # ---------------------------
            # SKIP WHITESPACE
            # ---------------------------
            if ch.isspace():
                self.position += 1
                continue

            # ---------------------------
            # COMMENTS
            # ---------------------------
            if ch == "/" and self.peek() == "/":
                while self.position < len(self.code) and self.code[self.position] != "\n":
                    self.position += 1
                continue

            if ch == "/" and self.peek() == "*":
                self.position += 2
                while self.position < len(self.code) - 1:
                    if self.code[self.position] == "*" and self.code[self.position + 1] == "/":
                        self.position += 2
                        break
                    if self.code[self.position] == "\n":
                        self.line += 1
                    self.position += 1
                continue

            # ---------------------------
            # IDENTIFIER / KEYWORD DFA
            # ---------------------------
            if ch.isalpha() or ch == "_":
                state = STATE_ID
                start = self.position

                while self.position < len(self.code):
                    ch = self.code[self.position]
                    if ch.isalnum() or ch == "_":
                        self.position += 1
                    else:
                        break

                lexeme = self.code[start:self.position]

                if lexeme in KEYWORDS:
                    self.tokens.append(("KEYWORD", lexeme, self.line))
                    self.add_keyword(lexeme)
                else:
                    self.tokens.append(("IDENTIFIER", lexeme, self.line))
                    self.add_symbol(lexeme)
                continue

            # ---------------------------
            # NUMBER DFA (INT + FLOAT)
            # ---------------------------
            if ch.isdigit():
                state = STATE_NUM
                start = self.position
                has_dot = False

                while self.position < len(self.code):
                    ch = self.code[self.position]
                    if ch.isdigit():
                        self.position += 1
                    elif ch == "." and not has_dot:
                        has_dot = True
                        state = STATE_FLOAT
                        self.position += 1
                    else:
                        break

                number = self.code[start:self.position]

                if number.count(".") > 1:
                    self.errors.append(f"Invalid number '{number}' at line {self.line}")
                else:
                    token_type = "FLOAT" if has_dot else "INTEGER"
                    self.tokens.append((token_type, number, self.line))
                continue

            # ---------------------------
            # MULTI-CHAR OPERATORS
            # ---------------------------
            two_char = ch + (self.peek() if self.peek() else "")
            if two_char in MULTI_OPERATORS:
                self.tokens.append(("OPERATOR", two_char, self.line))
                self.add_operator(two_char)
                self.position += 2
                continue

            # ---------------------------
            # SINGLE OPERATORS
            # ---------------------------
            if ch in OPERATORS:
                self.tokens.append(("OPERATOR", ch, self.line))
                self.add_operator(ch)
                self.position += 1
                continue

            # ---------------------------
            # SYMBOLS
            # ---------------------------
            if ch in SYMBOLS:
                self.tokens.append(("SYMBOL", ch, self.line))
                self.position += 1
                continue

            # ---------------------------
            # STRING LITERALS
            # ---------------------------
            if ch == '"':
                start = self.position
                self.position += 1
                while self.position < len(self.code) and self.code[self.position] != '"':
                    if self.code[self.position] == "\n":
                        self.line += 1
                    self.position += 1
                
                if self.position >= len(self.code):
                    self.errors.append(f"Unterminated string literal at line {self.line}")
                else:
                    string_literal = self.code[start:self.position+1]
                    self.tokens.append(("STRING", string_literal, self.line))
                    self.position += 1
                continue

            # ---------------------------
            # CHARACTER LITERALS
            # ---------------------------
            if ch == "'":
                if self.peek() and self.position + 2 < len(self.code) and self.code[self.position + 2] == "'":
                    char_literal = self.code[self.position:self.position+3]
                    self.tokens.append(("CHAR", char_literal, self.line))
                    self.position += 3
                else:
                    self.errors.append(f"Invalid character literal at line {self.line}")
                    self.position += 1
                continue

            # ---------------------------
            # ERROR HANDLING
            # ---------------------------
            self.errors.append(f"Invalid character '{ch}' at line {self.line}")
            self.position += 1  # Recovery

    def display(self):
        print("\n" + "="*50)
        print("LEXICAL ANALYSIS RESULTS")
        print("="*50)
        
        print("\nTOKENS:")
        print("-" * 30)
        for token in self.tokens:
            print(f"Line {token[2]}: {token[0]:<12} -> {token[1]}")

        print("\nSYMBOL TABLE:")
        print("-" * 30)
        if self.symbol_table:
            for name, attr in self.symbol_table.items():
                print(f"{name:15} -> First used at line {attr['line']}")
        else:
            print("No identifiers found")

        print("\nKEYWORDS FOUND:")
        print("-" * 30)
        if self.keywords_found:
            for keyword, count in self.keywords_found.items():
                print(f"{keyword:15} -> {count} times")
        else:
            print("No keywords found")

        print("\nOPERATORS FOUND:")
        print("-" * 30)
        if self.operators_found:
            for operator, count in self.operators_found.items():
                print(f"{operator:15} -> {count} times")
        else:
            print("No operators found")

        print("\nERRORS:")
        print("-" * 30)
        if self.errors:
            for error in self.errors:
                print(error)
        else:
            print("No errors found")

        print(f"\nSummary: {len(self.tokens)} tokens, {len(self.symbol_table)} identifiers, {len(self.errors)} errors")


# -------------------------------
# DRIVER CODE
# -------------------------------
if __name__ == "__main__":
    print("LEXICAL ANALYZER")
    print("=" * 50)
    print("Enter your source code (type 'END' on a new line to finish):\n")
    
    lines = []
    while True:
        try:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        except EOFError:
            break
    
    source_code = "\n".join(lines)
    
    if not source_code.strip():
        print("No input provided. Exiting.")
    else:
        lexer = LexicalAnalyzer(source_code)
        lexer.tokenize()
        lexer.display()
