class Parser():
    list = ["outlook", "gmail"]
    def parse_email(email):
        if email.endswith("@outlook.com"):
            return "outlook"
        elif email.endswith("@gmail.com"):
            return "gmail"
        else:
            return "Email Provider Not Supported as of now"
