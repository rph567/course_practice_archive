import math

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Float64


class MinDistanceNode(Node):
    def __init__(self):
        super().__init__('min_distance_node')

        self.declare_parameter('min_valid_range', 0.0)

        self.publisher = self.create_publisher(
            Float64, '/course/min_distance', 10)
        self.subscription = self.create_subscription(
            LaserScan, '/scan', self.on_scan, 10)

    def on_scan(self, scan):
        threshold = float(
            self.get_parameter('min_valid_range').value)
        lower = max(scan.range_min, threshold)

        valid = [
            distance for distance in scan.ranges
            if math.isfinite(distance)
            and lower <= distance <= scan.range_max
        ]

        result = Float64()
        result.data = min(valid) if valid else float('inf')
        self.publisher.publish(result)
        self.get_logger().info(
            f'最近距离: {result.data:.2f} m；过滤阈值: {threshold:.2f} m')


def main(args=None):
    rclpy.init(args=args)
    node = MinDistanceNode()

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