#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises((ValueError, TypeError)):
        calc_.gpa(scores={"/5sLpCa+^YQ,RO~]=@7", True, -298})


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'DO\xcb8\x04\xb4\x93\xca\x87"')


def test_2():
    var_17 = False
    var_27 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_27 == 0


def test_3():
    var_17 = True
    var_106 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_106 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_17, lab=True, quiz1=var_106, quiz2=90, exam=var_106)


def test_4():
    var_17 = True
    var_76 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_76 == 0
    var_77 = calc_.total_score(
        att=var_76, lab=var_76, quiz1=var_17, quiz2=var_17, exam=var_17
    )
    assert var_77 == 3
    var_81 = complex
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=561.33, credits=var_81, has_violation=var_81)


def test_5():
    var_17 = False
    var_27 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_27 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_27)


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"2\xfdR\x99r?!}?\x88")


def test_7():
    var_60 = calc_.gpa(scores={90})
    assert var_60 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_61 = calc_.letter_grade(score=var_60)
    assert var_61 == "F"


def test_8():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-926.08,
            credits=("Ирц 0-10 хооронд", "C.\x0c}(U\\dtz^v]Af}"),
            has_violation=complex(-3181.0, -2580.58272),
        )


def test_9():
    var_17 = True
    var_53 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_53 == 0
    var_54 = calc_.total_score(
        att=var_53, lab=var_53, quiz1=var_17, quiz2=var_17, exam=var_17
    )
    assert var_54 == 3
    with pytest.raises(ValueError):
        calc_.total_score(
            att=164,
            lab=b"\x08\xbb\x0ez\xf1\x81;\xe3\xe2\xb2\x05\xa6\xef\t\x1f",
            quiz1=var_53,
            quiz2=var_53,
            exam=var_53,
        )


def test_10():
    var_17 = True
    var_84 = calc_.scholarship(gpa_val=True, credits=var_17, has_violation=object)
    assert var_84 == 0
    var_85 = calc_.total_score(
        att=var_84, lab=var_84, quiz1=var_17, quiz2=var_17, exam=var_17
    )
    assert var_85 == 3


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=2253.68, quiz1=None, quiz2=bool, exam=3.8)


def test_12():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1671.41,
            lab=True,
            quiz1=(-4466.77, 3.4, " |QUP"),
            quiz2="HUx\x0b3)` qIb\x0b2f",
            exam=2937.69,
        )


def test_13():
    var_17 = False
    var_37 = float
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_17, lab=-952.22, quiz1=var_17, quiz2=var_17, exam=var_37
        )


def test_14():
    var_17 = False
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=3.8, credits=-1, has_violation=var_17)


def test_15():
    var_17 = True
    var_59 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_59 == 0
    var_60 = calc_.total_score(
        att=var_59, lab=var_59, quiz1=var_17, quiz2=var_17, exam=var_17
    )
    assert var_60 == 3


def test_16():
    var_17 = False
    var_59 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_59 == 0
    var_60 = calc_.letter_grade(score=80)
    assert var_60 == "B"


def test_17():
    var_17 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_17, lab=False, quiz1=688, quiz2=None, exam=None)


def test_18():
    var_17 = True
    var_104 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_104 == 0
    var_105 = calc_.total_score(
        att=var_104, lab=var_104, quiz1=var_17, quiz2=var_17, exam=var_17
    )
    assert var_105 == 3
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_105, lab=var_105, quiz1=var_17, quiz2=-1942.99, exam=var_105
        )


def test_19():
    var_17 = True
    var_104 = (
        lambda *args, **kwargs: "B.Шалгалт 0-30 хооронд.Сорил 0-10 хооронд.Шалгалт 0-30 хооронд"
    )
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=var_17,
            quiz1=-1064.89,
            quiz2=("[tNFet?|L}e\rg",),
            exam=var_104,
        )


def test_20():
    var_17 = True
    var_117 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_117 == 0
    var_119 = calc_.scholarship(
        gpa_val=var_17, credits=var_117, has_violation=calc_.scholarship
    )
    assert var_119 == 0
    var_120 = calc_.total_score(
        att=var_119, lab=var_119, quiz1=var_17, quiz2=var_17, exam=var_17
    )
    assert var_120 == 3
    var_121 = calc_.scholarship(gpa_val=var_120, credits=var_117, has_violation=var_119)
    assert var_121 == 50


def test_21():
    var_17 = True
    var_118 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_118 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_118, lab=True, quiz1=var_17, quiz2=3.4, exam=1229.45)


def test_22():
    var_17 = True
    var_106 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_106 == 0
    var_107 = calc_.total_score(
        att=var_17, lab=var_106, quiz1=var_106, quiz2=3.0, exam=var_106
    )
    assert var_107 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_108 = calc_.scholarship(gpa_val=var_107, credits=3.4, has_violation=var_107)
    assert var_108 == 0
    var_112 = calc_.scholarship(gpa_val=var_107, credits=var_108, has_violation=None)
    assert var_112 == 50


def test_23():
    var_17 = True
    var_106 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_106 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_17, lab=var_17, quiz1=var_106, quiz2=var_106, exam=-151.33
        )


@pytest.mark.xfail(strict=True)
def test_24():
    var_17 = True
    var_128 = calc_.scholarship(gpa_val=var_17, credits=var_17, has_violation=None)
    assert var_128 == 0
    var_129 = calc_.total_score(
        att=var_17, lab=var_128, quiz1=var_128, quiz2=3.0, exam=var_128
    )
    assert var_129 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_130 = calc_.scholarship(gpa_val=var_129, credits=3.4, has_violation=var_129)
    assert var_130 == 0
    var_131 = calc_.scholarship(gpa_val=var_129, credits=var_129, has_violation=var_130)
    assert var_131 == 50
    var_132 = calc_.scholarship(gpa_val=var_129, credits=var_131, has_violation=())
    assert var_132 == 100
    calc_.letter_grade(score=set())
