from collections import Counter

def get_mission_pair(missions, target):
  """Returns a pair from all the mission, based on the target."""
  # Extraer todos los status de las misiones
  statuses = [getattr(m,target) for m in missions]

  # Contar cada status
  status_counts = Counter(statuses)

  # Convertir a lista de duplas si quieres [(status, count), ...]
  labels, nums = zip(*status_counts.items()) if status_counts else ([], [])

  return list(labels), list(nums)