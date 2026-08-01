# AV Tracking Stack

ROS2/Gazebo project building toward a Nav2-based mobile-robot navigation
stack in a custom-built town environment, as part of closing job-search
gaps in navigation, production C++, and CI/CD for robotics/ADAS roles.

## Status: In Progress

### Completed
- Custom Gazebo world (`av_navigator/worlds/town.world`): 3x3 road grid
  (9 intersections), 6 buildings, 2 construction zones, static scenery
- Robot spawning + full working TF tree (fixed a subtle xacro template
  resolution bug that silently broke sensor frames)
- GPU-accelerated rendering configured (fixed a hybrid-graphics laptop
  defaulting to integrated GPU instead of dedicated NVIDIA GPU)
- Nav2 pipeline verified end-to-end on the custom town: SLAM mapping,
  localization, and goal-directed navigation all confirmed working

### In Progress
- Complete SLAM map of the full town (current maps are partial test runs)
- Dynamic pedestrian obstacles (timed crossing + occlusion-triggered)
- Quantified navigation benchmarks and demo video

## Packages
- `av_navigator/` — Nav2 navigation stack, custom Gazebo world
- `av_sensor_sim/` — early sensor simulation scaffold (paused)
