# 手术收费代码智能匹配系统

## 自动打包说明

### 方法：使用GitHub Actions（推荐，无需本地环境）

#### 步骤1：创建GitHub仓库
1. 访问 https://github.com/new
2. 仓库名称：`surgery-code-matcher`
3. 选择 "Public" 或 "Private" 均可
4. 点击 "Create repository"

#### 步骤2：上传文件
将以下文件上传到仓库根目录：
- `surgery_code_matcher_gui.py` （主程序）
- `6月30日执行.xlsx` （价格数据表）
- `.github/workflows/build.yml` （工作流配置，已在本压缩包中）

上传方式：
- 方式A：点击 "Upload files" 直接拖拽上传
- 方式B：使用Git命令（如果熟悉）

#### 步骤3：触发自动打包
1. 上传完成后，点击仓库上方的 "Actions" 标签
2. 点击左侧 "Build Surgery Code Matcher EXE"
3. 点击右侧 "Run workflow" → "Run workflow"
4. 等待约2-3分钟（显示绿色 ✅ 即完成）

#### 步骤4：下载EXE
1. 点击完成的 workflow 运行记录
2. 页面底部找到 "Artifacts" 区域
3. 点击 "SurgeryCodeMatcher-EXE" 下载
4. 解压下载的zip文件，得到 `手术收费查询.exe`

#### 步骤5：使用
将 `手术收费查询.exe` 和 `6月30日执行.xlsx` 放在同一文件夹，双击exe即可运行。

---

## 本地运行（无需打包）

如果暂时不想打包，可以直接运行：

```bash
pip install pandas openpyxl
python surgery_code_matcher_gui.py
```

---

## 文件说明

| 文件 | 说明 |
|-----|------|
| `surgery_code_matcher_gui.py` | 主程序（GUI版本） |
| `surgery_code_matcher.py` | 命令行版本（备用） |
| `6月30日执行.xlsx` | 价格数据表（必需） |
| `.github/workflows/build.yml` | GitHub Actions配置 |
| `启动.bat` | Windows快速启动脚本 |
