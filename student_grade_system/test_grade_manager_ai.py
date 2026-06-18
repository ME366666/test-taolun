"""
AI 生成的单元测试用例 - grade_manager.py
=========================================

本文件由 AI 工具自动生成。特点：
  - 大量使用 pytest.mark.parametrize 进行数据驱动测试；
  - 每个被测方法都构造了多条输入，覆盖等价类 + 边界值；
  - 命名规范统一为 test_<unit>_<scenario>，便于检索；
  - 使用 fixture 复用 GradeManager 实例。
"""

import pytest
from grade_manager import GradeManager


@pytest.fixture
def gm():
    """每个用例都从空的 GradeManager 出发，避免相互污染。"""
    return GradeManager()


@pytest.fixture
def gm_with_data():
    """预设 3 名学生 + 3 门课程 + 若干成绩的 GradeManager。"""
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


# ===========================================================
# 1. add_student
# ===========================================================
class TestAddStudent:
    def test_add_student_normal(self, gm):
        assert gm.add_student("S01", "Alice") is True
        assert gm.get_student("S01") == {"name": "Alice", "scores": {}}

    @pytest.mark.parametrize("sid,name", [
        ("", "Alice"),
        ("   ", "Alice"),
        ("S01", ""),
        ("S01", "   "),
    ])
    def test_add_student_invalid_input(self, gm, sid, name):
        assert gm.add_student(sid, name) is False

    def test_add_student_duplicate(self, gm):
        gm.add_student("S01", "Alice")
        assert gm.add_student("S01", "Bob") is False
        assert gm.get_student("S01")["name"] == "Alice"


# ===========================================================
# 2. remove_student
# ===========================================================
class TestRemoveStudent:
    def test_remove_student_existing(self, gm):
        gm.add_student("S01", "Alice")
        assert gm.remove_student("S01") is True
        assert gm.get_student("S01") is None

    def test_remove_student_non_existing(self, gm):
        assert gm.remove_student("S99") is False

    def test_remove_student_does_not_affect_others(self, gm):
        gm.add_student("S01", "Alice")
        gm.add_student("S02", "Bob")
        gm.remove_student("S01")
        assert gm.has_student("S02") is True


# ===========================================================
# 3. get_student / list_students / has_student
# ===========================================================
class TestStudentQuery:
    def test_get_student_existing(self, gm):
        gm.add_student("S01", "Alice")
        assert gm.get_student("S01")["name"] == "Alice"

    def test_get_student_non_existing(self, gm):
        assert gm.get_student("S99") is None

    def test_list_students_empty(self, gm):
        assert gm.list_students() == []

    def test_list_students_returns_all(self, gm):
        gm.add_student("S01", "A")
        gm.add_student("S02", "B")
        assert set(gm.list_students()) == {"S01", "S02"}

    def test_has_student(self, gm):
        gm.add_student("S01", "A")
        assert gm.has_student("S01") is True
        assert gm.has_student("S99") is False


# ===========================================================
# 4. add_course
# ===========================================================
class TestAddCourse:
    def test_add_course_normal(self, gm):
        assert gm.add_course("C01", "Math", 3.0) is True
        assert gm.get_course("C01") == {"name": "Math", "credit": 3.0}

    @pytest.mark.parametrize("cid,name,credit", [
        ("", "Math", 3.0),
        ("C01", "", 3.0),
        ("C01", "Math", 0),
        ("C01", "Math", -1),
        ("C01", "Math", 11),
        ("C01", "Math", "abc"),
    ])
    def test_add_course_invalid(self, gm, cid, name, credit):
        assert gm.add_course(cid, name, credit) is False

    def test_add_course_duplicate(self, gm):
        gm.add_course("C01", "Math", 3.0)
        assert gm.add_course("C01", "Physics", 4.0) is False


# ===========================================================
# 5. remove_course
# ===========================================================
class TestRemoveCourse:
    def test_remove_course_existing(self, gm_with_data):
        assert gm_with_data.remove_course("C01") is True
        assert gm_with_data.has_course("C01") is False

    def test_remove_course_non_existing(self, gm):
        assert gm.remove_course("C99") is False

    def test_remove_course_cascades_scores(self, gm_with_data):
        gm_with_data.remove_course("C01")
        assert gm_with_data.get_score("S01", "C01") is None
        assert gm_with_data.get_score("S02", "C01") is None


