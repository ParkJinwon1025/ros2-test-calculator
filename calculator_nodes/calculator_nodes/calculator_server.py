import rclpy
from rclpy.node import Node

import math
import time

from calculator_interfaces.srv import Calculator
from calculator_interfaces.msg import Data

class CalculatorServer(Node):
    def __init__(self):

        super().__init__('calculator_server')

        # 함수명은 상관 없음.
        # Calculate Server 생성
        self.add_service_server = self.create_service(
            Calculator, 'calculate', self.calculate)

        self.topic_subscriber = self.create_subscription(
            Data, '/calculator_data', self.topic_callback, 10)
        

    

        # Variables
        self.a=0.0
        self.b=0.0

        self.get_logger().info('Calculator Server started')

    # 함수명 상관 없음.
    # 매개변수 이름 상관없음.
    # 중요한 건 개수와 순서
    # Service 요청오면 실행되는 콜백함수 
    def calculate(self, request, response):
        a = request.a
        b = request.b
        op = request.operation

        if op == 'add':
            response.result = a+b
            response.success = True
            response.message = "Add Completed"
        
        elif op == 'subtract':
            response.result = a-b
            response.success = True
            response.message = "Subtract Completed"

        elif op == 'multiply':
            response.result = a*b
            response.success = True
            response.message = "Multiply Completed"

        elif op == 'divide':
            if b !=0:
                response.result=a/b
                response.success = True
                response.message = "Divide Completed"

            else:
                response.result=0
                response.success = False
                response.message = "Error: Division by zero"
        
        else:
            response.result=0.0
            response.success = False
            response.message = "Unknown operation"

        self.get_logger().info(f'Result: {response.result:.2f}m')
        return response
    
    def topic_callback(self, msg):
        if msg.sender != 'CalculatorServer':
            self.get_logger().info(
                f'[TOPIC] Received from {msg.sender}: a={msg.a:.2f}, b={msg.b:.2f}'
            )


def main(args=None):
    rclpy.init(args=args)
    calculator=CalculatorServer()
    rclpy.spin(calculator)
    calculator.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
