<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/brand/hero-dark.svg?v=202612050447">
  <img alt="Xinyu Zeng — cross-form autonomous coordination, spatial intelligence, reliable autonomy" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/brand/hero-light.svg?v=202612050447" width="880">
</picture>

<p>
  <a href="mailto:zxiangsheng@outlook.com"><img alt="Email" src="https://img.shields.io/badge/Email-zxiangsheng%40outlook.com-0d7f76?style=flat-square&labelColor=18181b&logo=gmail&logoColor=white"></a>
  <a href="https://github.com/zxinyu-robot"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-zxinyu--robot-0d7f76?style=flat-square&labelColor=18181b&logo=github&logoColor=white"></a>
  <a href="https://huggingface.co/RobotPelicans"><img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-RobotPelicans-0d7f76?style=flat-square&labelColor=18181b&logo=huggingface&logoColor=white"></a>
  <a href="https://github.com/zxinyu-robot/portfolio"><img alt="Project index" src="https://img.shields.io/badge/Project%20index-repositories-0d7f76?style=flat-square&labelColor=18181b"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/year-dark.svg?v=202612050447">
  <img alt="Year progress" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/year-light.svg?v=202612050447" width="880">
</picture>

</div>

## 🧭 About

- 🧭 **Robot navigation algorithm and systems engineer.** My focus is turning localization, mapping and task execution into runtimes that stay explainable, degradable and reproducible in the real world.
- 🛰️ **Spatial state** is the recurring theme: embedding local SLAM increments into one coordinate frame and managing map state through versioned transactions, instead of letting every module keep its own local truth.
- ⚡ Hands-on with **edge deployment** on Jetson Orin NX and RK3588 — TensorRT / RKNN quantization and on-device inference profiling.
- 🧩 **Cross-form coordination** is where I want the work to go: unifying rotorcraft, humanoid and quadruped platforms under one set of state / map / directive contracts ([swarm-adapter-foundation](https://github.com/zxinyu-robot/swarm-adapter-foundation)), and studying permission boundaries and safe degradation across agents rather than stacking single-robot capabilities.
- 🧠 Currently extending into **multimodal model deployment and policy learning**: on-device multimodal integration, BC / DAgger, PPO with teacher–student distillation, and Sim2Sim evaluation.
- 📫 Happy to talk about robot runtimes, spatial state, failure recovery and reproducible validation — reach me through the badges above.

## 🔬 Featured Projects

<table>
<tr>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/autonomous-robot-task-navigation"><b>Autonomous Robot Task Navigation</b></a><br/>
  <sub>Task-navigation runtime for offline and weak-network scenes: Super-LIO, global guidance, SCAN local planning, behaviour-tree orchestration and safe execution.</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/autonomous-robot-task-navigation"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/autonomous-robot-task-navigation?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/autonomous-robot-task-navigation/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/autonomous-robot-task-navigation?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/legged-navigation-runtime"><b>Legged Navigation Runtime</b></a><br/>
  <sub>Fault-tolerant localization and multi-floor navigation runtime, including localization self-rescue under sensor contamination and terrain-state degradation.</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/legged-navigation-runtime"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/legged-navigation-runtime?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/legged-navigation-runtime/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/legged-navigation-runtime?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
</tr>
<tr>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/spatial-map-foundation"><b>Spatial Map Foundation</b></a><br/>
  <sub>Hash-tiled map foundation and spatial-state runtime: city-scale coordinate embedding with versioned state transactions.</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/spatial-map-foundation"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/spatial-map-foundation?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/spatial-map-foundation/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/spatial-map-foundation?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/SlamDoctor-Runtime"><b>SlamDoctor Runtime</b></a><br/>
  <sub>Evidence-driven SLAM and navigation diagnostics CLI: contract checks, fault graphs, ranked hypotheses and reproducible reports.</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/SlamDoctor-Runtime"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/SlamDoctor-Runtime?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/SlamDoctor-Runtime/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/SlamDoctor-Runtime?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
</tr>
<tr>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/terrain-carry-rl"><b>Terrain-Carry-RL</b></a><br/>
  <sub>Whole-body RL scaffold for Go2 + Piper: 19-dimensional action interface, privileged-teacher / deployable-student distillation, disturbance modelling.</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/terrain-carry-rl"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/terrain-carry-rl?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/terrain-carry-rl/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/terrain-carry-rl?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
<td width="50%">
  <a href="https://github.com/zxinyu-robot/CleanRobot-Sim2Real-skill"><b>CleanRobot Sim2Real Skill</b></a><br/>
  <sub>Simulation-first manipulation skill learning and evaluation: pick-place, wiping, and bounded residual policies.</sub><br/><br/>
  <a href="https://github.com/zxinyu-robot/CleanRobot-Sim2Real-skill"><img alt="top language" src="https://img.shields.io/github/languages/top/zxinyu-robot/CleanRobot-Sim2Real-skill?style=flat-square"></a>
  <a href="https://github.com/zxinyu-robot/CleanRobot-Sim2Real-skill/stargazers"><img alt="stars" src="https://img.shields.io/github/stars/zxinyu-robot/CleanRobot-Sim2Real-skill?style=flat-square&label=%E2%98%85&color=0d7f76"></a>
</td>
</tr>
</table>

## 🗂️ Project Map

All repositories are organised by direction in **[portfolio](https://github.com/zxinyu-robot/portfolio)**: navigation and localization runtimes, spatial state and mapping, learning and policies, edge and coordination infrastructure.
The [technical wiki](https://github.com/zxinyu-robot/zxinyu-robot/wiki) records engineering values, project relationships and validation methods.

## 🛠️ Tech Stack

<div align="center">

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=cpp,py,c,pytorch,opencv,ros&theme=dark">
    <img alt="Languages and frameworks" src="https://skillicons.dev/icons?i=cpp,py,c,pytorch,opencv,ros&theme=light">
  </picture>
</p>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=cmake,bash,docker,linux,git,github&theme=dark">
    <img alt="Tooling and platform" src="https://skillicons.dev/icons?i=cmake,bash,docker,linux,git,github&theme=light">
  </picture>
</p>

<sub>NumPy · pytest · Ruff · Hugging Face Transformers · MuJoCo · CycloneDDS</sub>

</div>

## 📊 Stats

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/overview-dark.svg?v=202612050447">
  <img alt="GitHub overview" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/overview-light.svg?v=202612050447" width="808">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/languages-dark.svg?v=202612050447">
  <img alt="Repository languages" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/main/assets/stats/languages-light.svg?v=202612050447" width="808">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/output/snake-dark.svg">
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/zxinyu-robot/zxinyu-robot/output/snake.svg">
</picture>

</div>

---

<div align="center">
<sub>⏰ Refreshed every 6 hours by GitHub Actions · <img alt="profile views" src="https://komarev.com/ghpvc/?username=zxinyu-robot&abbreviated=true&color=0d7f76&style=flat-square"></sub>
</div>
