<h1 align="center">About me</h1>

<p align="center"><b>Embedded Linux Software Engineer · Application Development · Kernel &amp; Driver Integration</b></p>

<p align="center">
  <a href="https://github.com/takeiteasy-vmax?tab=repositories"><img src="https://img.shields.io/badge/Open%20Source-24292e?style=flat-square&logo=github&logoColor=white" alt="Open source repositories" /></a>
  <img src="https://img.shields.io/badge/Focus-Embedded%20Linux-7C3AED?style=flat-square&logo=linux&logoColor=white" alt="Embedded Linux" />
  <a href="https://github.com/takeiteasy-vmax/takeiteasy-vmax/actions/workflows/profile-activity.yml"><img src="https://github.com/takeiteasy-vmax/takeiteasy-vmax/actions/workflows/profile-activity.yml/badge.svg" alt="Profile activity update" /></a>
</p>

## Professional profile

在职 **嵌入式 Linux 软件工程师**，具备设备端应用开发、Linux 系统开发及驱动联调经验。现阶段主要围绕 Rockchip RV1126B / RK3576 平台开展多目视觉采集设备开发，涉及 RV1126B 固件及设备端应用、RK3576 多路相机联调与多视角采集验证，并具备 RK3566 平台实时音视频开发经验。

技术方向覆盖 Linux 用户态应用、媒体框架、网络通信与 BSP。持续关注 **Linux 内核与设备驱动**，尤其是外设驱动、设备树、驱动模型及内核调试，注重通过源码、硬件时序和实机日志定位跨层问题。

### Platform journey

`STM32F103C8T6` → `Allwinner V3s` → `RK3566` → `Allwinner T113` → `RK3576 / RV1126B`

从 STM32F103C8T6 智能小车项目建立 MCU 外设与软硬件联调基础，以全志 V3s 为嵌入式 Linux 开发起点，逐步积累 RK3566、全志 T113 平台的系统与应用实践，进一步进入 RK3576 和 RV1126B 多目视觉采集场景。

## From user space to hardware

```mermaid
flowchart LR
    A["Application<br/>C/C++ · Task control"] --> B["Linux user space<br/>V4L2 · GStreamer · RKMPP · Socket"]
    B --> C["Kernel / BSP<br/>Device Tree · Display · Audio · Ethernet"]
    C --> D["Hardware<br/>Camera · LCD/PWM · I²S · PHY"]
```

| Layer | Development & engineering practice |
| :--- | :--- |
| **Application & Multimedia** | 多路视觉采集、通道配置、采集启停与本地录制；V4L2 / GStreamer / RKMPP 音视频链路及硬件编解码联调 |
| **System & Networking** | C/C++ 系统编程、并发访问与同步、任务调度及缓存回收；Socket 缓冲区调优、网络丢包与抖动分析 |
| **Kernel & BSP** | U-Boot 启动流程、Linux 内核配置、设备树及 Buildroot 根文件系统；显示、音频、以太网驱动联调 |
| **Hardware & Debugging** | UART / I²C / SPI / I²S 等外设接口；PWM 背光、I²S 时钟、以太网 PHY 配置及原理图、SDK 源码对照排障 |

### Engineering notes

- **Multi-camera vision** — 多路采集任务管理、相机通道映射与标定参数验证，结合录像完整性、帧率和丢帧情况进行连续录制压测及固件回归。
- **Real-time media** — 基于 GStreamer 与 RKMPP 调整管道调度和缓冲策略，定位花屏、音画不同步及码率波动，实现 1080p / 30 fps 稳定通话；通过后台任务调度与缓存回收降低待机场景的资源消耗和功耗。
- **Driver debugging** — 从 `dmesg`、`procfs`、`debugfs` 到芯片手册、原理图和 SDK 源码，排查 PWM 背光、I²S 时钟及外设时序等问题，关注驱动与应用之间的状态传递及资源管理。

## Tech stack

![C](https://img.shields.io/badge/C-00599C?style=for-the-badge&logo=c&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=181818)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Shell](https://img.shields.io/badge/Shell-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![Qt](https://img.shields.io/badge/Qt-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![ARM](https://img.shields.io/badge/ARM-0091BD?style=for-the-badge&logo=arm&logoColor=white)
![GStreamer](https://img.shields.io/badge/GStreamer-5C6BC0?style=for-the-badge&logoColor=white)
![V4L2](https://img.shields.io/badge/V4L2-168F87?style=for-the-badge)
![Buildroot](https://img.shields.io/badge/Buildroot-EDA928?style=for-the-badge)
![U-Boot](https://img.shields.io/badge/U--Boot-3B6EA5?style=for-the-badge)

## Technical focus

- **Kernel & device drivers** — 持续深入 Linux 驱动模型、设备树匹配与外设驱动机制，关注中断、内核同步、资源管理与系统级故障定位。
- **Embedded system engineering** — C/C++、Python、Shell、Makefile、交叉编译、U-Boot / Kernel / Buildroot、TFTP / NFS。
- **Media & vision toolchain** — V4L2、GStreamer、RKMPP、H.264、OpenCV、FFmpeg / FFprobe；持续探索多媒体链路的可靠性和性能。
- **Testing & delivery** — Git、上游源码与 Issues、自动化测试、实机验证及固件迭代。

## GitHub activity

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/takeiteasy-vmax/takeiteasy-vmax/output/overview-dark.svg" />
    <img alt="GitHub contribution statistics for the past year" src="https://raw.githubusercontent.com/takeiteasy-vmax/takeiteasy-vmax/output/overview-light.svg" width="49%" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/takeiteasy-vmax/takeiteasy-vmax/output/languages-dark.svg" />
    <img alt="Languages by code size across public repositories" src="https://raw.githubusercontent.com/takeiteasy-vmax/takeiteasy-vmax/output/languages-light.svg" width="49%" />
  </picture>
</div>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/takeiteasy-vmax/takeiteasy-vmax/output/contribution-snake-dark.svg" />
    <img alt="Animated snake exploring my GitHub contribution calendar" src="https://raw.githubusercontent.com/takeiteasy-vmax/takeiteasy-vmax/output/contribution-snake.svg" width="100%" />
  </picture>
  <sub>Updated daily with GitHub Actions · Language distribution from public, non-fork repositories (excluding this profile).</sub>
</div>

## Selected projects

| Repository | Description |
| :--- | :--- |
| [T113 Pocket Tablet](https://github.com/takeiteasy-vmax/t113-pocket-tablet) | 基于 Tina Linux 与 Qt 的触屏影音终端 · [Build](https://github.com/takeiteasy-vmax/t113-pocket-tablet/actions) |
| [T113 Edge Gateway](https://github.com/takeiteasy-vmax/t113-edge-gateway) | 基于 C 与 Modbus RTU 的嵌入式工业通信网关 · [Build](https://github.com/takeiteasy-vmax/t113-edge-gateway/actions) |

<p align="center">
  <a href="https://github.com/takeiteasy-vmax?tab=repositories">Repositories</a> · <a href="https://github.com/takeiteasy-vmax?tab=overview">Contribution history</a>
</p>
