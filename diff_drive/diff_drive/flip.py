"""
Controls the robot to flip continuously by moving forward fast then moving backwards abruptly.

Runs a timer at a fixed frequency. Each trigger checks the time and changes velocity
based on the times the robot spends going forward, backward, or waiting.

PUBLISHERS:
+ cmd_vel (geometry_msgs/msg/Twist) - the velocity command, only changes linear.x

"""

import sys

from geometry_msgs.msg import Twist
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class flip(Node):
    """Flips the robot."""

    def __init__(self):
        super().__init__('flip')
        # changing to 20.0 makes it jump :D
        self.velocity = 10.0
        # Time to go foward or backwards
        self.forward = 1.0
        self.back = 0.3

        frequency = 100.0
        self.seconds = 1.0 / frequency

        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.start = self.get_clock().now()
        self.create_timer(self.seconds, callback=self.timer_callback)

    def timer_callback(self):
        """
        Callbacks to timer, triggers by the amount of Hz set by frequency.

        Publishes to cmd_vel and controls the robot based on the time elapsed.
        """
        # Get the current time and then using modulus to account for it flipping forever
        current = self.get_clock().now() - self.start
        time = ((current).nanoseconds / 10**9) % (4 * self.forward + self.back)

        cmd = Twist()
        # Based on the time, change the velocity to go forward, backward, or wait
        if time < self.forward:
            cmd.linear.x = self.velocity
        elif time < self.forward + self.back:
            cmd.linear.x = self.velocity * -1.0
        else:
            cmd.linear.x = 0.0
        self.cmd_pub.publish(cmd)


def main(args=None):
    """Start the node."""
    try:
        with rclpy.init(args=args):
            node = flip()

            rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main(sys.argv)
