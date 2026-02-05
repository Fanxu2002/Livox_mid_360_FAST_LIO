#!/usr/bin/env python3
import struct
import rclpy
from rclpy.node import Node

from livox_ros_driver2.msg import CustomMsg
from sensor_msgs.msg import PointCloud2, PointField
from std_msgs.msg import Header


class LivoxCustomToPC2(Node):
    def __init__(self):
        super().__init__('livox_custom_to_pc2')

        self.declare_parameter('in_topic', '/livox/lidar')
        self.declare_parameter('out_topic', '/cloud_pcd')
        self.declare_parameter('frame_id', 'livox_frame')

        in_topic = self.get_parameter('in_topic').get_parameter_value().string_value
        out_topic = self.get_parameter('out_topic').get_parameter_value().string_value
        self.frame_id = self.get_parameter('frame_id').get_parameter_value().string_value

        self.pub = self.create_publisher(PointCloud2, out_topic, 10)
        self.sub = self.create_subscription(CustomMsg, in_topic, self.cb, 10)

        self.get_logger().info(f"Sub: {in_topic} (CustomMsg) -> Pub: {out_topic} (PointCloud2), frame_id={self.frame_id}")

        # Define PointCloud2 fields: x y z intensity (float32)
        self.fields = [
            PointField(name='x', offset=0,  datatype=PointField.FLOAT32, count=1),
            PointField(name='y', offset=4,  datatype=PointField.FLOAT32, count=1),
            PointField(name='z', offset=8,  datatype=PointField.FLOAT32, count=1),
            PointField(name='intensity', offset=12, datatype=PointField.FLOAT32, count=1),
        ]
        self.point_step = 16  # 4 floats

    def cb(self, msg: CustomMsg):
        # Build binary buffer for PointCloud2
        # intensity from reflectivity (uint8) -> float32
        buf = bytearray(msg.point_num * self.point_step)
        o = 0
        for p in msg.points:
            struct.pack_into('<ffff', buf, o, float(p.x), float(p.y), float(p.z), float(p.reflectivity))
            o += self.point_step

        pc2 = PointCloud2()
        pc2.header = Header()
        pc2.header.stamp = msg.header.stamp
        pc2.header.frame_id = self.frame_id if self.frame_id else msg.header.frame_id

        pc2.height = 1
        pc2.width = int(msg.point_num)
        pc2.fields = self.fields
        pc2.is_bigendian = False
        pc2.point_step = self.point_step
        pc2.row_step = pc2.point_step * pc2.width
        pc2.is_dense = True
        pc2.data = bytes(buf)

        self.pub.publish(pc2)


def main():
    rclpy.init()
    node = LivoxCustomToPC2()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

