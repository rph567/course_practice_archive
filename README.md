# 机器人操作系统课程实践工程

本仓库归档第 9、14、27 题的节点、服务接口、RRBot 模型、配置和启动文件，可在 ROS 2 Humble 环境中重新编译运行。

## 题目与文件对应

| 题目 | 实现 |
| --- | --- |
| 第 9 题：最小节点 | `course_practice_pkg/min_distance_node.py` 订阅 `/scan`，发布 `/course/min_distance`，通过参数 `min_valid_range` 调整过滤阈值。 |
| 第 14 题：自定义服务 | `course_practice_interfaces/srv/Sum.srv` 定义两个整数请求和一个整数响应；`sum_server.py` 提供 `/course/sum` 服务。 |
| 第 27 题：模型复制与加载 | `urdf/`、`rviz/` 保存 RRBot 资源；`launch/rrbot_local.launch.py` 从本功能包启动模型显示。 |

`course_practice_pkg` 是 `ament_python` 包，因此模型、RViz 配置和 launch 文件通过 `setup.py` 的 `data_files` 安装。服务接口放在 `ament_cmake` 包 `course_practice_interfaces` 中，由其 `CMakeLists.txt` 调用 `rosidl_generate_interfaces` 生成。

## 环境与依赖

- Ubuntu 22.04、ROS 2 Humble
- 构建与依赖工具：`colcon`、`rosdep`
- 接口包依赖：`ament_cmake`、`rosidl_default_generators`、`rosidl_default_runtime`
- 节点包依赖：`rclpy`、`std_msgs`、`sensor_msgs`、`course_practice_interfaces`
- 模型显示依赖：`xacro`、`robot_state_publisher`、`joint_state_publisher_gui`、`rviz2`、`launch`、`launch_ros`、`ament_index_python`

具体依赖声明见两个功能包的 `package.xml`。

## 在新工作空间编译

将仓库复制或克隆到装有上述环境的机器。在仓库根目录执行：

```bash
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

每打开一个新终端，都需要重新执行两条 `source` 命令。若要在当前容器中用全新工作空间验证，可先运行：

```bash
git clone /home/student/course_practice_archive /home/student/course_practice_repro
cd /home/student/course_practice_repro
```

然后在该目录执行上述依赖安装、编译和 `source` 命令。

## 第 9 题：最小距离节点

没有真实 `/scan` 发布者时，在一个终端持续模拟激光数据：

```bash
ros2 topic pub -r 1 /scan sensor_msgs/msg/LaserScan \
'{angle_min: -0.1, angle_max: 0.1, angle_increment: 0.1, range_min: 0.1, range_max: 10.0, ranges: [0.5, 1.2, 2.4]}'
```

在另一个终端启动节点，并用第三个终端查看输出：

```bash
ros2 run course_practice_pkg min_distance_node
```

```bash
ros2 topic echo /course/min_distance
```

初始最小有效距离应为 `0.5 m`。再运行：

```bash
ros2 param set /min_distance_node min_valid_range 1.0
```

`0.5 m` 被阈值过滤后，输出应变为 `1.2 m`。该节点计算的是**整圈扫描数据中的最小有效距离**，单位为米；没有有效距离时发布 `inf`。

## 第 14 题：自定义服务

编译并重新 `source install/setup.bash` 后，检查接口：

```bash
ros2 interface show course_practice_interfaces/srv/Sum
```

应看到请求字段 `int64 a`、`int64 b` 和响应字段 `int64 result`。在一个终端启动服务端：

```bash
ros2 run course_practice_pkg sum_server
```

在另一个终端按题目要求用命令行调用：

```bash
ros2 service call /course/sum course_practice_interfaces/srv/Sum "{a: 6, b: 7}"
```

响应中的 `result` 应为 `13`。仓库另提供可选客户端：

```bash
ros2 run course_practice_pkg sum_client 6 7
```

## 第 27 题：RRBot 模型显示

```bash
ros2 launch course_practice_pkg rrbot_local.launch.py
```

该 launch 启动 `robot_state_publisher`、`joint_state_publisher_gui` 和 RViz。预期在 RViz 中看到 RRBot 模型，并可通过关节状态界面调整姿态。

## 外部资源与提交记录

RRBot 的 Xacro、材质和 RViz 配置取自 [ros2_control_demos](https://github.com/ros-controls/ros2_control_demos) 的 `humble` 分支，上游提交短哈希为 `9f21994`。原项目采用 Apache-2.0 许可证；本仓库保留了 `src/course_practice_pkg/third_party/ros2_control_demos/LICENSE` 和 `SOURCE.txt`。

本仓库关键源码提交：`91916bc`，归档第 9、14、27 题的源代码、接口、模型、配置及启动文件。可用 `git log --oneline` 查看后续文档和验证提交。