# ===========================================================
# 6. get_course / list_courses / has_course
# ===========================================================
class TestCourseQuery:
    def test_get_course_existing(self, gm):
        gm.add_course("C01", "Math", 3.0)
        assert gm.get_course("C01")["credit"] == 3.0

    def test_get_course_non_existing(self, gm):
        assert gm.get_course("C99") is None

    def test_list_courses(self, gm):
        gm.add_course("C01", "Math", 3.0)
        gm.add_course("C02", "Eng", 2.0)
        assert set(gm.list_courses()) == {"C01", "C02"}


# ===========================================================
# 7. set_score
# ===========================================================
class TestSetScore:
    def test_set_score_normal(self, gm):
        gm.add_student("S01", "A")
        gm.add_course("C01", "M", 3.0)
        assert gm.set_score("S01", "C01", 85) is True
        assert gm.get_score("S01", "C01") == 85.0

    def test_set_score_student_not_exist(self, gm):
        gm.add_course("C01", "M", 3.0)
        assert gm.set_score("S99", "C01", 85) is False

    def test_set_score_course_not_exist(self, gm):
        gm.add_student("S01", "A")
        assert gm.set_score("S01", "C99", 85) is False

    @pytest.mark.parametrize("score", [-1, 101, 100.5, "abc", None])
    def test_set_score_invalid(self, gm, score):
        gm.add_student("S01", "A")
        gm.add_course("C01", "M", 3.0)
        assert gm.set_score("S01", "C01", score) is False

    def test_set_score_update(self, gm):
        gm.add_student("S01", "A")
        gm.add_course("C01", "M", 3.0)
        gm.set_score("S01", "C01", 85)
        gm.set_score("S01", "C01", 90)
        assert gm.get_score("S01", "C01") == 90.0


# ===========================================================
# 8. get_score / remove_score / get_scores
# ===========================================================
class TestScoreOps:
    def test_get_score_not_exist(self, gm):
        gm.add_student("S01", "A")
        assert gm.get_score("S01", "C99") is None

    def test_get_score_student_not_exist(self, gm):
        assert gm.get_score("S99", "C01") is None

    def test_remove_score_normal(self, gm_with_data):
        assert gm_with_data.remove_score("S01", "C01") is True
        assert gm_with_data.get_score("S01", "C01") is None

    def test_remove_score_not_exist(self, gm):
        gm.add_student("S01", "A")
        assert gm.remove_score("S01", "C99") is False

    def test_get_scores_returns_copy(self, gm_with_data):
        s = gm_with_data.get_scores("S01")
        s["C01"] = 0
        assert gm_with_data.get_score("S01", "C01") == 85


# ===========================================================
# 9. is_valid_score / is_valid_credit
# ===========================================================
class TestValidators:
    @pytest.mark.parametrize("score,expected", [
        (0, True), (100, True), (60, True),
        (-1, False), (101, False), (100.5, False),
        ("abc", False), (None, False), (True, False),
    ])
    def test_is_valid_score(self, gm, score, expected):
        assert gm.is_valid_score(score) is expected

    @pytest.mark.parametrize("credit,expected", [
        (0.5, True), (3.0, True), (10.0, True),
        (0.4, False), (10.1, False),
        (-1, False), (0, False),
        ("abc", False), (None, False), (True, False),
    ])
    def test_is_valid_credit(self, gm, credit, expected):
        assert gm.is_valid_credit(credit) is expected


# ===========================================================
# 10. letter_grade
# ===========================================================
class TestLetterGrade:
    @pytest.mark.parametrize("score,letter", [
        (100, "A"), (90, "A"), (89.9, "B"),
        (80, "B"), (79.9, "C"),
        (70, "C"), (69.9, "D"),
        (60, "D"), (59.9, "F"), (0, "F"),
    ])
    def test_letter_grade_normal(self, gm, score, letter):
        assert gm.letter_grade(score) == letter

    @pytest.mark.parametrize("score", [-1, 101, None, "abc", True])
    def test_letter_grade_invalid(self, gm, score):
        assert gm.letter_grade(score) == "X"


