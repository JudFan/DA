import codebase
import pytest

def test_difference():
  listA = [1,2,3]
  listB = [1,4,3]

  assert difference(listA, listA) == {}
  assert difference(listA, listB) == {4: 4, 2: 2}

def test_sameListJudge():
  listA = [1,2,3]
  listB = [1,4,3]

  assert ameListJudge(listA, listA) is True
  assert ameListJudge(listA, listB) is False
