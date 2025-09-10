# 快速开始

## 初始化虚拟环境

```bash
uv venv
```

## 激活虚拟环境

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows PowerShell

```bash
.venv\Scripts\activate
```

# 安装项目依赖包

```bash
uv install
```

# 运行 MCP 项目

```bash
python server.py
```

## 在 MCP 客户端添加 MCP 服务

例如在 VSCode 中的 cline 插件中运行：

1. 点击 Cline 插件左上角的 MCP Servers 按钮
2. 点击 Remote Server 按钮
3. 输入 MCP 服务的名称 Server Name：local-demo
3. 输入 MCP 服务的 IP 地址和端口号：http://localhost:8000/mcp
4. 点击 Add 按钮，就会自动生成 MCP 服务的配置文件



