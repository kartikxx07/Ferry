import parser
class Router():
    def route_email(email):
        email_provider = parser.Parser.parse_email(email)
        if email_provider == "outlook":
            return "Routing to Outlook Email Assistant"
            # add authentication logic method call here
        elif email_provider == "gmail":
            return "Routing to Gmail Email Assistant"
            # add gmail authentication logic method call here
        else:
            return "Email Provider Not Supported as of now"