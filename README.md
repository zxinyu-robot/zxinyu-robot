
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/brand/hero-dark.svg?v=202612070554">
  <img alt="Xinyu Zeng — Spatial Intelligence Representation AI · Human-Robot Collaborative Partnership" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/brand/hero-light.svg?v=202612070554" width="880">
</picture>

<p>
  <a href="https://huggingface.co/RobotPelicans"><img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-RobotPelicans-0d7f76?style=flat-square&labelColor=18181b&logo=huggingface&logoColor=white"></a>
  <a href="https://mp.weixin.qq.com/s/P-YrXc1eNrKBHbHvUd07pQ"><img alt="WeChat" src="https://img.shields.io/badge/WeChat-%E4%BD%9B%E7%A7%91%E6%80%9D%E6%83%B3%E5%BD%95-0d7f76?style=flat-square&labelColor=18181b&logo=wechat&logoColor=white"></a>
  <a href="https://zxinyu-robot.github.io/portfolio/"><img alt="Project index" src="https://img.shields.io/badge/%E9%A1%B9%E7%9B%AE%E7%B4%A2%E5%BC%95-index-0d7f76?style=flat-square&labelColor=18181b"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/year-dark.svg?v=202612070554">
  <img alt="Year progress" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/year-light.svg?v=202612070554" width="880">
</picture>


## 🧭 关于

