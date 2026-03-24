import os
import time
import requests
from datetime import datetime
from typing import Dict, List

class DecentralizedMonitoringNetwork:
    def __init__(self, nodes: List[str]):
        self.nodes = nodes
        self.node_reports: Dict[str, Dict] = {}

    def monitor_nodes(self):
        while True:
            for node in self.nodes:
                try:
                    response = requests.get(f'http://{node}/status')
                    node_status = response.json()
                    self.node_reports[node] = node_status
                except requests.exceptions.RequestException:
                    self.node_reports[node] = {'status': 'offline'}
            time.sleep(60)

    def generate_report(self):
        report = {}
        for node, status in self.node_reports.items():
            report[node] = status
        return report

    def save_report(self, report: Dict):
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = f'monitoring_report_{timestamp}.json'
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        print(f'Report saved to {filename}')

if __name__ == '__main__':
    nodes = ['node1.example.com', 'node2.example.com', 'node3.example.com']
    monitoring_network = DecentralizedMonitoringNetwork(nodes)
    monitoring_network.monitor_nodes()
    while True:
        report = monitoring_network.generate_report()
        monitoring_network.save_report(report)
        time.sleep(3600)  # Save report every hour
