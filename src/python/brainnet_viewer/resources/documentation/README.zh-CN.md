# BrainNet Viewer 2.0.0

[English](README.md) · [统一手册](docs/manual/zh-CN/index.md) · [统一教程（英文）](docs/tutorials/unified/en/index.md)

BrainNet Viewer用于显示脑曲面、网络、曲面映射和图谱ROI，提供MATLAB桌面版、
独立Python桌面版和Docker/Web版。三版源码的版本号均为 **2.0.0**。

请使用GitHub或NITRC对应发行版的安装包和镜像标签，并核对SHA256SUMS。
若尚未列出2.0.0资产，请按指南从源码安装。既有2.0.0-beta.1下载仍为独立的公测发行，
其Python wheel版本为2.0.0b1。具体变更见[更新说明](CHANGELOG.zh-CN.md)。
Python要求3.11或更新版本；Docker镜像内置Python 3.12。

## 安装与启动

- MATLAB：安装并激活MATLAB，Current Folder切换到仓库根目录，
  运行 `app = BrainNetViewer;`。不要递归加入其他BrainNet Viewer版本。
  参见[入门指南](docs/documentation/Getting_Started.zh-CN.md)。
- Python桌面版：按[安装指南](docs/python/zh-CN/INSTALLATION.md)安装wheel及
  desktop附加依赖，运行 `python -m brainnet_viewer`，不需要MATLAB。
- Web版：按[Docker说明](docs/web/zh-CN/INSTALLATION.md)后台启动容器，
  浏览器打开 http://127.0.0.1:1031/index.html。
  对应镜像发布后，下载Web安装包并按指南拉取启动，无需源码构建。
  镜像：[mingruixia/brainnet-viewer:2.0.0](https://hub.docker.com/r/mingruixia/brainnet-viewer)。

## 操作流程

在 **Data Sources** 中选择输入文件，在 **Visualization Settings** 中调整显示设置，
点击 **Apply** 绘图。随后可操作所选视图，或通过 **Export Figure** 保存图片。
**Save Scene** 保存输入与设置，便于再次打开；Preset 只保存显示设置，供其他数据复用。
统一手册和教程介绍文件格式、科学解释、导出方法及各版本的差异。

安装包附带曲面库、图谱网络示例和教程数据。[AtlasNetworks](src/matlab/BrainNetViewer/Data/ExampleFiles/AtlasNetworks/README.md)
保留AAL90，并提供14套GroupFC配对文件，包含AAL116、Schaefer1000和Brainnetome246。
AAL90体积和顶点标签位于源码/MATLAB包根目录的`resources/atlases/AAL90/`；
Python/Docker资源库中对应`atlases/AAL90/`。Inspect基于MNI类空间查询
AAL/Brodmann；使用个人数据前确认配准与坐标对应。界面为英文，
软件也支持其他物种的数据。[非人脑曲面资源](https://github.com/mingruixia/BrainNet-Viewer/tree/master/resources/atlases/nonhuman)提供狨猴 Nencki–Monash 左半球皮层的 BrainNet `.nv` 曲面和配套顶点标签。三版的加载步骤见[曲面手册](docs/manual/zh-CN/M06_Surface.md)。

Web 本机模式使用一个共享会话，适合受信任用户在个人电脑上运行。
随附启动器会实际测试GPU绘图，可用时选择GPU，否则使用CPU；容器需获分配GPU设备。未分配GPU的Compose配置使用CPU。
停止或更新容器前，请保存便携 Scene。

团队部署可使用 [Linux 局域网服务器模式](docs/web/zh-CN/SERVER_DEPLOYMENT.md)，
采用 HTTPS 和访问密码，为每个浏览器会话分配独立应用进程，面向可信团队使用。
使用对应2.0.0镜像或源码构建；既有公测镜像不包含服务器模式。

本地服务会检查浏览器请求，但不提供操作系统用户认证。本机进程可以伪造请求头，
因此不能直接作为多用户共享主机或公网部署配置。参见[安全说明](README.md#security)。

## 源码构建

Python 打包和 Docker 文件位于 `src/python`。请创建独立环境，并安装 `desktop` 或 `web` 附加依赖；
可运行 `python -m pip wheel --no-deps ./src/python` 构建wheel。
[Docker指南](docs/web/zh-CN/INSTALLATION.md)提供源码构建命令，默认端口1031。

## 引用与支持

Xia M, Wang J, He Y (2013). BrainNet Viewer: A Network Visualization Tool for
Human Brain Connectomics. PLoS ONE 8: e68910.
https://doi.org/10.1371/journal.pone.0068910

[GitHub](https://github.com/mingruixia/BrainNet-Viewer) ·
[NITRC](https://www.nitrc.org/projects/bnv/) · [更新说明](CHANGELOG.zh-CN.md)

联系人Mingrui Xia：mxia@bnu.edu.cn；mingruixia@gmail.com。
代码使用[GPL-3.0-or-later](LICENSE)，请保留代码及资源说明。

## 贡献、问题反馈与安全部署

报告问题时提供版本或提交、操作系统、运行环境、复现步骤和完整错误信息。贡献要求与测试入口见[贡献说明](README.md#contributing)。安全问题请通过README中的联系人私下反馈，详情见[安全与部署说明](README.md#security)。

代码遵循[GPL-3.0-or-later](LICENSE)。图谱、曲面、示例、字体及色图的来源与适用条款统一见[第三方声明](THIRD_PARTY_NOTICES.md)。[机器可读引用](docs/citation/CITATION.cff)保留原作者和论文信息。
