<h1 align="center">About me</h1>

<p align="center"><b>Embedded Linux Developer · User Space ↔ Kernel Space · ARM</b></p>

<p align="center">
  <a href="https://github.com/takeiteasy-vmax?tab=repositories"><img src="https://img.shields.io/badge/Open%20Source-24292e?style=flat-square&logo=github&logoColor=white" alt="Open source repositories" /></a>
  <img src="https://img.shields.io/badge/Focus-Embedded%20Linux-7C3AED?style=flat-square&logo=linux&logoColor=white" alt="Embedded Linux" />
  <a href="https://github.com/takeiteasy-vmax/takeiteasy-vmax/actions/workflows/profile-activity.yml"><img src="https://github.com/takeiteasy-vmax/takeiteasy-vmax/actions/workflows/profile-activity.yml/badge.svg" alt="Profile activity update" /></a>
</p>

## Hello, world! 👋

目前是一名嵌入式 Linux 开发工程师，日常与 ARM 平台、多目视觉采集、实时音视频和外设驱动打交道。

我喜欢顺着一帧图像的路径往下研究，从 V4L2 采集、GStreamer 媒体管线和硬件编解码，一直追到 Linux 内核与硬件接口。遇到花屏、音频爆音或网络抖动，也喜欢沿着调用链、内核日志和硬件时序逐层定位原因。

**Linux 底层驱动是我持续想要深入的方向。** 设备树、驱动模型、中断与同步机制、BSP 和各种外设接口，都是我感兴趣的技术领域。

### My hardware journey

`STM32F103C8T6` → `Allwinner V3s` → `RK3566` → `Allwinner T113` → `RK3576 / RV1126B`

从用 STM32F103C8T6 做第一辆智能小车，到通过 V3s 接触 Linux，再到现在的多目视觉采集平台，我一直在探索如何让软件与硬件更好地协同工作。

## My Linux playground ⚡

```mermaid
flowchart LR
    A["User space<br/>C/C++ · V4L2 · GStreamer"] --> B["System interfaces<br/>ioctl · Socket · RKMPP"]
    B --> C["Kernel / BSP<br/>Device Tree · Drivers"]
    C --> D["Hardware<br/>Camera · Display · Audio · PHY"]
```

| Area | What I work with |
| :--- | :--- |
| 🎬 **User space & Multimedia** | C/C++、多路视觉采集、V4L2、GStreamer、RKMPP、H.264、音视频同步、OpenCV / FFmpeg |
| 🧩 **Linux Kernel & Drivers** | 设备树、驱动模型、内核同步、PWM 背光、I²S 音频、以太网 PHY、UART / I²C / SPI |
| ⚙️ **System & BSP** | U-Boot、Kernel、Buildroot、交叉编译、进程与线程、Socket、TFTP / NFS |
| 🔍 **Debugging** | `dmesg`、`procfs`、`debugfs`、原理图与 SDK 源码、网络抖动和外设时序、实机回归 |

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
