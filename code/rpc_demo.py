"""Exercise the registry RPC interface on an ephemeral localhost port."""
import socketserver
import threading
from common import rpc
from registry import handle_client

class Handler(socketserver.BaseRequestHandler):
    def handle(self):
        print('[server] dispatch registry.handle_client')
        handle_client(self.request, self.client_address)

class RegistryStub:
    def __init__(self, address):
        self.address = address

    def call(self, cmd, **params):
        packet = dict(cmd=cmd, **params)
        print('[stub] ->', packet)
        response = rpc(*self.address, packet)
        print('[stub] <-', response)
        return response

    def resolve(self, name):
        return self.call('RESOLVE', name=name)

def demo():
    with socketserver.TCPServer(('127.0.0.1',0), Handler) as server:
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            stub = RegistryStub(server.server_address)
            assert stub.resolve('node-A')['ok'] is False
            for port in (5101,5201):
                assert stub.call('REGISTER',node_id=0,name='node-A',host='127.0.0.1',port=port)['ok']
                assert stub.resolve('node-A')['node']['port']==port
            print('[PASS] unknown name, registration, lookup and address update')
        finally:
            server.shutdown()
            t.join()

if __name__=='__main__':
    demo()
