"""Run an isolated local command after denying all non-local socket creation (Linux)."""
import ctypes as C
import errno
import os
import socket
import sys
import tempfile

def restrict():
    lib = C.CDLL('libseccomp.so.2')
    class Rule(C.Structure):
        _fields_ = [('arg', C.c_uint), ('op', C.c_int),
                    ('value', C.c_uint64), ('unused', C.c_uint64)]
    lib.seccomp_init.argtypes = [C.c_uint32]
    lib.seccomp_init.restype = C.c_void_p
    lib.seccomp_rule_add_array.argtypes = [C.c_void_p, C.c_uint32, C.c_int,
                                           C.c_uint, C.POINTER(Rule)]
    lib.seccomp_syscall_resolve_name.argtypes = [C.c_char_p]
    lib.seccomp_load.argtypes = [C.c_void_p]
    lib.seccomp_release.argtypes = [C.c_void_p]
    ctx = lib.seccomp_init(0x7fff0000)  # SCMP_ACT_ALLOW
    call = lib.seccomp_syscall_resolve_name(b'socket')
    # SCMP_CMP_NE against AF_UNIX, otherwise SCMP_ACT_ERRNO(EPERM).
    r = Rule(0, 1, socket.AF_UNIX, 0)
    if (not ctx or call < 0 or
            lib.seccomp_rule_add_array(ctx, 0x50000 | errno.EPERM, call, 1, C.byref(r)) or
            lib.seccomp_load(ctx)):
        raise RuntimeError('Socket filter unavailable')
    lib.seccomp_release(ctx)
    for family in (socket.AF_INET, socket.AF_INET6):
        try:
            socket.socket(family, socket.SOCK_STREAM).close()
        except PermissionError as exc:
            if exc.errno != errno.EPERM:
                raise
        else:
            raise RuntimeError('Internet socket unexpectedly allowed')

if __name__ == '__main__':
    import subprocess
    restrict()
    with tempfile.TemporaryDirectory() as home:
        env = dict(PATH=os.environ['PATH'], HOME=home, TMPDIR=home, LANG='C.UTF-8',
                   PYTHONDONTWRITEBYTECODE='1', MLFLOW_DISABLE_TELEMETRY='true',
                   DVC_NO_ANALYTICS='true', AWS_EC2_METADATA_DISABLED='true',
                   GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1')
        sys.exit(subprocess.run(sys.argv[1:], env=env, close_fds=True).returncode)