- 🧭 **机器人算法工程师**，当前研究主线是**空间表征与计算优化**：从底层数据结构出发，研究空间信息如何被组织、估计、优化、检索与压缩，最终服务于机器人自主导航与具身智能决策。
- 🧱 **数据结构与空间离散化** —— C++ 容器、栅格、Voxel / Octree / Hash Map，以及地图分辨率与更新策略的取舍。
- 📐 **状态估计与空间优化** —— 概率统计、卡尔曼滤波、信息矩阵与观测融合；因子图、非线性最小二乘与稀疏后端优化。
- 🧩 **稀疏表征与增量建图** —— Voxel Hashing、稀疏索引、增量更新、空间查询与跨机同步，关注内存占用、插入与查询延迟。
- ⚡ **高效推理与模型压缩** —— VLA 的 KV Cache 与上下文压缩、INT8 / INT4 量化、TensorRT / RKNN 端侧推理，比较显存、P95 时延与吞吐。
- 🤝 **跨形态协同与社会治理** —— 旋翼、人形与四足统一到同一套状态 / 地图 / 指令契约（[swarm-adapter-foundation](https://github.com/zxinyu-robot/swarm-adapter-foundation)），研究权限边界与安全降级。
- 📫 欢迎围绕空间表征、建图与推理优化交流 —— 通过上方徽章联系我。

## 🔬 代表项目

<table>
<tr>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/autonomous-robot-task-navigation"><b>Autonomous Robot Task Navigation</b></a><br/>
  <sub>离线 / 弱网场景下的自主任务导航运行时：Super-LIO、全局引导、SCAN 局部规划、行为树编排与安全执行。</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/autonomous-robot-task-navigation"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/autonomous-robot-task-navigation?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/autonomous-robot-task-navigation/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/autonomous-robot-task-navigation?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/legged-navigation-runtime"><b>Legged Navigation Runtime</b></a><br/>
  <sub>足式机器人的容错定位与多楼层导航运行时，包含传感器污染下的定位自救与地形状态降级。</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/legged-navigation-runtime"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/legged-navigation-runtime?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/legged-navigation-runtime/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/legged-navigation-runtime?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
</tr>
<tr>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/spatial-map-foundation"><b>Spatial Map Foundation</b></a><br/>
  <sub>哈希瓦片地图底座与空间状态运行时：城市级坐标嵌入、版本化状态事务。</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/spatial-map-foundation"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/spatial-map-foundation?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/spatial-map-foundation/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/spatial-map-foundation?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/SlamDoctor-Runtime"><b>SlamDoctor Runtime</b></a><br/>
  <sub>证据驱动的 SLAM / 导航诊断 CLI：契约检查、故障图、假设排序与可复现报告。</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/SlamDoctor-Runtime"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/SlamDoctor-Runtime?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/SlamDoctor-Runtime/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/SlamDoctor-Runtime?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
</tr>
<tr>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/terrain-carry-rl"><b>Terrain-Carry-RL</b></a><br/>
  <sub>Go2 + Piper 全身强化学习脚手架：19 维动作接口、特权教师 / 部署学生蒸馏、扰动建模。</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/terrain-carry-rl"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/terrain-carry-rl?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/terrain-carry-rl/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/terrain-carry-rl?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/CleanRobot-Sim2Real-skill"><b>CleanRobot Sim2Real Skill</b></a><br/>
  <sub>仿真优先的复合清洁机器人操作技能学习与评测：抓取放置、擦拭与有界残差策略。</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/CleanRobot-Sim2Real-skill"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/CleanRobot-Sim2Real-skill?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/CleanRobot-Sim2Real-skill/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/CleanRobot-Sim2Real-skill?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
</tr>
</table>

## 🗂️ 项目地图

全部仓库按方向整理在 **[项目索引](https://zxinyu-robot.github.io/portfolio/)**（仓库清单见 [portfolio](https://github.com/zxinyu-robot/portfolio)）：导航与定位运行时、空间状态与地图、学习与策略、边缘与协同基础设施。
另有 [技术 Wiki](https://github.com/zxinyu-robot/zxinyu-robot/wiki) 记录工程价值观、项目关系与验证方法。

## 🛠️ 技术栈

**语言与框架**<br>
<img alt="C++" src="https://img.shields.io/badge/C%2B%2B-0d7f76?style=flat-square&labelColor=18181b&logo=cplusplus&logoColor=white"> <img alt="Python" src="https://img.shields.io/badge/Python-0d7f76?style=flat-square&labelColor=18181b&logo=python&logoColor=white"> <img alt="C" src="https://img.shields.io/badge/C-0d7f76?style=flat-square&labelColor=18181b&logo=c&logoColor=white"> <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-0d7f76?style=flat-square&labelColor=18181b&logo=pytorch&logoColor=white"> <img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-0d7f76?style=flat-square&labelColor=18181b&logo=opencv&logoColor=white"> <img alt="ROS" src="https://img.shields.io/badge/ROS-0d7f76?style=flat-square&labelColor=18181b&logo=ros&logoColor=white">

**空间表征与优化**<br>
<img alt="Eigen" src="https://img.shields.io/badge/Eigen-0d7f76?style=flat-square&labelColor=18181b"> <img alt="Ceres" src="https://img.shields.io/badge/Ceres-0d7f76?style=flat-square&labelColor=18181b"> <img alt="GTSAM" src="https://img.shields.io/badge/GTSAM-0d7f76?style=flat-square&labelColor=18181b"> <img alt="PCL" src="https://img.shields.io/badge/PCL-0d7f76?style=flat-square&labelColor=18181b"> <img alt="MuJoCo" src="https://img.shields.io/badge/MuJoCo-0d7f76?style=flat-square&labelColor=18181b">

**推理与部署**<br>
<img alt="CUDA" src="https://img.shields.io/badge/CUDA-0d7f76?style=flat-square&labelColor=18181b&logo=nvidia&logoColor=white"> <img alt="TensorRT" src="https://img.shields.io/badge/TensorRT-0d7f76?style=flat-square&labelColor=18181b"> <img alt="RKNN" src="https://img.shields.io/badge/RKNN-0d7f76?style=flat-square&labelColor=18181b"> <img alt="NumPy" src="https://img.shields.io/badge/NumPy-0d7f76?style=flat-square&labelColor=18181b&logo=numpy&logoColor=white"> <img alt="Transformers" src="https://img.shields.io/badge/Transformers-0d7f76?style=flat-square&labelColor=18181b&logo=huggingface&logoColor=white">

**工程工具**<br>
<img alt="CMake" src="https://img.shields.io/badge/CMake-0d7f76?style=flat-square&labelColor=18181b&logo=cmake&logoColor=white"> <img alt="Bash" src="https://img.shields.io/badge/Bash-0d7f76?style=flat-square&labelColor=18181b&logo=gnubash&logoColor=white"> <img alt="Docker" src="https://img.shields.io/badge/Docker-0d7f76?style=flat-square&labelColor=18181b&logo=docker&logoColor=white"> <img alt="Linux" src="https://img.shields.io/badge/Linux-0d7f76?style=flat-square&labelColor=18181b&logo=linux&logoColor=white"> <img alt="Git" src="https://img.shields.io/badge/Git-0d7f76?style=flat-square&labelColor=18181b&logo=git&logoColor=white"> <img alt="GitHub" src="https://img.shields.io/badge/GitHub-0d7f76?style=flat-square&labelColor=18181b&logo=github&logoColor=white">

## 📊 统计


<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/overview-dark.svg?v=202612070554">
  <img alt="GitHub overview" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/overview-light.svg?v=202612070554" width="808">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/languages-dark.svg?v=202612070554">
  <img alt="Repository languages" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/languages-light.svg?v=202612070554" width="808">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/output/snake-dark.svg">
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/output/snake.svg">
</picture>


---

<sub>⏰ 每 6 小时由 GitHub Actions 自动刷新统计 · <img alt="profile views" src="https://komarev.com/ghpvc/?username=zxinyu-robot&abbreviated=true&color=0d7f76&style=flat-square"></sub>
