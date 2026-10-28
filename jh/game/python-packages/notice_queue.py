"""Absolute-deadline notifications, independent of UI interaction restarts."""
LIFETIME_SECONDS = 6.0


def expire(queue, now):
    changed = False
    while queue and queue[0].get('vence', now) <= now:
        queue.pop(0)
        changed = True
    return changed


def enqueue(queue, message, identifier, now):
    expire(queue, now)
    text = str(message or '').strip()
    if not text or (queue and queue[-1]['texto'] == text):
        return False
    previous = queue[-1]['vence'] if queue else now
    queue.append({'id':identifier,'texto':text,'vence':max(now,previous)+LIFETIME_SECONDS})
    return True
