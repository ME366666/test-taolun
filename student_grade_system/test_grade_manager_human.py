"""
人类编写的单元测试用例 - grade_manager.py
=========================================

特点（模仿真实人类开发者的编写习惯）：
  - 不用 class 包装，直接 def test_xxx，方便阅读和定位；
  - 严格遵循 Arrange-Act-Assert 模式，注释清晰；
  - 每个测试函数聚焦一个具体场景，断言数 <= 2；
  - 用 make_empty / make_filled 工厂函数替代 fixture，更接近传统 unittest 习惯；
  - 同时覆盖正常路径与异常路径，但写法更"散"、更具叙述性。
"""

import pytest
from grade_manager import GradeManager


def make_empty():
    """Arrange 阶段：创建空 GradeManager。"""
    return GradeManager()


def make_filled():
    """Arrange 阶段：创建一个有 3 名学生、3 门课程、若干成绩的实例。

    数据设计说明：
      - S01 全及格、平均分 85  -> 通过、不是优秀（GPA ~ 3.4）
      - S02 有不及格          -> 不通过
      - S03 全部高分          -> 优秀
      - 三门课程：学分 3 / 2 / 4，加权有差异
    """
    g = GradeManager()
    g.add_student("S01", "Alice")
    g.add_student("S02", "Bob")
    g.add_student("S03", "Charlie")
    g.add_course("C01", "Math", 3.0)
    g.add_course("C02", "English", 2.0)
    g.add_course("C03", "Physics", 4.0)
    g.set_score("S01", "C01", 85)
    g.set_score("S01", "C02", 92)
    g.set_score("S01", "C03", 78)
    g.set_score("S02", "C01", 55)
    g.set_score("S02", "C02", 70)
    g.set_score("S03", "C01", 95)
    g.set_score("S03", "C02", 88)
    g.set_score("S03", "C03", 91)
    return g


# ----------------------------------------------------------------
# 学生管理
# ----------------------------------------------------------------
def test_add_student_success():
    # Arrange
    g = make_empty()
    # Act
    ok = g.add_student("S01", "Alice")
    # Assert
    assert ok is True
    assert g.get_student("S01")["name"] == "Alice"


def test_add_student_duplicate_should_fail():
    g = make_empty()
    g.add_student("S01", "Alice")
    ok = g.add_student("S01", "Bob")
    # 重复添加应被拒绝，且原数据不被覆盖
    assert ok is False
    assert g.get_student("S01")["name"] == "Alice"


def test_add_student_with_empty_name_should_fail():
    g = make_empty()
    assert g.add_student("S01", "") is False
    assert g.add_student("S01", "   ") is False


def test_add_student_with_empty_id_should_fail():
    g = make_empty()
    assert g.add_student("", "Alice") is False
    assert g.add_student("   ", "Alice") is False


def test_remove_existing_student():
    g = make_empty()
    g.add_student("S01", "Alice")
    assert g.remove_student("S01") is True
    assert g.get_student("S01") is None


def test_remove_non_existing_student_should_return_false():
    assert make_empty().remove_student("S99") is False


def test_remove_student_should_not_affect_others():
    g = make_empty()
    g.add_student("S01", "Alice")
    g.add_student("S02", "Bob")
    g.remove_student("S01")
    assert g.has_student("S02") is True


def test_list_students_empty():
    assert make_empty().list_students() == []


def test_list_students_returns_all_added():
    g = make_empty()
    g.add_student("S01", "A")
    g.add_student("S02", "B")
    assert set(g.list_students()) == {"S01", "S02"}


# ----------------------------------------------------------------
# 课程管理
# ----------------------------------------------------------------
def test_add_course_success():
    g = make_empty()
    assert g.add_course("C01", "Math", 3.0) is True
    assert g.get_course("C01")["credit"] == 3.0


def test_add_course_duplicate_should_fail():
    g = make_empty()
    g.add_course("C01", "Math", 3.0)
    assert g.add_course("C01", "Physics", 4.0) is False


def test_add_course_with_invalid_credit_should_fail():
    g = make_empty()
    assert g.add_course("C01", "M", 0) is False    # 学分 0 非法
    assert g.add_course("C02", "M", -1) is False   # 负学分非法
    assert g.add_course("C03", "M", 11) is False   # 超过上限非法


def test_add_course_with_empty_name_should_fail():
    g = make_empty()
    assert g.add_course("", "M", 3.0) is False
    assert g.add_course("C01", "", 3.0) is False


