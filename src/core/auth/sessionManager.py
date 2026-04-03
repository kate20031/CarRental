import time

sessions = {}

def create_session(user_id):
    sid = str(time.time())
    sessions[sid] = user_id
    return sid


def get_session(sid):
    return sessions.get(sid)