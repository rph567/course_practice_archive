import rclpy
from rclpy.node import Node
from course_practice_interfaces.srv import Sum


class SumServer(Node):
    def __init__(self):
        super().__init__('sum_server')
        self.srv = self.create_service(Sum, '/course/sum', self.handle_sum)

    def handle_sum(self, request, response):
        response.result = request.a + request.b
        self.get_logger().info(
            f'{request.a} + {request.b} = {response.result}'
        )
        return response


def main(args=None):
    rclpy.init(args=args)
    node = SumServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()