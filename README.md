<div align="center">
  <img src="assets/profile-banner.png" alt="takeiteasy-vmax — Embedded Linux, ARM and edge devices" width="100%" />

  <br/>
  <br/>

  <a href="https://github.com/takeiteasy-vmax?tab=repositories"><img src="https://img.shields.io/badge/Repositories-2c3e50?style=flat-square&logo=github&logoColor=white" alt="Repositories" /></a>
  <a href="https://github.com/takeiteasy-vmax?tab=overview"><img src="https://img.shields.io/badge/Activity-2c3e50?style=flat-square&logo=github&logoColor=white" alt="GitHub activity" /></a>
  <img src="https://img.shields.io/badge/Focus-Embedded_Linux-168b83?style=flat-square" alt="Embedded Linux focus" />
  <img src="https://img.shields.io/badge/Platform-T113--S3-168b83?style=flat-square" alt="Allwinner T113-S3" />
</div>

## About me · 关于我

> 嵌入式 Linux / ARM 平台开发实践，关注系统编程、板级移植、工业通信与图形界面。

目前主要围绕全志 T113-S3 平台积累实际项目，从底层外设和通信协议到应用层界面及影音播放。这里记录代码、测试、部署流程和板级调试资料，也欢迎交流嵌入式 Linux 与开源项目。

## Featured projects · 开源项目

<table>
  <thead>
    <tr>
      <th width="50%">T113 Pocket Tablet</th>
      <th width="50%">T113 Edge Gateway</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top">
        <a href="https://github.com/takeiteasy-vmax/t113-pocket-tablet"><img src="https://raw.githubusercontent.com/takeiteasy-vmax/t113-pocket-tablet/main/docs/desktop-preview.png" alt="Pocket Tablet desktop media library" width="100%" /></a><br/>
        <br/>
        <a href="https://github.com/takeiteasy-vmax/t113-pocket-tablet/actions/workflows/ci.yml"><img src="https://github.com/takeiteasy-vmax/t113-pocket-tablet/actions/workflows/ci.yml/badge.svg" alt="Qt Linux build" /></a>
        <img src="https://img.shields.io/github/license/takeiteasy-vmax/t113-pocket-tablet?style=flat-square" alt="License" /><br/><br/>
        基于 T113-S3 与 7 英寸 RGB 电容触摸屏的轻量级 Tina Linux 影音平板。<br/><br/>
        <b>技术栈</b>：C++、Qt、CedarX / TPlayer、Linux framebuffer、evdev、wpa_supplicant。<br/><br/>
        <b>进展</b>：桌面编译及模拟播放器、Wi-Fi 通信测试通过，实物联调待验证。<br/><br/>
        <a href="https://github.com/takeiteasy-vmax/t113-pocket-tablet"><b>项目源码</b></a> · <a href="https://github.com/takeiteasy-vmax/t113-pocket-tablet/blob/main/docs/bringup.md">板级文档</a> · <a href="https://github.com/takeiteasy-vmax/t113-pocket-tablet/commits/main/">开发记录</a>
      </td>
      <td valign="top">
        <a href="https://github.com/takeiteasy-vmax/t113-edge-gateway"><img src="assets/edge-gateway.png" alt="Modbus RTU edge gateway architecture" width="100%" /></a><br/>
        <br/>
        <a href="https://github.com/takeiteasy-vmax/t113-edge-gateway/actions/workflows/ci.yml"><img src="https://github.com/takeiteasy-vmax/t113-edge-gateway/actions/workflows/ci.yml/badge.svg" alt="Linux and ARM build" /></a>
        <img src="https://img.shields.io/github/license/takeiteasy-vmax/t113-edge-gateway?style=flat-square" alt="License" /><br/><br/>
        面向全志 T113-S3 的轻量级工业数据采集网关。<br/><br/>
        <b>技术栈</b>：C11、UART / RS-485、Modbus RTU、非阻塞 I/O、JSON、systemd。<br/><br/>
        <b>进展</b>：Linux 模拟串口测试与 Cortex-A7 ARM 交叉编译通过，实物联调待验证。<br/><br/>
        <a href="https://github.com/takeiteasy-vmax/t113-edge-gateway"><b>项目源码</b></a> · <a href="https://github.com/takeiteasy-vmax/t113-edge-gateway/blob/main/docs/bringup.md">板级文档</a> · <a href="https://github.com/takeiteasy-vmax/t113-edge-gateway/commits/main/">开发记录</a>
      </td>
    </tr>
  </tbody>
</table>

## Tech stack · 技术方向

<div>
  <img src="https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white" alt="C" />
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux" />
  <img src="https://img.shields.io/badge/ARM-0091BD?style=flat-square&logo=arm&logoColor=white" alt="ARM" />
  <img src="https://img.shields.io/badge/Qt-41CD52?style=flat-square&logo=qt&logoColor=white" alt="Qt" />
  <img src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="Shell" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />
</div>

| 方向 | 实践内容 |
| :--- | :--- |
| Embedded Linux | Tina Linux、用户态编程、设备树、板级移植、ARM 交叉编译 |
| Hardware & I/O | UART、RS-485、RGB LCD、电容触摸、Wi-Fi |
| Application | Qt Widgets、Linux framebuffer、CedarX 媒体播放、Modbus RTU |
| Engineering | 进程与线程、超时与恢复、自动化测试、systemd / procd 部署、GitHub Actions |

## Currently working on · 当前关注

- [ ] T113-S3 实物板级联调，记录屏幕及触摸、Wi-Fi 和影音播放结果
- [ ] 完善串口通信、异常恢复和媒体播放场景的测试与调试记录
- [ ] 持续维护可复现的 SDK 交叉编译、部署和开发文档

---

<div align="center">
  <sub>Embedded Linux · From hardware interfaces to applications</sub><br/>
  <a href="https://github.com/takeiteasy-vmax?tab=repositories">Explore repositories</a> · <a href="https://github.com/takeiteasy-vmax?tab=overview">View GitHub activity</a>
</div>
