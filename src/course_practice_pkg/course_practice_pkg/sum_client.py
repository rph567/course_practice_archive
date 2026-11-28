import sys

import rclpy
from rclpy.node import Node
from course_practice_interfaces.srv import Sum


class SumClient(Node):
    def __init__(self):
        super().__init__('sum_client')
        self.client = self.create_client(Sum, '/course/sum')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('等待 /course/sum 服务...')

    def send_request(self, a, b):
        request = Sum.Request()
        request.a = a
        request.b = b
        return self.client.call_async(request)


def main(args=None):
    if len(sys.argv) != 3:
        print('用法：ros2 run course_practice_pkg sum_client <a> <b>')
        return

    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])
    except ValueError:
        print('a 和 b 必须是整数')
        return

    rclpy.init(args=args)
    node = SumClient()
    try:
        future = node.send_request(a, b)
        rclpy.spin_until_future_complete(node, future)
        if future.result() is not None:
            node.get_logger().info(
                f'{a} + {b} = {future.result().result}'
            )
        else:
            node.get_logger().error(f'调用失败：{future.exception()}')
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()