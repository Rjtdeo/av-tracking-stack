#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/point_stamped.hpp"

using namespace std::chrono_literals;

class FakeSensorNode : public rclcpp::Node
{
public:
    FakeSensorNode() : Node("fake_sensor_node"), x_(0.0), y_(0.0)
    {
        publisher_ = this->create_publisher<geometry_msgs::msg::PointStamped>("fake_sensor_data", 10);
        timer_ = this->create_wall_timer(1s, std::bind(&FakeSensorNode::publishDetection, this));
    }

private:
    void publishDetection()
    {
        auto message = geometry_msgs::msg::PointStamped();
        message.header.stamp = this->get_clock()->now();
        message.header.frame_id = "map";

        x_ += 0.5; // Simulate movement in x direction
        y_ += 0.2; // Simulate movement in y direction

        message.point.x = x_;
        message.point.y = y_;
        message.point.z = 0.0; // Assuming 2D plane for simplicity
        publisher_->publish(message);
    }

    rclcpp::Publisher<geometry_msgs::msg::PointStamped>::SharedPtr publisher_;
    rclcpp::TimerBase::SharedPtr timer_;
    double x_, y_;
    }; 

    int main(int argc, char *argv[])
    {
        rclcpp::init(argc, argv);
        rclcpp::spin(std::make_shared<FakeSensorNode>());
        rclcpp::shutdown();
        return 0;
    }