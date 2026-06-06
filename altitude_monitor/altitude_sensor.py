import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random


class AltitudeSensor(Node):

    def __init__(self):
        super().__init__('altitude_sensor')

        self.publisher_ = self.create_publisher(
            Float32,
            '/altitude',
            10
        )

        self.timer = self.create_timer(
            1.0,
            self.publish_altitude
        )

    def publish_altitude(self):

        msg = Float32()

        msg.data = float(random.randint(0, 15))

        self.publisher_.publish(msg)

        self.get_logger().info(
            f'Altitude = {msg.data} m'
        )


def main(args=None):

    rclpy.init(args=args)

    node = AltitudeSensor()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()

