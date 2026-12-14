def difference(listA, listB):
  memory = {}
  
  for entryA in listA:
    memory[entryA] = entryA

  for entryB in listB:
    if entryB in memory:
      val = memory.pop(entryB)
    else:
      memory[entryB] = entryB

  return memory

def sameListJudge(listA, listB):
  uniqueVal = difference(listA, listB)
  if not uniqueVal:
    return True
  else:
    return False
