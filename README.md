# 面向对象软件测试 - 实验文件夹说明

> 本目录是「面向对象软件测试」课程实验的工作目录。
> 原 `software_quality_testing/` 项目保持不变；本目录用于本人在该实验中的产出与对比研究。

---

## 📁 新增文件清单

| 路径 | 类型 | 说明 |
|---|---|---|
| `student_grade_system/grade_manager.py` | 待测程序源码 | 自主编写的「学生成绩管理系统」业务核心类，**34 个 public method（≥30）** |
| `student_grade_system/test_grade_manager_ai.py` | AI 生成的测试 | 使用 pytest 编写，144 个测试用例，覆盖率 95% |
| `student_grade_system/test_grade_manager_human.py` | 人类风格测试 | 模仿真实开发者风格，65 个测试用例，覆盖率 88% |
| `student_grade_system/AI_VS_HUMAN_COMPARISON.md` | 对比分析报告 | 对两组测试用例做全方位对比与总结 |
| `student_grade_system/htmlcov/` | 覆盖率 HTML 报告 | pytest-cov 生成的覆盖率详细页（合并覆盖率 98%）|
| `README.md` | 本文件 | 本目录的导航与说明 |

---

## 🎯 各任务对应关系

| 任务 | 落到哪里 | 完成情况 |
|---|---|:---:|
| (1) 学习 software_quality_testing 的测试工具 | 见下方「Task 1 详情」 | ✅ |
| (2) 自主写待测应用，单元数 ≥ 30，编写并运行测试 | `grade_manager.py` + 两份 `test_*.py` | ✅ |
| (3) AI 与人类测试用例对比分析 | `AI_VS_HUMAN_COMPARISON.md` | ✅ |
| (4) 写 md 文档说明新增内容 | 本文件 | ✅ |

---

## 📚 Task 1 详情 — software_quality_testing 测试工具调研

### 使用的测试框架

| 项目 | 详情 |
|---|---|
| 测试框架 | **pytest 9.0.3** |
| 覆盖率插件 | **pytest-cov 7.1.0** |
| 配置文件 | 无（使用默认配置 + 命令行参数）|
| 运行命令 | `python -m pytest test_assistant.py -v --cov=personal_assistant --cov-branch` |
| 报告格式 | `term-missing`（终端）+ `html:htmlcov`（HTML）|

### 自主学习要点（写测试时用到的 pytest 特性）

1. **基本断言**：`assert expr` —— 不需要记 `assertEqual` 等专用 API；
2. **Fixture（夹具）**：用 `@pytest.fixture` 定义可复用的准备/清理逻辑；
3. **参数化**：`@pytest.mark.parametrize("arg1,arg2", [...])` —— 一个函数多组数据；
4. **近似断言**：`pytest.approx(x)` 处理浮点数；
5. **覆盖率统计**：`--cov=<module> --cov-branch --cov-report=term-missing` 同时统计分支覆盖；
6. **测试发现**：默认发现 `test_*.py` 文件下 `test_` 开头的函数或 `Test*` 类下的方法。

### 已用这些特性为 `personal_assistant.py` 编写的测试

> 见 `software_quality_testing/test_assistant.py`，**7 个测试函数 × 共 65 个断言**，
> 覆盖率 **100%（行）/ 100%（分支）**，全部通过。

---

## 🚀 Task 2 详情 — 自主编写待测程序

### 选型

`GradeManager`（学生成绩管理），原因：
- 业务规则明确（及格线、优秀 GPA 阈值、百分制 → 字母/GPA 换算），便于测试；
- 34 个 public method 远超 30 的下限，覆盖面足够体现 OO 测试工作量；
- 零 I/O 耦合（纯内存），便于直接对返回值 assert。

### 待测单元清单（34 个）

```
1.  add_student       2.  remove_student    3.  get_student
4.  list_students     5.  has_student       6.  add_course
7.  remove_course     8.  get_course        9.  list_courses
10. has_course        11. set_score         12. get_score
13. remove_score      14. get_scores       15. is_valid_score
16. is_valid_credit   17. letter_grade     18. gpa_to_letter
19. total_score       20. average_score    21. weighted_score
22. gpa               23. max_score_of     24. min_score_of
25. score_range_of    26. is_passed        27. is_excellent
28. rank              29. top_n            30. failed_students
31. excellent_students 32. course_average  33. course_pass_rate
34. class_average
```

### 快速运行

```bash
cd student_grade_system

# 仅 AI 生成的测试
python -m pytest test_grade_manager_ai.py -v

# 仅人类风格测试
python -m pytest test_grade_manager_human.py -v

# 两份一起跑 + 覆盖率
python -m pytest --cov=grade_manager --cov-branch --cov-report=term-missing
python -m pytest --cov=grade_manager --cov-branch --cov-report=html:htmlcov
```

### 运行结果

```
test_grade_manager_ai.py      144 passed
test_grade_manager_human.py    65 passed
————————————————————————————————————————————
合计                            209 passed
行覆盖率                         98%  (4 lines missed)
分支覆盖率                       97%  (4 branches missed)
```

---

## 🤖 Task 3 详情 — AI vs 人类测试对比

详见 **[`student_grade_system/AI_VS_HUMAN_COMPARISON.md`](student_grade_system/AI_VS_HUMAN_COMPARISON.md)**

要点速览：

| 维度 | AI 优势 | 人类优势 |
|---|:---:|:---:|
| 用例数量 | ✅ 2.2× | |
| 覆盖率 | ✅ 95% vs 88% | |
| 类型校验覆盖 | ✅ parametrize 系统化 | |
| 业务语义注释 | | ✅ 叙述式更易读 |
| 防御性失败用例 | | ✅ 自然出现 |
| 可维护性 | ✅ 改动小 | ✅ 单测独立 |
| **核心结论** | 适合「打底」| 适合「打磨」|

**最终建议**：
> 最佳实践 = **AI 草稿 + 人类 review + 人工补充**，
> 既保 AI 的覆盖率与效率，又补人类的可读性与业务洞察。

---

## 🛠️ 环境信息

| 项 | 值 |
|---|---|
| 操作系统 | Windows 11 |
| Python | 3.13.2 |
| pytest | 9.0.3 |
| pytest-cov | 7.1.0 |
| 工作目录 | `D:\桌面\作业\test-taolun\` |
| 新增子目录 | `student_grade_system/` |
