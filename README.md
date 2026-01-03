# Sortify - 智能文件整理助手 📂

Sortify 是一款基于 Python 和 CustomTkinter 开发的现代桌面应用程序，旨在帮助用户快速、自动地将混乱的文件整理到分类文件夹中。

## ✨ 功能特点

*   **智能分类**：根据文件扩展名自动归类（图片、文档、视频、音频、安装包等）。
*   **一键整理**：只需选择文件夹，点击“开始整理”即可。
*   **安全移动**：自动处理同名文件（重命名避免覆盖），未识别文件保持原样。
*   **实时预览**：在执行前预览整理结果和文件统计。
*   **完全自定义**：内置设置界面，允许用户添加、删除和修改分类规则。
*   **多屏幕支持**：智能识别鼠标位置，确保窗口在您关注的屏幕居中显示。
*   **现代UI**：使用 CustomTkinter 构建，支持明暗主题（跟随系统）。

## 🛠️ 安装与运行

### 源码运行

1.  克隆仓库：
    ```bash
    git clone https://github.com/yourusername/Sortify.git
    cd Sortify
    ```

2.  安装依赖：
    ```bash
    pip install -r requirements.txt
    ```

3.  运行程序：
    ```bash
    python main.py
    ```

### 打包版本

如果下载了 Release 版本的 `.exe` 文件，直接双击运行即可。

## ⚙️ 配置说明

程序首次运行时会在同目录下生成 `user_config.json`，用于存储您的自定义分类规则。您可以直接在软件内的“设置”界面进行修改。

## 📦 打包开发

如果您想自己打包该项目：

1.  确保已安装 PyInstaller：
    ```bash
    pip install pyinstaller
    ```

2.  运行打包脚本：
    ```bash
    python build.py
    ```
    打包后的文件将生成在 `dist/Sortify` 目录下。

## 📝 许可证

MIT License
