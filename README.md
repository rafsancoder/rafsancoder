<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img alt="Rafsan's Robotics Lab. Asikul Haque Rafsan: Robotics, Embedded Systems, AI and IoT. Building things that sense, think and move. A drafting grid fades into a sunlit forest floor, where a yellow industrial robot called R-01 waves and tends a small pink flower." src="assets/hero-dark.svg" width="100%">
</picture>

## Hi, I'm Rafsan

I study IoT engineering at Savonia University of Applied Sciences in Finland. Most of what I build sits where code meets hardware: a microcontroller reading a sensor, a small model running on the board itself, a robot that needs software before it can see or move.

I like work I can check on a real board or in a simulator, and I keep notes on what worked and what didn't. Most of my repositories are course projects, so their READMEs say what was tested and how.

## On the bench right now

- **Real-Time Systems:** FreeRTOS on the ESP32-S3. Tasks, queues, mutexes, semaphores and timers, ending in a four-player quiz buzzer.
- **Digital Signal Processing:** sampling, convolution, Z-transform, Fourier and FIR/IIR filters in MATLAB, plus image and audio analysis in Python.
- **Robot SAVO:** software for a campus service robot: a phone app for controlling it and an AprilTag detector for ROS 2.

## Featured projects

### AirDraw: gesture control on an ESP32-S3

- **Problem:** control a computer (YouTube playback and volume) with hand gestures, with no cloud service involved.
- **How:** an MPU6050 samples six motion axes over I²C at a nominal 50 Hz. An Edge Impulse INT8 model classifies the gesture on the ESP32-S3, and a Python program on Windows receives the label over USB serial and sends the matching keyboard command.
- **Tech:** C++ · ESP32-S3 · PlatformIO · Edge Impulse · Python
- **Status:** finished course project (Embedded Programming 2, built with Zohaib Salman). In our own hardware tests 64 of 80 gestures worked (80%). That was a team check, not a controlled benchmark.
- **Code:** [airdraw-gesture-control](https://github.com/rafsancoder/airdraw-gesture-control)

### Quiz Buzzer System: FreeRTOS final project

- **Problem:** with four teams pressing at once, decide fairly who pressed first, handle ties and timeouts, and keep score.
- **How:** four prioritised tasks, three queues (one used as a mailbox), software timers, a mutex and `vTaskDelayUntil`. The result appears on an SSD1306 OLED, LEDs and a buzzer.
- **Tech:** C++ · FreeRTOS · ESP32-S3 · Wokwi
- **Status:** finished course project, developed and tested in the Wokwi simulator. The repository also has labs 4–9.
- **Code:** [Real-Time-Systems / Final-Project](https://github.com/rafsancoder/Real-Time-Systems/tree/main/Final-Project)

<img src="assets/projects/quiz-buzzer-wokwi.jpg" alt="Wokwi simulation of the quiz buzzer: ESP32-S3 with four player buttons, LEDs, a buzzer and an OLED showing 'P2 FIRST!', with the serial log below" width="640">

### Robot SAVO software

- **Problem:** a service robot needs a friendly way for people to control it, and a way to recognise markers in the room.
- **How:** *RobotSavoCopilot* is a phone app with dashboard, map, chat, voice, robot and settings screens, plus configurable addresses for the robot's LLM and speech-to-text servers. *apriltag_detector_ros2* is a ROS 2 node that reads the Raspberry Pi camera stream and detects `tag36h11` AprilTags at about 15 Hz.
- **Tech:** TypeScript · Expo / React Native · Python · ROS 2 · OpenCV · pupil-apriltags
- **Status:** work in progress. Most app screens still use sample data, and the detector is a working prototype node.
- **Code:** [RobotSavoCopilot](https://github.com/rafsancoder/RobotSavoCopilot) · [apriltag_detector_ros2](https://github.com/rafsancoder/apriltag_detector_ros2)

### Digital Signal Processing coursework

- **Problem:** go past the theory: check every result against the maths and explain it.
- **How:** commented MATLAB scripts that test their own numbers, plus Python notebooks for a studded-tyre detector (classical image processing compared with YOLO) and dog-bark audio analysis.
- **Tech:** MATLAB · Python · Jupyter
- **Status:** in progress. Each assignment is marked *Tested* or *Pending* in the repository's tracker.
- **Code:** [Digital-Signal-Processing](https://github.com/rafsancoder/Digital-Signal-Processing) · [lecture-5-fourier-assignment](https://github.com/rafsancoder/lecture-5-fourier-assignment)

<img src="assets/projects/dsp-spectrograms.jpg" alt="Two spectrograms of the same dog bark: a 512-sample window with better time detail and a 2048-sample window with finer frequency bins" width="640">

## Workbench

| Area | Tools I have used in these projects |
|---|---|
| **Embedded** | C / C++ · ESP32-S3 · FreeRTOS · Arduino framework · PlatformIO · Wokwi · I²C sensors (MPU6050) · SSD1306 OLED |
| **Robotics & vision** | ROS 2 (`rclpy`) · OpenCV · AprilTags · Raspberry Pi camera streaming |
| **AI & signals** | Edge Impulse (on-device INT8) · YOLO · MATLAB · Python · Jupyter |
| **Apps & web** | Kotlin · Jetpack Compose · TypeScript · Expo / React Native · HTML · CSS · JavaScript |
| **Connectivity** | USB serial · Bluetooth RFCOMM sockets (Python) |
| **Everyday** | Git · GitHub · VS Code |

## Development activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/activity-light.svg">
  <img alt="Contribution grid for the last year drawn as an LED matrix, with total contributions, active days, longest streak and busiest day. A tiny yellow robot patrols the rail underneath." src="assets/activity-dark.svg" width="100%">
</picture>

<sub>Built from my public GitHub contribution calendar by a weekly GitHub Action in this repository. It counts the same things as the graph on my profile.</sub>

## What I'm learning next

- ROS 2 navigation and mapping, so Robot SAVO can find its own way
- Getting more out of TinyML on small boards: better data, smaller models, honest testing
- Signal processing for real sensor data, not just textbook signals
- Voice interfaces that run on the robot itself

## Contact

- **LinkedIn:** [Asikul Haque Rafsan](https://www.linkedin.com/in/asikul-haque-rafsan-98476b272/)
- **Email:** [asikul2382@gmail.com](mailto:asikul2382@gmail.com)
- **Portfolio:** [rafsancoder.github.io/my_portfolio-](https://rafsancoder.github.io/my_portfolio-/)

I'm happy to talk about embedded systems, robotics projects or course collaborations.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/footer-light.svg">
  <img alt="Footer: a small yellow robot parked beside a growing sprout on the forest floor." src="assets/footer-dark.svg" width="100%">
</picture>
