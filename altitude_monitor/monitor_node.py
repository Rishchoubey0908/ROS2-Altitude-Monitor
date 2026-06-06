import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class AltitudeMonitor(Node):

    def __init__(self):
        super().__init__('altitude_monitor')

        self.subscription = self.create_subscription(
            Float32,
            '/altitude',
            self.altitude_callback,
            10
        )

    def altitude_callback(self, msg):

        altitude = msg.data

        if altitude > 10:
            self.get_logger().info(
                f'WARNING! High Altitude = {altitude} m'
            )

        else:
            self.get_logger().info(
                f'SAFE Altitude = {altitude} m'
            )


def main(args=None):

    rclpy.init(args=args)

    node = AltitudeMonitor()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