# ===========================================================
# 11. gpa_to_letter
# ===========================================================
class TestGpaToLetter:
    @pytest.mark.parametrize("gpa,letter", [
        (4.0, "A"), (3.7, "A"),
        (3.6, "B"), (2.7, "B"),
        (2.6, "C"), (1.7, "C"),
        (1.6, "D"), (0.7, "D"),
        (0.6, "F"), (0, "F"),
    ])
    def test_gpa_to_letter(self, gm, gpa, letter):
        assert gm.gpa_to_letter(gpa) == letter

    @pytest.mark.parametrize("gpa", [-0.1, "abc", None, True])
    def test_gpa_to_letter_invalid(self, gm, gpa):
        assert gm.gpa_to_letter(gpa) == "X"


# ===========================================================
# 12. total_score / average_score
# ===========================================================
class TestTotalAverage:
    def test_total_score_normal(self, gm_with_data):
        assert gm_with_data.total_score("S01") == pytest.approx(255)

    def test_total_score_no_score(self, gm):
        gm.add_student("S01", "A")
        assert gm.total_score("S01") == 0

    def test_total_score_not_exist(self, gm):
        assert gm.total_score("S99") is None

    def test_average_score_normal(self, gm_with_data):
        assert gm_with_data.average_score("S01") == pytest.approx(85.0)

    def test_average_score_no_score(self, gm):
        gm.add_student("S01", "A")
        assert gm.average_score("S01") == 0.0

    def test_average_score_not_exist(self, gm):
        assert gm.average_score("S99") is None


# ===========================================================
# 13. weighted_score
# ===========================================================
class TestWeightedScore:
    def test_weighted_score_normal(self, gm_with_data):
        # S01: 85(3) 92(2) 78(4) => (255+184+312)/(3+2+4) = 751/9
        assert gm_with_data.weighted_score("S01") == pytest.approx(751 / 9)

    def test_weighted_score_no_score(self, gm):
        gm.add_student("S01", "A")
        assert gm.weighted_score("S01") == 0.0

    def test_weighted_score_not_exist(self, gm):
        assert gm.weighted_score("S99") is None

    def test_weighted_score_single_course(self, gm):
        gm.add_student("S01", "A")
        gm.add_course("C01", "M", 3.0)
        gm.set_score("S01", "C01", 80)
        assert gm.weighted_score("S01") == pytest.approx(80.0)


# ===========================================================
# 14. gpa
# ===========================================================
class TestGpa:
    def test_gpa_full_mark(self, gm):
        gm.add_student("S01", "A")
        gm.add_course("C01", "M", 3.0)
        gm.set_score("S01", "C01", 100)
        assert gm.gpa("S01") == 4.0

    def test_gpa_pass_line(self, gm):
        gm.add_student("S01", "A")
        gm.add_course("C01", "M", 3.0)
        gm.set_score("S01", "C01", 60)
        assert gm.gpa("S01") == pytest.approx(2.4)

    def test_gpa_zero(self, gm):
        gm.add_student("S01", "A")
        gm.add_course("C01", "M", 3.0)
        gm.set_score("S01", "C01", 0)
        assert gm.gpa("S01") == 0.0

    def test_gpa_no_score(self, gm):
        gm.add_student("S01", "A")
        assert gm.gpa("S01") == 0.0

    def test_gpa_not_exist(self, gm):
        assert gm.gpa("S99") is None


# ===========================================================
# 15. max_score_of / min_score_of / score_range_of
# ===========================================================
class TestScoreExtremes:
    def test_max_score(self, gm_with_data):
        assert gm_with_data.max_score_of("S01") == 92

    def test_min_score(self, gm_with_data):
        assert gm_with_data.min_score_of("S01") == 78

    def test_score_range(self, gm_with_data):
        assert gm_with_data.score_range_of("S01") == (78, 92)

    def test_max_no_score(self, gm):
        gm.add_student("S01", "A")
        assert gm.max_score_of("S01") is None

    def test_min_no_score(self, gm):
        gm.add_student("S01", "A")
        assert gm.min_score_of("S01") is None

    def test_range_no_score(self, gm):
        gm.add_student("S01", "A")
        assert gm.score_range_of("S01") is None

    def test_max_not_exist(self, gm):
        assert gm.max_score_of("S99") is None


