import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from std_msgs.msg import Float32MultiArray
from turtlesim.srv import TeleportAbsolute
from distance_msg.srv import ConfigRespawnPose

class CollisionService(Node):
    def __init__(self):
        super().__init__('collision_mng_service')

        self.border = 11.088889122009277
        self.limit = 1
        self.start_pos_x = 5.5
        self.start_pos_y = 5.5

        self.srv = self.create_service(ConfigRespawnPose, 'config_respawn_pose', self.config_respawn_callback)

        self.cli = self.create_client(TeleportAbsolute, 'turtle1/teleport_absolute')
        self.distance_min = self.create_subscription(Float32MultiArray, '/distance_minimale', self.distance_min_callback, 10)
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        

    def config_respawn_callback(self,request,response):
        self.start_pos_x = request.x
        self.start_pos_y = request.y
        self.limit = request.seuil

    def distance_min_callback(self,msg):
        dist_x = msg.data[0]
        dist_y = msg.data[0]
        self.get_logger().info(f"x: {dist_x} y: {dist_y}")
        limit = self.border - self.limit
        if dist_x > limit or dist_x < self.limit or dist_y > limit or dist_y < self.limit:
            self.get_logger().info(f"x: {dist_x} y: {dist_y}")
            self.teleport()
        
    def teleport(self):
        req = TeleportAbsolute.Request()
        req.x = self.start_pos_x
        req.y = self.start_pos_y
        future = self.cli.call_async(req)
        future.add_done_callback(self._surveillance_response_callback)

    def _surveillance_response_callback(self, future):
        self.get_logger().info(f"turtel set back to position x:f{self.start_pos_x} y:{self.start_pos_y}")

def main(args=None):
    rclpy.init(args=args)
    collision_mng_service = CollisionService()
    try:
        rclpy.spin(collision_mng_service)
    except KeyboardInterrupt:
        pass

if __name__ == '__main__':
    main()