def test_remove_course_should_also_drop_all_scores():
    # 业务约定：删课即删成绩，避免遗留脏数据
    g = make_filled()
    g.remove_course("C01")
    assert g.has_course("C01") is False
    assert g.get_score("S01", "C01") is None
    assert g.get_score("S02", "C01") is None


def test_remove_non_existing_course_should_return_false():
    assert make_empty().remove_course("C99") is False


# ----------------------------------------------------------------
# 成绩录入
# ----------------------------------------------------------------
def test_set_score_for_existing_student_and_course():
    g = make_empty()
    g.add_student("S01", "A")
    g.add_course("C01", "M", 3.0)
    assert g.set_score("S01", "C01", 85) is True
    assert g.get_score("S01", "C01") == 85.0


def test_set_score_should_fail_if_student_not_exist():
    g = make_empty()
    g.add_course("C01", "M", 3.0)
    assert g.set_score("S99", "C01", 85) is False


def test_set_score_should_fail_if_course_not_exist():
    g = make_empty()
    g.add_student("S01", "A")
    assert g.set_score("S01", "C99", 85) is False


def test_set_score_with_invalid_value_should_fail():
    g = make_empty()
    g.add_student("S01", "A")
    g.add_course("C01", "M", 3.0)
    assert g.set_score("S01", "C01", -1) is False
    assert g.set_score("S01", "C01", 101) is False
    assert g.set_score("S01", "C01", "abc") is False
    assert g.set_score("S01", "C01", None) is False


def test_set_score_twice_should_update():
    g = make_empty()
    g.add_student("S01", "A")
    g.add_course("C01", "M", 3.0)
    g.set_score("S01", "C01", 85)
    g.set_score("S01", "C01", 90)
    assert g.get_score("S01", "C01") == 90.0


def test_get_score_returns_none_when_not_recorded():
    g = make_empty()
    g.add_student("S01", "A")
    assert g.get_score("S01", "C99") is None


def test_remove_score():
    g = make_filled()
    assert g.remove_score("S01", "C01") is True
    assert g.get_score("S01", "C01") is None


def test_remove_score_when_no_record_should_return_false():
    g = make_empty()
    g.add_student("S01", "A")
    assert g.remove_score("S01", "C99") is False


def test_get_scores_should_return_a_copy():
    g = make_filled()
    scores = g.get_scores("S01")
    scores["C01"] = 0   # 修改副本
    assert g.get_score("S01", "C01") == 85   # 原数据未受影响


def test_remove_score_should_fail_if_student_not_exist():
    g = make_filled()
    assert g.remove_score("S99", "C01") is False


def test_get_scores_should_return_none_if_student_not_exist():
    assert make_empty().get_scores("S99") is None


# ----------------------------------------------------------------
# 校验函数
# ----------------------------------------------------------------
def test_is_valid_score_boundary_values():
    g = make_empty()
    assert g.is_valid_score(0) is True
    assert g.is_valid_score(100) is True
    assert g.is_valid_score(60) is True
    assert g.is_valid_score(-1) is False
    assert g.is_valid_score(101) is False


def test_is_valid_credit_boundary_values():
    g = make_empty()
    assert g.is_valid_credit(0.5) is True
    assert g.is_valid_credit(10.0) is True
    assert g.is_valid_credit(0.4) is False
    assert g.is_valid_credit(10.1) is False


# ----------------------------------------------------------------
# 等级换算
# ----------------------------------------------------------------
def test_letter_grade_a():
    assert make_empty().letter_grade(95) == "A"
    assert make_empty().letter_grade(90) == "A"   # 边界


def test_letter_grade_b():
    assert make_empty().letter_grade(85) == "B"
    assert make_empty().letter_grade(80) == "B"


def test_letter_grade_c():
    assert make_empty().letter_grade(75) == "C"
    assert make_empty().letter_grade(70) == "C"


def test_letter_grade_d():
    assert make_empty().letter_grade(65) == "D"
    assert make_empty().letter_grade(60) == "D"   # 边界 = 及格


def test_letter_grade_f():
    assert make_empty().letter_grade(59) == "F"
    assert make_empty().letter_grade(0) == "F"


def test_letter_grade_invalid_returns_x():
    g = make_empty()
    assert g.letter_grade(-1) == "X"
    assert g.letter_grade(101) == "X"


def test_gpa_to_letter_basic_mapping():
    g = make_empty()
    assert g.gpa_to_letter(3.8) == "A"
    assert g.gpa_to_letter(3.0) == "B"
    assert g.gpa_to_letter(2.0) == "C"
    assert g.gpa_to_letter(1.0) == "D"
    assert g.gpa_to_letter(0.5) == "F"


