from collections import defaultdict

def build_versions(people, changes, start):
    # Same-day conflicts: last source row wins; unchanged attributes create no version.
    history = defaultdict(dict)
    for c in changes:
        history[int(c['person_id'])][c['changed_at']] = (c['new_branch'], c['new_plan'])
    versions = []
    for p in people:
        pid = int(p['person_id'])
        begin = start
        state = (p['branch'], p['plan'])
        for day, new in sorted(history[pid].items()):
            if new == state:
                continue
            if day > begin:
                versions.append(dict(person_id=pid, name=p['name'], branch_name=state[0], plan=state[1], valid_from=begin, valid_to=day, is_current=False))
            begin, state = day, new
        versions.append(dict(person_id=pid, name=p['name'], branch_name=state[0], plan=state[1], valid_from=begin, valid_to='9999-12-31', is_current=True))
    for key, version in enumerate(versions, 1):
        version['person_key'] = key
    return versions
