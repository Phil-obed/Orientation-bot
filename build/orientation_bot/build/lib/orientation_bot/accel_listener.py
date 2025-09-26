#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
import json
from geometry_msgs.msg import Twist

ACCEL_FILE = "/data/data/com.termux/files/home/accel.json"

class AccelNode(Node):
    def __init__(self):
        super().__init__('accel_node')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.timer = self.create_timer(0.2, self.publish_cmd)  # 5 Hz

    def publish_cmd(self):
        try:
            with open(ACCEL_FILE, 'r') as f:
                data = json.load(f)
            accel = data["Accelerometer"]
            x = accel["x"]
            y = accel["y"]

            # Map phone tilt → robot velocity
            msg = Twist()
            msg.linear.x = x      # forward/back
            msg.angular.z = y     # turn left/right
            self.publisher_.publish(msg)

            self.get_logger().info(f"Accel x={x:.2f}, y={y:.2f} → vel")
        except Exception as e:
            self.get_logger().warn(f"Failed reading accel.json: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = AccelNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
