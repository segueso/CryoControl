import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class CryoPyServer(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/send_data':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode())

            self.server.cryo_widget.handle_received_data(data['data'])

            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()

            response = {'message': 'Data received successfully'}
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()

#TODO: transfer to launcher, same as gui initialization
if __name__ == '__main__':
    from cryo.gui.cryowidget import CryoWidget  # Import CryoWidget class

    cryo_widget = CryoWidget()

    #TODO: choos appropriate port on localhost
    server_address = ('127.0.0.1', 8000)  # Change IP and port if needed
    httpd = HTTPServer(server_address, CryoPyServer)
    httpd.cryo_widget = cryo_widget  # Pass CryoWidget instance to the server

    print('CryoServer is running...')
    httpd.serve_forever()