# ===========================================================
# 16. is_passed / is_excellent
# ===========================================================
class TestStatusFlags:
    def test_is_passed_all_above_60(self, gm_with_data):
        assert gm_with_data.is_passed("S01") is True

    def test_is_passed_one_below_60(self, gm_with_data):
        assert gm_with_data.is_passed("S02") is False

    def test_is_passed_no_score(self, gm):
        gm.add_student("S01", "A")
        assert gm.is_passed("S01") is False

    def test_is_passed_not_exist(self, gm):
        assert gm.is_passed("S99") is False

    def test_is_excellent_yes(self, gm_with_data):
        assert gm_with_data.is_excellent("S03") is True

    def test_is_excellent_no(self, gm_with_data):
        assert gm_with_data.is_excellent("S02") is False

    def test_is_excellent_not_exist(self, gm):
        assert gm.is_excellent("S99") is False


# ===========================================================
# 17. rank
# ===========================================================
class TestRank:
    def test_rank_first(self, gm_with_data):
        assert gm_with_data.rank("S03") == 1

    def test_rank_last(self, gm_with_data):
        assert gm_with_data.rank("S02") == 3

    def test_rank_not_exist(self, gm):
        assert gm.rank("S99") is None

    def test_rank_no_score(self, gm):
        gm.add_student("S01", "A")
        assert gm.rank("S01") is None


# ===========================================================
# 18. top_n
# ===========================================================
class TestTopN:
    def test_top_n_normal(self, gm_with_data):
        top = gm_with_data.top_n(2)
        assert [t[0] for t in top] == ["S03", "S01"]

    def test_top_n_smaller_than_total(self, gm_with_data):
        top = gm_with_data.top_n(10)
        assert len(top) == 3

    def test_top_n_zero(self, gm_with_data):
        assert gm_with_data.top_n(0) == []

    def test_top_n_negative(self, gm_with_data):
        assert gm_with_data.top_n(-1) == []

    @pytest.mark.parametrize("n", ["abc", 1.5, None, True])
    def test_top_n_invalid_n(self, gm_with_data, n):
        assert gm_with_data.top_n(n) == []


# ===========================================================
# 19. failed_students / excellent_students
# ===========================================================
class TestStudentLists:
    def test_failed_students(self, gm_with_data):
        assert gm_with_data.failed_students() == ["S02"]

    def test_failed_students_empty(self, gm):
        assert gm.failed_students() == []

    def test_excellent_students(self, gm_with_data):
        assert gm_with_data.excellent_students() == ["S03"]

    def test_excellent_students_empty(self, gm):
        assert gm.excellent_students() == []


# ===========================================================
# 20. course_average / course_pass_rate / class_average
# ===========================================================
class TestCourseStats:
    def test_course_average_normal(self, gm_with_data):
        # C01 成绩 85, 55, 95 -> mean = 78.33
        assert gm_with_data.course_average("C01") == pytest.approx(235 / 3)

    def test_course_average_no_record(self, gm):
        gm.add_course("C01", "M", 3.0)
        assert gm.course_average("C01") == 0.0

    def test_course_average_not_exist(self, gm):
        assert gm.course_average("C99") is None

    def test_course_pass_rate(self, gm_with_data):
        # C01: 85, 55, 95 -> 2/3
        assert gm_with_data.course_pass_rate("C01") == pytest.approx(2 / 3)

    def test_course_pass_rate_full(self, gm):
        gm.add_course("C01", "M", 3.0)
        gm.add_student("S01", "A")
        gm.add_student("S02", "B")
        gm.set_score("S01", "C01", 80)
        gm.set_score("S02", "C01", 90)
        assert gm.course_pass_rate("C01") == 1.0

    def test_course_pass_rate_zero(self, gm):
        gm.add_course("C01", "M", 3.0)
        gm.add_student("S01", "A")
        gm.set_score("S01", "C01", 30)
        assert gm.course_pass_rate("C01") == 0.0

    def test_course_pass_rate_no_record(self, gm):
        gm.add_course("C01", "M", 3.0)
        assert gm.course_pass_rate("C01") == 0.0

    def test_class_average(self, gm_with_data):
        all_scores = [85, 92, 78, 55, 70, 95, 88, 91]
        assert gm_with_data.class_average() == pytest.approx(sum(all_scores) / len(all_scores))

    def test_class_average_empty(self, gm):
        assert gm.class_average() == 0.0
