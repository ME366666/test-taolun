"""
学生成绩管理系统 - 业务核心类
================================

设计原则：
  - 零 I/O 耦合：所有数据通过内存字典存储，输入参数传入，结果由返回值给出，
    方便测试套件对返回值进行 assert 断言。
  - 高内聚低耦合：每个方法只承担单一职责，方法之间互不依赖、互不干扰。
  - 自解释命名：方法名直接表达业务含义。
"""


class GradeManager:
    """成绩管理核心类。

    维护三张内存表：
      - students : { sid: {name, scores:{cid:score}} }
      - courses  : { cid: {name, credit} }
    所有计算类方法都直接消费上述数据结构，保证业务方法的可测性。
    """

    # ------------------------------------------------------------------
    # 业务常量集中管理
    # ------------------------------------------------------------------

    # 及格线：60 分
    PASS_SCORE = 60

    # 优秀 GPA 阈值
    EXCELLENT_GPA = 3.5

    # 分数上下界
    MAX_SCORE = 100
    MIN_SCORE = 0

    # 学分上下界
    MAX_CREDIT = 10.0
    MIN_CREDIT = 0.5

    # GPA 等级映射的断点（标准 4.0 制）
    GPA_A = 3.7   # >=3.7  -> A
    GPA_B = 2.7   # >=2.7  -> B
    GPA_C = 1.7   # >=1.7  -> C
    GPA_D = 0.7   # >=0.7  -> D
    # <0.7 -> F

    # 字母等级映射的断点
    LETTER_A = 90
    LETTER_B = 80
    LETTER_C = 70
    LETTER_D = 60
    # <60 -> F

    # ------------------------------------------------------------------
    # 1. 存储管理：学生
    # ------------------------------------------------------------------
    def __init__(self):
        self.students = {}
        self.courses = {}

    def add_student(self, sid: str, name: str) -> bool:
        """添加学生。已存在返回 False；空 sid/name 视为非法返回 False。"""
        if not isinstance(sid, str) or not sid.strip():
            return False
        if not isinstance(name, str) or not name.strip():
            return False
        if sid in self.students:
            return False
        self.students[sid] = {"name": name, "scores": {}}
        return True

    def remove_student(self, sid: str) -> bool:
        """删除学生。不存在返回 False。"""
        if sid not in self.students:
            return False
        del self.students[sid]
        return True

    def get_student(self, sid: str):
        """获取学生信息字典；不存在返回 None。"""
        return self.students.get(sid)

    def list_students(self):
        """返回所有学生 id 列表。"""
        return list(self.students.keys())

    def has_student(self, sid: str) -> bool:
        return sid in self.students

    # ------------------------------------------------------------------
    # 2. 存储管理：课程
    # ------------------------------------------------------------------
    def add_course(self, cid: str, name: str, credit: float) -> bool:
        """添加课程。学分非法或课程已存在均返回 False。"""
        if not isinstance(cid, str) or not cid.strip():
            return False
        if not isinstance(name, str) or not name.strip():
            return False
        if not self.is_valid_credit(credit):
            return False
        if cid in self.courses:
            return False
        self.courses[cid] = {"name": name, "credit": credit}
        return True

    def remove_course(self, cid: str) -> bool:
        if cid not in self.courses:
            return False
        del self.courses[cid]
        for s in self.students.values():
            s["scores"].pop(cid, None)
        return True

    def get_course(self, cid: str):
        return self.courses.get(cid)

    def list_courses(self):
        return list(self.courses.keys())

    def has_course(self, cid: str) -> bool:
        return cid in self.courses

    # ------------------------------------------------------------------
    # 3. 成绩管理
    # ------------------------------------------------------------------
    def set_score(self, sid: str, cid: str, score: float) -> bool:
        """录入或更新某学生某课程的成绩。"""
        if sid not in self.students:
            return False
        if cid not in self.courses:
            return False
        if not self.is_valid_score(score):
            return False
        self.students[sid]["scores"][cid] = float(score)
        return True

    def get_score(self, sid: str, cid: str):
        """获取某学生某课程的成绩。无记录返回 None。"""
        if sid not in self.students:
            return None
        return self.students[sid]["scores"].get(cid)

    def remove_score(self, sid: str, cid: str) -> bool:
        if sid not in self.students:
            return False
        if cid not in self.students[sid]["scores"]:
            return False
        del self.students[sid]["scores"][cid]
        return True

    def get_scores(self, sid: str):
        """返回该学生所有课程成绩的 dict 副本。"""
        if sid not in self.students:
            return None
        return dict(self.students[sid]["scores"])

    # ------------------------------------------------------------------
    # 4. 校验
    # ------------------------------------------------------------------
    def is_valid_score(self, score) -> bool:
        return isinstance(score, (int, float)) and not isinstance(score, bool) \
               and self.MIN_SCORE <= score <= self.MAX_SCORE

    def is_valid_credit(self, credit) -> bool:
        return isinstance(credit, (int, float)) and not isinstance(credit, bool) \
               and self.MIN_CREDIT <= credit <= self.MAX_CREDIT

    # ------------------------------------------------------------------
    # 5. 等级换算
    # ------------------------------------------------------------------
    def letter_grade(self, score: float) -> str:
        """百分制分数 -> 字母等级。非法分数返回 'X'。"""
        if not self.is_valid_score(score):
            return "X"
        if score >= self.LETTER_A:
            return "A"
        if score >= self.LETTER_B:
            return "B"
        if score >= self.LETTER_C:
            return "C"
        if score >= self.LETTER_D:
            return "D"
        return "F"

    def gpa_to_letter(self, gpa: float) -> str:
        """GPA -> 字母等级。非法 GPA 返回 'X'。"""
        if not isinstance(gpa, (int, float)) or isinstance(gpa, bool):
            return "X"
        if gpa >= self.GPA_A:
            return "A"
        if gpa >= self.GPA_B:
            return "B"
        if gpa >= self.GPA_C:
            return "C"
        if gpa >= self.GPA_D:
            return "D"
        if gpa >= 0:
            return "F"
        return "X"

    # ------------------------------------------------------------------
    # 6. 单人统计
    # ------------------------------------------------------------------
    def total_score(self, sid: str):
        """求某学生所有课程成绩之和；无学生返回 None；无成绩返回 0。"""
        if sid not in self.students:
            return None
        return sum(self.students[sid]["scores"].values())

    def average_score(self, sid: str):
        """求某学生所有课程成绩的算术平均分；无学生返回 None；无成绩返回 0.0。"""
        if sid not in self.students:
            return None
        scores = list(self.students[sid]["scores"].values())
        if not scores:
            return 0.0
        return sum(scores) / len(scores)

    def weighted_score(self, sid: str):
        """求某学生按学分加权的平均分；无学生返回 None；无成绩返回 0.0。

        weighted = sum(score*credit) / sum(credit)
        无任何成绩时返回 0.0。
        """
        if sid not in self.students:
            return None
        total_credit = 0.0
        total_weighted = 0.0
        for cid, sc in self.students[sid]["scores"].items():
            credit = self.courses[cid]["credit"]
            total_credit += credit
            total_weighted += sc * credit
        if total_credit == 0:
            return 0.0
        return total_weighted / total_credit

    def gpa(self, sid: str):
        """根据加权平均分换算 GPA（百分制 -> 4.0 制，线性映射）。无学生返回 None。"""
        avg = self.weighted_score(sid)
        if avg is None:
            return None
        if not self.students[sid]["scores"]:
            return 0.0
        g = avg / self.MAX_SCORE * 4.0
        return round(g, 2)

    def max_score_of(self, sid: str):
        if sid not in self.students:
            return None
        scores = list(self.students[sid]["scores"].values())
        return max(scores) if scores else None

    def min_score_of(self, sid: str):
        if sid not in self.students:
            return None
        scores = list(self.students[sid]["scores"].values())
        return min(scores) if scores else None

    def score_range_of(self, sid: str):
        """返回 (min, max)；无学生返回 None；无成绩返回 None。"""
        if sid not in self.students:
            return None
        scores = list(self.students[sid]["scores"].values())
        if not scores:
            return None
        return (min(scores), max(scores))

    # ------------------------------------------------------------------
    # 7. 单人状态判断
    # ------------------------------------------------------------------
    def is_passed(self, sid: str) -> bool:
        """所有已录入课程 >= 60 视为通过。"""
        if sid not in self.students:
            return False
        scores = list(self.students[sid]["scores"].values())
        if not scores:
            return False
        return all(s >= self.PASS_SCORE for s in scores)

    def is_excellent(self, sid: str) -> bool:
        """GPA >= 3.5 视为优秀。"""
        g = self.gpa(sid)
        if g is None:
            return False
        if not self.students[sid]["scores"]:
            return False
        return g >= self.EXCELLENT_GPA

    # ------------------------------------------------------------------
    # 8. 排名 / 榜单
    # ------------------------------------------------------------------
    def rank(self, sid: str):
        """按加权平均分从高到低排名（1-based）。无学生返回 None；无成绩返回 None。"""
        if sid not in self.students:
            return None
        if not self.students[sid]["scores"]:
            return None
        my = self.weighted_score(sid)
        higher = 0
        same = 0
        for other, info in self.students.items():
            if not info["scores"]:
                continue
            other_avg = sum(
                sc * self.courses[c]["credit"] for c, sc in info["scores"].items()
            ) / sum(self.courses[c]["credit"] for c in info["scores"])
            if other_avg > my:
                higher += 1
            elif other_avg == my:
                same += 1
        return higher + 1  # 同分并列第一

    def top_n(self, n: int):
        """返回按加权均分降序排列的 (sid, weighted) 列表前 N 名。
        n<=0 或数据不足时返回空列表。"""
        if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
            return []
        rows = []
        for sid, info in self.students.items():
            if not info["scores"]:
                continue
            w = self.weighted_score(sid)
            rows.append((sid, w))
        rows.sort(key=lambda x: x[1], reverse=True)
        return rows[:n]

    def failed_students(self):
        """返回所有未通过的学生 id 列表。"""
        return [sid for sid in self.students if not self.is_passed(sid)]

    def excellent_students(self):
        """返回所有优秀学生 id 列表。"""
        return [sid for sid in self.students if self.is_excellent(sid)]

    # ------------------------------------------------------------------
    # 9. 课程统计
    # ------------------------------------------------------------------
    def course_average(self, cid: str):
        """求某课程所有学生的平均分；课程不存在返回 None；无成绩返回 0.0。"""
        if cid not in self.courses:
            return None
        scores = [
            info["scores"][cid]
            for info in self.students.values()
            if cid in info["scores"]
        ]
        if not scores:
            return 0.0
        return sum(scores) / len(scores)

    def course_pass_rate(self, cid: str):
        """求某课程的及格率（>=60 分比例）；课程不存在返回 None；无成绩返回 0.0。"""
        if cid not in self.courses:
            return None
        scores = [
            info["scores"][cid]
            for info in self.students.values()
            if cid in info["scores"]
        ]
        if not scores:
            return 0.0
        passed = sum(1 for s in scores if s >= self.PASS_SCORE)
        return passed / len(scores)

    def class_average(self):
        """求全班所有成绩的总平均分；无任何成绩返回 0.0。"""
        all_scores = []
        for info in self.students.values():
            all_scores.extend(info["scores"].values())
        if not all_scores:
            return 0.0
        return sum(all_scores) / len(all_scores)
