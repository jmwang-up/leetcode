---
name: practice-commit
description: 将仓库根目录当天新增的算法练习代码按题型分类到对应目录，然后提交、推送到 refactor/practice-solutions 分支，并创建或更新到 master 的 PR。当用户说“提交今天的练习代码”“把代码分类到对应目录再建 PR”“整理并推送”等类似请求时使用。
---

# 练习代码分类提交

把当天的算法练习代码按题型归入分类目录，再提交、推送、建 PR。按下面的步骤顺序执行。

## 仓库约定

- **工作分支**：`refactor/practice-solutions`
- **主分支**：`master`（**没有 `main`**，用户若说 `main` 一律按 `master` 处理）
- **分类目录**（沿用现有命名，禁止新建同义目录）：
  `二分查找`、`前缀和`、`前缀积`、`动态规划`、`哈希表与计数`、`回溯`、`图与搜索`、`堆与优先队列`、`字符串`、`并查集`、`排序`、`数学`、`栈`、`滑动窗口`、`演示与脚本`、`贪心`
- **历史遗留文件**：根目录的 `L_1201.py`、`l_1357.py`、`l_878.py` 属于早期已提交内容，**不是当天的修改**。除非用户明确要求，否则不要移动它们。

## 步骤

### 1. 识别要整理的代码
```bash
git branch --show-current          # 应为 refactor/practice-solutions
git status --short                 # 看变更
ls *.py                            # 根目录平铺文件
```
- 根目录下 `?? l_*.py` 之类**未跟踪**的 `.py` 就是要分类的文件。
- 已经在分类目录里的新文件（如 `动态规划/l_416.py`）视为已归类，**无需移动**。
- 只处理“当天的修改”，不要把历史遗留文件或无关文件卷进来。

### 2. 判断题型（读代码，别看题号猜）
逐个读取根目录的 `.py` 文件，根据**实际算法**归类。参考判断：
- 递推/状态转移/记忆化（`dp`、`@cache`、`dp[i]=dp[i-1]+...`）→ **动态规划**
- 递归枚举、排列组合、子集、路径搜索尝试 → **回溯**
- `stack`、括号匹配、表达式求值、单调栈 → **栈**
- `l, r, mid` 折半 → **二分查找**
- `sort()` 后判定/取值 → **排序**
- `Counter`、`dict` 计数去重、集合运算 → **哈希表与计数**
- 回文/子串/加密/字符处理/字符串匹配 → **字符串**
- 左右指针维护连续窗口 → **滑动窗口**
- 网格 DFS/BFS、树遍历、欧拉路径、最短路 → **图与搜索**
- `heapq` → **堆与优先队列**
- 并查集 `parent/find/union` → **并查集**
- 前缀和/后缀和数组 → **前缀和**（乘积版本 → **前缀积**）
- 局部最优选择 → **贪心**
- 纯公式/数论/数列/日期推导 → **数学**
- 非算法题的演示、工具脚本 → **演示与脚本**

拿不准时按“主要算法”归类，并在汇报时说明理由，方便用户纠正。

### 3. 迁移文件
用 PowerShell `Move-Item` 或 `mv` 把文件移到对应目录。移动后确认：
```powershell
Get-ChildItem <repo> -Filter "*.py" -File   # 根目录应只剩历史遗留文件
```

### 4. 提交
```bash
git add -A
git commit -m "feat: 添加每日一题练习代码并归入对应题型目录"
```
- 如果上一个提交**尚未推送**且内容就是本次文件，可用 `git commit --amend -m "..."` 合并，让 PR 直接呈现分类后的结构；已推送的提交**不要 amend**，直接新提交。

### 5. 推送到远端（注意 SSH 22 端口问题）
本机 SSH 到 GitHub 的 22 端口经常被重置（`Connection reset ... port 22`）。**优先用 HTTPS**，远程 URL 用 `git remote -v` 获取。

先检查 `gh` 登录状态（推送和建 PR 都要用）：
```bash
gh auth status
```
- **已登录**：优先用 HTTPS + gh 凭据推送：
  ```bash
  git -c credential.helper='!gh auth git-credential' push https://github.com/<owner>/<repo>.git refactor/practice-solutions
  ```
- **未登录 / 凭据助手失败**：可先用系统已有的 HTTPS 凭据（如 Git Credential Manager）尝试：
  ```bash
  GIT_TERMINAL_PROMPT=0 git push https://github.com/<owner>/<repo>.git refactor/practice-solutions
  ```
  推送成功也要记录「`gh` 未登录」，因为下一步建 PR 仍需要登录。若推送也失败，按下面「`gh` 未登录时的处理」引导用户登录后再重试。
- 只有 HTTPS 也失败时，再排查网络/凭据。

### 6. 创建或更新 PR

#### 6.1 先确认 `gh` 登录状态
```bash
gh auth status
```
若 `gh` 未登录，**不要直接跳过或只报错**，用 `question` 工具主动询问用户选择登录方式：

1. **浏览器交互登录（推荐）**：让用户在本机终端执行
   ```bash
   gh auth login
   ```
   选择 `GitHub.com` → `HTTPS` → 浏览器登录（或按提示复制 one-time code）。登录完成后告知你，你再重新执行 `gh auth status` 确认。
2. **使用 Token 登录**：让用户提供或自行设置 `GH_TOKEN`（或执行 `gh auth login --with-token`）。注意**不要把 token 写入仓库文件或提交记录**，也不要回显到汇报中。
3. **暂不登录 / 跳过 PR**：只完成提交和推送，汇报时说明 PR 未创建及原因、给出后续手动命令。

用户完成登录后，**继续执行后续步骤**（检查/创建 PR），不要停在登录这一步。若用户选择跳过，则汇报中给出：
```bash
gh pr create --base master --head refactor/practice-solutions \
  --title "feat: 添加每日一题练习代码并归入对应题型目录" \
  --body "<说明>"
```

#### 6.2 查询或创建 PR
先查是否已有开放的 PR：
```bash
gh pr list --state open
```
- **已有开放 PR**（head 为 `refactor/practice-solutions`）：刚才的推送会**自动并入**该 PR，不要再创建新的（同分支无法开第二个 PR）。汇报该 PR 链接即可。
- **没有开放 PR**（如上一个 PR 已合并）：新建
```bash
gh pr create --base master --head refactor/practice-solutions \
  --title "feat: 添加每日一题练习代码并归入对应题型目录" \
  --body "<列出本次归类到各目录的文件>"
```
- 目标分支用 `master`，不是 `main`。

### 7. 汇报
向用户说明：
- 每个文件归入了哪个题型目录
- 提交哈希
- 推送结果
- PR 链接（新建的，或自动并入的已有 PR）；若因 `gh` 未登录而跳过 PR，说明原因并给出手动创建命令
- 根目录剩余的历史遗留文件（如未处理）

## 注意
- 未经用户要求，不要主动修改各分类目录下的 `README.md`。
- 不要强制推送、不要合并 PR。
- 执行移动/提交/推送前，若用户此前中断过，先重新 `git status` 确认当前真实状态，避免重复或误操作。
