#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys
import select
import tty
import termios

# Save terminal settings to restore later
settings = termios.tcgetattr(sys.stdin)

class TurtleBotController(Node):
    def __init__(self):
        super().__init__('turtlebot_controller')
        # Publisher to publish Twist messages to /cmd_vel topic
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.get_logger().info('TurtleBot Controller Node Has Been Started!')
        self.print_menu()

    def print_menu(self):
        print("\n" + "="*40)
        print("  Control Your TurtleBot3!")
        print("="*40)
        print("  W : Move Forward")
        print("  S : Move Backward")
        print("  A : Turn Left")
        print("  D : Turn Right")
        print("  Q : Stop Robot & Exit")
        print("="*40)

    def get_key(self):
        # Read character directly from terminal without pressing Enter
        tty.setraw(sys.stdin.fileno())
        select.select([sys.stdin], [], [], 0.1)
        key = sys.stdin.read(1)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
        return key

    def run_control_loop(self):
        msg = Twist()
        while rclpy.ok():
            key = self.get_key()
            
            # Map keys to linear and angular velocities
            if key == 'w' or key == 'W':
                msg.linear.x = 0.2
                msg.angular.z = 0.0
                self.get_logger().info('Command: Moving Forward')
            elif key == 's' or key == 'S':
                msg.linear.x = -0.2
                msg.angular.z = 0.0
                self.get_logger().info('Command: Moving Backward')
            elif key == 'a' or key == 'A':
                msg.linear.x = 0.0
                msg.angular.z = 0.5
                self.get_logger().info('Command: Turning Left')
            elif key == 'd' or key == 'D':
                msg.linear.x = 0.0
                msg.angular.z = -0.5
                self.get_logger().info('Command: Turning Right')
            elif key == 'q' or key == 'Q':
                msg.linear.x = 0.0
                msg.angular.z = 0.0
                self.publisher_.publish(msg)
                self.get_logger().info('Exiting Control Loop...')
                break
            else:
                continue
            
            # Publish Twist message to /cmd_vel
            self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleBotController()
    try:
        node.run_control_loop()
    except Exception as e:
        print(e)
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()