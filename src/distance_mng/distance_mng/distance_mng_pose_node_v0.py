import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose

class DistancePose(Node):
    def __init__(self):
        super().__init__('distance_mng_pose_node_v0')

        self.pose = self.create_subscription(Pose, '/turtle1/pose', self.callback_pose, 10)

    def callback_pose(self,msg):
        self.get_logger().info(f"position:\nx = {msg.x}\ny = {msg.y}")

def main(args=None):
    rclpy.init(args=args)
    distance_mng_pose_node_v0 = DistancePose()
    rclpy.spin(distance_mng_pose_node_v0)

if __name__ == '__main__':
    main()