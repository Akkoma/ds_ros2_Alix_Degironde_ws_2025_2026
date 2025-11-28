import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

class SafeController(Node):
    def __init__(self):
        super().__init__('safe_controller')
        self.pose = self.create_subscription(Pose, '', self.callback_pose, 10)
        self.distance_min = self.create_subscription(Float32MultiArray, '/distance_minimale', self.distance_min_callback, 10)
        self.distance = self.create_publisher(Twist, '/turle1/cmd_vel', 10)


def main(args=None):
    rclpy.init(args=args)
    safe_controller = SafeController()
    rclpy.spin(safe_controller)

if __name__ == '__main__':
    main()