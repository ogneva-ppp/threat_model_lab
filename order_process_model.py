from pytm import TM, Actor, Server, Datastore, Dataflow, Boundary

tm = TM('Online shop: order and payment')
tm.description = 'Threat model of the checkout process'
internet = Boundary('Internet')
dmz = Boundary('DMZ')
internal = Boundary('Internal network')
external = Boundary('External payment provider')
customer = Actor('Customer'); customer.inBoundary = internet
web = Server('Frontend'); web.inBoundary = dmz
api = Server('API gateway'); api.inBoundary = internal
orders = Server('Order service'); orders.inBoundary = internal
payment = Server('Payment gateway'); payment.inBoundary = external
db = Datastore('Order database'); db.inBoundary = internal
redis = Datastore('Redis sessions'); redis.inBoundary = internal
web.OS = 'Linux'
web.isHardened = False
db.isEncrypted = False
db.storesSensitiveData = True
redis.storesSensitiveData = True

def flow(source, target, name, protocol, encrypted=False):
    f = Dataflow(source, target, name)
    f.protocol = protocol
    f.isEncrypted = encrypted
    return f

flow(customer, web, 'Cart and checkout', 'HTTPS', True)
flow(web, api, 'Business request', 'HTTPS', True)
flow(api, orders, 'Create order', 'gRPC')
flow(orders, db, 'Read and write orders', 'SQL')
flow(orders, payment, 'Initiate payment', 'HTTPS', True)
flow(web, redis, 'Check session', 'Redis')
flow(payment, orders, 'Payment status', 'HTTPS', True)

if __name__ == '__main__':
    tm.process()
