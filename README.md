# Smart Factory ROS2 Demo

The project features a ROS2 application where a mobile robot performs a basic target navigation task using simulated sensor data. The entire system is containerized with Docker and designed to be orchestrated with Kubernetes.

## Project Architecture

- **Robot Simulation**: A ROS2 node named `mock_sensor_node` simulates and publishes Lidar and Odometry data. This eliminates the need for a complex simulator like Gazebo for this basic demonstration.
- **Navigation and Control**: A ROS2 node named `navigation_node` subscribes to sensor data and sends motion commands (`Twist`) to the robot using a simple "go-to-goal" algorithm.
- **Containerization**: The `docker-compose.yml` file allows for easy setup and execution of the ROS2 environment and nodes for local development.
- **Orchestration**: The files in the `k8s/` directory demonstrate how this application can be deployed on a Kubernetes cluster.

## Technologies Used

- **Robotics**: ROS2 (Humble)
- **Programming Language**: Python
- **Containerization**: Docker, Docker Compose
- **Orchestration**: Kubernetes
- **CI/CD**: GitHub Actions
