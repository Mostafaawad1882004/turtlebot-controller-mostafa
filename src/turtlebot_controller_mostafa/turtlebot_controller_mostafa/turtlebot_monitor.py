#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class TurtleBotMonitor(Node):
    def __init__(self):
        super().__init__('turtlebot_monitor')
        # Subscriber to listen to the same /cmd_vel topic
        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.listener_callback,
            10)
        self.get_logger().info('TurtleBot Monitor Node Has Been Started!')

    def listener_callback(self, msg):
        # Extract linear and angular velocities from the received message
        linear_x = msg.linear.x
        angular_z = msg.angular.z
        
        # Display telemetry values in a readable format
        print("\n--- [TurtleBot Telemetry] ---")
        print(f"  Linear Velocity (X)  : {linear_x} m/s")
        print(f"  Angular Velocity (Z) : {angular_z} rad/s")
        print("-" * 29)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleBotMonitor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('Stopping Monitor Node...')
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()