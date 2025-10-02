from collections import Counter

def get_mission_pair(missions, target):
  """Returns a pair from all the mission, based on the target."""
  # Extraer todos los status de las misiones
  targets = [getattr(m,target) for m in missions]

  # Contar cada status
  target_counts = Counter(targets)

  # Convertir a lista de duplas si quieres [(status, count), ...]
  labels, nums = zip(*target_counts.items()) if target_counts else ([], [])

  return list(labels), list(nums)