# coding utf-8
import cgi
import cgitb
# Debugging only on development
cgitb.enable()

print("Content-type: text/html; charset = utf-8\n")

html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>A web page with Python</title>
</head>
<body>
    <h1>Welcome !!</h1>
    <p>I am in Python with a HTML Web page</p>
    <form method="post" action="result.py">
        <p><input type="text" name="username">
        <input type="submit" name="Send"></p>
    </form>
</body>
</html>
"""
print(html)


