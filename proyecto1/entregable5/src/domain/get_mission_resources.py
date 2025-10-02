def get_mission_resources(missions, count):
    resource_usage = {}
    for mission in missions:
        for resource in mission.resources:
            if resource in resource_usage:
                resource_usage[resource] += 1
            else:
                resource_usage[resource] = 1

    # sort resources by usage count in descending order
    sorted_resources = sorted(
        resource_usage.items(), key=lambda item: item[1], reverse=True
    )

    return sorted_resources[:count]
