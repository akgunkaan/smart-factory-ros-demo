import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
import numpy as np

class NavigationNode(Node):
    """
    A simple navigation node that moves the robot towards a goal.
    Subscribes to:
        - /scan (sensor_msgs/LaserScan)
        - /odom (nav_msgs/Odometry)
    Publishes:
        - /cmd_vel (geometry_msgs/Twist)
    """
    def __init__(self):
        super().__init__('navigation_node')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        
        self.scan_subscription = self.create_subscription(
            LaserScan, 'scan', self.scan_callback, 10)
        self.odom_subscription = self.create_subscription(
            Odometry, 'odom', self.odom_callback, 10)
            
        self.timer = self.create_timer(0.1, self.move_robot)
        self.get_logger().info('Navigation Node has been started.')

    def scan_callback(self, msg):
        # Simple logic: if an obstacle is too close in front, stop.
        # For this demo, we assume the path is clear.
        # A real implementation would use VFH or DWA here.
        pass

    def odom_callback(self, msg):
        # Use odometry to track robot's position.
        # For this demo, we just log it.
        # A real implementation would use this for path following (e.g., Pure Pursuit).
        pos = msg.pose.pose.position
        # self.get_logger().info(f'Current Position: ({pos.x:.2f}, {pos.y:.2f})')
        pass

    def move_robot(self):
        # Simple "go-to-goal" behavior: move forward and turn slightly.
        # This simulates the output of a path planner.
        twist = Twist()
        twist.linear.x = 0.5  # Move forward
        twist.angular.z = 0.2 # Turn slightly
        self.publisher_.publish(twist)
        self.get_logger().info(f'Publishing cmd_vel: linear.x={twist.linear.x}, angular.z={twist.angular.z}')

def main(args=None):
    rclpy.init(args=args)
    node = NavigationNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()