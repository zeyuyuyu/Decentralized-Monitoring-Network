import time
import hashlib
import json
from collections import OrderedDict

class BlockchainMonitor:
    def __init__(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = {
            'index': 0,
            'timestamp': time.time(),
            'data': 'Genesis Block',
            'previous_hash': '0'
        }
        self.chain.append(genesis_block)

    def add_new_block(self, data):
        previous_block = self.chain[-1]
        new_block = {
            'index': len(self.chain),
            'timestamp': time.time(),
            'data': data,
            'previous_hash': self.calculate_hash(previous_block)
        }
        self.chain.append(new_block)

    def calculate_hash(self, block):
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            if current_block['previous_hash'] != self.calculate_hash(previous_block):
                return False

        return True

    def get_chain(self):
        return self.chain

if __name__ == '__main__':
    blockchain_monitor = BlockchainMonitor()

    # Add some monitoring data
    blockchain_monitor.add_new_block({'service': 'web-api', 'status': 'healthy', 'metrics': {'cpu': 50, 'memory': 70}})
    blockchain_monitor.add_new_block({'service': 'database', 'status': 'degraded', 'metrics': {'cpu': 80, 'memory': 90}})
    blockchain_monitor.add_new_block({'service': 'message-queue', 'status': 'healthy', 'metrics': {'cpu': 30, 'memory': 40}})

    # Validate the blockchain
    if blockchain_monitor.is_chain_valid():
        print('Blockchain is valid')
    else:
        print('Blockchain is not valid')

    # Print the blockchain
    print(json.dumps(blockchain_monitor.get_chain(), indent=2))