# ----------------------------------------------------------------
# 单人统计
# ----------------------------------------------------------------
def test_total_score_should_sum_all_courses():
    # S01: 85+92+78 = 255
    g = make_filled()
    assert g.total_score("S01") == 255


def test_total_score_with_no_records_should_be_zero():
    g = make_empty()
    g.add_student("S01", "A")
    assert g.total_score("S01") == 0


def test_total_score_for_non_existing_student_should_return_none():
    assert make_empty().total_score("S99") is None


def test_average_score_for_normal_case():
    # S01: (85+92+78)/3 = 85.0
    assert make_filled().average_score("S01") == pytest.approx(85.0)


def test_weighted_score_uses_credit_as_weight():
    # S01: 85*3 + 92*2 + 78*4 = 255+184+312 = 751; credits = 3+2+4 = 9
    g = make_filled()
    assert g.weighted_score("S01") == pytest.approx(751 / 9)


def test_weighted_score_for_no_records_should_be_zero():
    g = make_empty()
    g.add_student("S01", "A")
    assert g.weighted_score("S01") == 0.0


def test_gpa_full_marks_should_be_4():
    g = make_empty()
    g.add_student("S01", "A")
    g.add_course("C01", "M", 3.0)
    g.set_score("S01", "C01", 100)
    assert g.gpa("S01") == 4.0


def test_gpa_zero_should_be_zero():
    g = make_empty()
    g.add_student("S01", "A")
    g.add_course("C01", "M", 3.0)
    g.set_score("S01", "C01", 0)
    assert g.gpa("S01") == 0.0


def test_max_score_of_returns_highest():
    assert make_filled().max_score_of("S01") == 92


def test_min_score_of_returns_lowest():
    assert make_filled().min_score_of("S01") == 78


def test_score_range_of_returns_tuple():
    assert make_filled().score_range_of("S01") == (78, 92)


def test_max_score_of_when_no_score_should_return_none():
    g = make_empty()
    g.add_student("S01", "A")
    assert g.max_score_of("S01") is None


def test_min_score_of_when_student_not_exist_should_return_none():
    assert make_empty().min_score_of("S99") is None


# ----------------------------------------------------------------
# 状态判断
# ----------------------------------------------------------------
def test_is_passed_when_all_courses_above_60():
    assert make_filled().is_passed("S01") is True


def test_is_not_passed_when_one_course_below_60():
    assert make_filled().is_passed("S02") is False


def test_is_not_passed_when_no_score_recorded():
    g = make_empty()
    g.add_student("S01", "A")
    assert g.is_passed("S01") is False


def test_is_excellent_when_gpa_above_threshold():
    assert make_filled().is_excellent("S03") is True


def test_is_not_excellent_when_below_threshold():
    assert make_filled().is_excellent("S02") is False


# ----------------------------------------------------------------
# 排名
# ----------------------------------------------------------------
def test_rank_top_student_should_be_first():
    # S03 加权最高，应排第 1
    assert make_filled().rank("S03") == 1


def test_rank_bottom_student_should_be_last():
    assert make_filled().rank("S02") == 3


def test_rank_for_non_existing_student_should_return_none():
    assert make_empty().rank("S99") is None


def test_top_n_returns_top_n_in_descending_order():
    top = make_filled().top_n(2)
    sids = [t[0] for t in top]
    assert sids == ["S03", "S01"]


def test_top_n_zero_or_negative_should_return_empty():
    g = make_filled()
    assert g.top_n(0) == []
    assert g.top_n(-1) == []


# ----------------------------------------------------------------
# 课程统计
# ----------------------------------------------------------------
def test_failed_students_should_list_those_with_failed_courses():
    # S02 的 C01 成绩 55 分不及格
    assert make_filled().failed_students() == ["S02"]


def test_excellent_students_should_list_those_above_threshold():
    assert make_filled().excellent_students() == ["S03"]


def test_course_average():
    # C01: (85+55+95)/3 = 78.333
    assert make_filled().course_average("C01") == pytest.approx(235 / 3)


def test_course_pass_rate():
    # C01: 85, 55, 95 -> 2/3 通过
    assert make_filled().course_pass_rate("C01") == pytest.approx(2 / 3)


def test_course_pass_rate_when_course_not_exist_should_return_none():
    assert make_empty().course_pass_rate("C99") is None


def test_class_average_calculates_global_mean():
    g = make_filled()
    all_scores = [85, 92, 78, 55, 70, 95, 88, 91]
    assert g.class_average() == pytest.approx(sum(all_scores) / len(all_scores))


def test_class_average_when_no_scores_should_be_zero():
    assert make_empty().class_average() == 0.0
