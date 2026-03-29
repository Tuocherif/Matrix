# coding utf-8

# Run command python3 -m http.server --bind localhost --cgi 8098 or
# python3 -m http.server --bind localhost --cgi 8080

import http.server


# import socketserver

port = 8080
address = ("", port)  # host and port of cnx

server = http.server.HTTPServer  # Start server

# handler = http.server.SimpleHTTPRequestHandler # Manager of requests
handler = http.server.CGIHTTPRequestHandler  # Manager of requests with script interface CGI
handler.cgi_directories = ["/"]
# httpd = socketserver.TCPServer(address, handler)

httpd = server(address, handler)  # create server
print(f"Server launched on port {port}")

httpd.serve_forever()  # Start server

# CGI allows server to execute the program and not download it

