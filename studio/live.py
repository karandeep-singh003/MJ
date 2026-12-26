# MJ's own visible Blender window. It runs every script dropped into studio/queue and writes what happened to studio/queue/log.txt.
import bpy, os, sys, glob, time, traceback, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); Q = HERE + '/queue'; sys.path.insert(0, HERE)
class Tee(io.TextIOBase):
    def write(self, s):
        with open(Q + '/log.txt', 'a') as f: f.write(s)
        return len(s)
def tick():
    for p in sorted(glob.glob(Q + '/*.py')):
        src = open(p).read(); os.remove(p); name = os.path.basename(p)
        for m in ('common', 'light'): sys.modules.pop(m, None)
        with contextlib.redirect_stdout(Tee()):
            print('START', name)
            try:
                with bpy.context.temp_override(window=bpy.context.window_manager.windows[0]): exec(compile(src, HERE + '/' + name, 'exec'), {'__name__': '__main__', '__file__': HERE + '/' + name})
                print('END', name)
            except BaseException: print(traceback.format_exc()); print('FAILED', name)
    return .5
bpy.app.timers.register(tick, first_interval=1, persistent=True); print('MJ live window ready')
