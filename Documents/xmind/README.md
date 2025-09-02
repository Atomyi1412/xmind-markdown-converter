# XMind to Markdown Converter

一个简单易用的工具，可以将 XMind 思维导图文件转换为 Markdown 格式。

## 功能特性

- ✅ 支持 XMind 文件解析
- ✅ 转换为标准 Markdown 格式
- ✅ 支持多级标题结构
- ✅ 支持列表格式输出
- ✅ 保留思维导图的层级关系
- ✅ 支持备注内容转换
- ✅ 命令行界面，使用简单
- ✅ **图形界面版本，双击即可运行**
- ✅ **可视化转换过程，操作更直观**

## 安装依赖

在使用之前，请先安装必要的依赖库：

```bash
pip install -r requirements.txt
```

或者手动安装：

```bash
pip install xmindparser
```

## 使用方法

### 图形界面版本（推荐）

**双击运行**：
- **macOS/Linux**: 双击 `run_gui.command` 文件
- **Windows**: 双击 `run_gui.bat` 文件

**手动运行**：
```bash
python3 xmind_gui.py
```

**GUI 功能**：
- 🎯 文件选择：点击"浏览"按钮选择 XMind 文件
- 🎨 格式选择：选择标题格式或列表格式输出
- 📁 输出设置：自动生成文件名或手动指定
- ⚡ 一键转换：点击"开始转换"按钮
- 📊 进度显示：实时显示转换进度
- 📄 结果预览：转换完成后可预览结果
- 📂 快速打开：一键打开输出文件夹

### 命令行版本

#### 基本用法

```bash
# 转换 XMind 文件为 Markdown（标题格式）
python xmind_to_md.py input.xmind

# 指定输出文件名
python xmind_to_md.py input.xmind -o output.md

# 转换为列表格式
python xmind_to_md.py input.xmind --list

# 列表格式并指定输出文件
python xmind_to_md.py input.xmind --list -o list_output.md
```

### 命令行参数

- `input`: 输入的 XMind 文件路径（必需）
- `-o, --output`: 指定输出的 Markdown 文件路径（可选）
- `--list`: 使用列表格式而不是标题格式（可选）
- `--version`: 显示版本信息
- `-h, --help`: 显示帮助信息

## 输出格式

### 标题格式（默认）

```markdown
# 主题1

## 子主题1.1

### 子主题1.1.1

> 这里是备注内容

## 子主题1.2

# 主题2
```

### 列表格式

```markdown
# 主题1

- 子主题1.1
  - 子主题1.1.1
    > 这里是备注内容
- 子主题1.2

# 主题2
```

## 支持的 XMind 版本

- XMind 8
- XMind 2020
- XMind 2021
- XMind 2022

## 注意事项

1. 确保 XMind 文件没有损坏
2. 中文文件名和路径需要使用 UTF-8 编码
3. 超过 6 级的标题会自动转换为列表格式
4. 备注内容会以引用块的形式显示

## 错误处理

如果遇到以下错误：

### `ModuleNotFoundError: No module named 'xmindparser'`

请安装依赖库：
```bash
pip install xmindparser
```

### `FileNotFoundError: XMind 文件不存在`

请检查输入文件路径是否正确。

### `解析 XMind 文件失败`

可能的原因：
- XMind 文件损坏
- 文件格式不支持
- 文件正在被其他程序使用

## 示例

假设你有一个名为 `project.xmind` 的思维导图文件：

```bash
# 转换为标题格式的 Markdown
python xmind_to_md.py project.xmind
# 输出：project.md

# 转换为列表格式的 Markdown
python xmind_to_md.py project.xmind --list
# 输出：project_list.md
```

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 文件说明

- `xmind_to_md.py` - 命令行版本转换器
- `xmind_gui.py` - 图形界面版本转换器
- `run_gui.command` - macOS/Linux 启动脚本（双击运行）
- `run_gui.bat` - Windows 启动脚本（双击运行）
- `test_converter.py` - 测试脚本
- `requirements.txt` - 依赖库列表

## 更新日志

### v1.1.0
- ✨ 新增图形界面版本
- ✨ 支持双击运行
- ✨ 可视化转换过程
- ✨ 实时进度显示
- ✨ 结果预览功能
- ✨ 跨平台启动脚本

### v1.0.0
- 初始版本
- 支持基本的 XMind 到 Markdown 转换
- 支持标题格式和列表格式输出
- 支持备注内容转换