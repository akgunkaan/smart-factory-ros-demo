import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Pose, Twist, Point, Quaternion
import numpy as np

class MockSensorNode(Node):
    """
    Simulates sensor data for a mobile robot.
    Publishes:
        - /scan (sensor_msgs/LaserScan): Mock LIDAR data.
        - /odom (nav_msgs/Odometry): Mock odometry data.
    """
    def __init__(self):
        super().__init__('mock_sensor_node')
        self.scan_publisher = self.create_publisher(LaserScan, 'scan', 10)
        self.odom_publisher = self.create_publisher(Odometry, 'odom', 10)
        
        self.timer = self.create_timer(0.1, self.publish_data) # 10 Hz
        self.get_logger().info('Mock Sensor Node has been started.')

    def publish_data(self):
        current_time = self.get_clock().now().to_msg()

        # --- Publish Mock LaserScan data ---
        scan = LaserScan()
        scan.header.stamp = current_time
        scan.header.frame_id = 'laser_frame'
        scan.angle_min = -2.356  # -135 degrees
        scan.angle_max = 2.356   # +135 degrees
        scan.angle_increment = 0.01745  # 1 degree
        scan.range_min = 0.1
        scan.range_max = 10.0
        # Simulate a clear path ahead
        num_readings = int((scan.angle_max - scan.angle_min) / scan.angle_increment)
        scan.ranges = [5.0] * num_readings
        self.scan_publisher.publish(scan)

        # --- Publish Mock Odometry data ---
        odom = Odometry()
        odom.header.stamp = current_time
        odom.header.frame_id = 'odom'
        odom.child_frame_id = 'base_link'
        # For simplicity, assume the robot is at the origin
        odom.pose.pose = Pose(position=Point(x=0.0, y=0.0, z=0.0), 
                              orientation=Quaternion(x=0.0, y=0.0, z=0.0, w=1.0))
        # Assume no initial velocity
        odom.twist.twist = Twist()
        self.odom_publisher.publish(odom)

def main(args=None):
    rclpy.init(args=args)
    node = MockSensorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()