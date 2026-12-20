# 你好，我是 takeiteasy-vmax 👋

**嵌入式 Linux · ARM · 工业通信**

关注嵌入式 Linux 系统开发、板级移植以及边缘设备数据采集。这里记录实际开发、测试和学习过程中积累的代码与技术笔记。

## 🛠 技术方向

![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![ARM](https://img.shields.io/badge/ARM-0091BD?style=flat-square&logo=arm&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)

- Linux 用户态系统编程、UART / RS-485、Modbus RTU
- ARMv7 交叉编译、设备树与板级移植
- 工业数据采集、异常恢复与自动化测试

## 📌 开源项目

### [T113 Edge Gateway](https://github.com/takeiteasy-vmax/t113-edge-gateway)

[![Linux and ARM build](https://github.com/takeiteasy-vmax/t113-edge-gateway/actions/workflows/ci.yml/badge.svg)](https://github.com/takeiteasy-vmax/t113-edge-gateway/actions/workflows/ci.yml)
![License](https://img.shields.io/github/license/takeiteasy-vmax/t113-edge-gateway?style=flat-square)

面向全志 T113-S3 的轻量级工业数据采集网关。C11 实现 Modbus RTU 协议，支持 UART 配置、通信超时控制、故障恢复及 JSON 快照。

| 模块 | 实现 |
| --- | --- |
| 通信 | UART / RS-485、CRC-16、功能码 0x03 |
| 可靠性 | 非阻塞 I/O、退避重试、断线恢复 |
| 工程化 | ARM 交叉编译、systemd 部署、GitHub Actions |
| 当前进展 | 模拟串口测试与 ARM 构建通过，硬件联调待验证 |

- [项目源码与说明](https://github.com/takeiteasy-vmax/t113-edge-gateway)
- [板级移植文档](https://github.com/takeiteasy-vmax/t113-edge-gateway/blob/main/docs/bringup.md)
- [最近开发记录](https://github.com/takeiteasy-vmax/t113-edge-gateway/commits/main/)

## 📈 正在推进

- 完善工业串口采集功能和异常场景测试
- 积累 T113-S3 平台 Linux 移植与调试实践
- 维护可复现的交叉编译和部署流程

欢迎交流嵌入式 Linux 与开源项目。
