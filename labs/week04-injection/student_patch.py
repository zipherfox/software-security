"""Student task: complete the two bounded injection defenses. Sandbox only."""


def authenticate(connection, username: str, password: str):
    """Return the matching (id, username) row or None.

    Bind the two values as SQLite parameters. Do not format input into SQL.
    The supplied connection has a users(id, username, password) table.
    """
    con = connection.execute("SELECT id, username FROM users WHERE username=? AND password=?", (username, password))
    return con.fetchone()

def ping_argv(host: str) -> list[str]:
    """Return ['ping', '-c', '1', host] for a single IPv4 address.

    This bounded task accepts IPv4 addresses, including 127.0.0.1, only.
    Reject command separators, extra arguments, hostnames and invalid addresses
    with ValueError. The caller always uses shell=False.
    """
    if not isinstance(host, str):
        raise ValueError("host must be a string")
    if not host:
        raise ValueError("host must not be empty")
    host = host.strip()
    octets = host.split(".")
    if len(octets) != 4:
        raise ValueError("host must have four octets")
    for octet in octets:
        if not octet.isdigit() or not 0 <= int(octet) <= 255:
            raise ValueError("each octet must be a number between 0 and 255")
    return ['ping', '-c', '1', host]
