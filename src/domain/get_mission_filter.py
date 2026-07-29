def get_mission_filter(missions, username=None, mission_name=None, objectives=None, resources=None):
  """Filter missions based on provided criteria"""
  result = missions
  if username:
    result = [m for m in result if m.username == username]
  if mission_name:
    result = [m for m in result if m.mission_name == mission_name]
  if objectives:
    result = [m for m in result if any(obj in m.objectives for obj in objectives)]
  if resources:
    result = [m for m in result if any(res in m.resources for res in resources)]
  return result