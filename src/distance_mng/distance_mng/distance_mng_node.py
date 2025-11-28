import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from std_msgs.msg import Float32MultiArray

class DistanceMngNode(Node):
    def __init__(self):
        super().__init__('distance_mng_node')

        self.x = 5.5
        self.y = 5.5
        self.border = 11.088889122009277

        self.pose = self.create_subscription(Pose, '/turtle1/pose', self.callback_pose, 10)
        
        self.distance = self.create_publisher(Float32MultiArray, '/distance_minimale', 10)
        self.timer = self.create_timer(0.5, self.distance_min)

    def callback_pose(self,msg):
        self.x = msg.x
        self.y = msg.y
    
    def distance_min(self):
        dist_min = Float32MultiArray()
        border_x = self.border - self.x
        border_y = self.border - self.y
        dist_min.data = [border_x,border_y]
        self.distance.publish(dist_min)


def main(args=None):
    rclpy.init(args=args)
    distance_mng_node = DistanceMngNode()
    rclpy.spin(distance_mng_node)

if __name__ == '__main__':
    main()